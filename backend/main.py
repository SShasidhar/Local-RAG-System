import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

from src.document_processor import DocumentProcessor
from src.vector_store import VectorStoreManager
from src.rag_chain import RAGChainManager

app = FastAPI(title="RAG Brain API")

# Enable CORS for the separate frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize vector store singleton
vector_store_manager = VectorStoreManager()

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str

@app.post("/api/upload")
async def upload_document(file: UploadFile = File(...)):
    """Admin-only endpoint to ingest documents."""
    # We pass the FastAPI UploadFile to our processor
    # We need to adapt it slightly since Streamlit's class has .getvalue(), but FastAPI's has .read()
    try:
        content = await file.read()
        
        # Create a mock file object that has name and getvalue()
        class MockUploadedFile:
            def __init__(self, name, content):
                self.name = name
                self.content = content
            def getvalue(self):
                return self.content
                
        doc_processor = DocumentProcessor()
        chunks = doc_processor.process_uploaded_file(MockUploadedFile(file.filename, content))
        
        vector_store_manager.add_documents(chunks)
        
        return {"message": "Success", "chunks_added": len(chunks)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat", response_model=ChatResponse)
async def chat_with_brain(request: ChatRequest):
    """User and Admin endpoint to interact with the LLM via RAG."""
    try:
        retriever = vector_store_manager.get_retriever()
        rag_manager = RAGChainManager(retriever)
        chain = rag_manager.get_chain()
        
        # Invoke LCEL chain
        response = chain.invoke(request.query)
        
        return ChatResponse(answer=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

from fastapi.responses import RedirectResponse

@app.get("/admin", include_in_schema=False)
async def admin_redirect():
    # Redirects /admin to /admin/ so StaticFiles can properly resolve index.html
    return RedirectResponse(url="/admin/")

# Mount Frontend Static Files
# The frontend directory will be at the project root level
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
admin_dir = os.path.join(frontend_dir, "admin")
user_dir = os.path.join(frontend_dir, "user")

# Serve admin frontend
app.mount("/admin", StaticFiles(directory=admin_dir, html=True), name="admin")
# Serve user frontend on the root
app.mount("/", StaticFiles(directory=user_dir, html=True), name="user")
