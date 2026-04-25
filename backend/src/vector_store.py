import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from .config import DB_DIR, OLLAMA_MODEL, OLLAMA_EMBEDDING_MODEL, OLLAMA_BASE_URL

class VectorStoreManager:
    def __init__(self):
        # We use a dedicated embedding model, instead of the LLM generative model
        self.embeddings = OllamaEmbeddings(
            model=OLLAMA_EMBEDDING_MODEL,
            base_url=OLLAMA_BASE_URL
        )
        
        # Create directory if it doesn't exist
        os.makedirs(DB_DIR, exist_ok=True)
        
        # Initialize the local database connection
        self.vector_store = Chroma(
            persist_directory=DB_DIR,
            embedding_function=self.embeddings
        )

    def add_documents(self, chunks):
        """
        Embeds the given chunks of text and stores them in ChromaDB.
        Note: langchain_chroma automatically persists, so no .persist() call is needed.
        """
        if chunks:
            self.vector_store.add_documents(documents=chunks)

    def get_retriever(self):
        """
        Returns a retriever object that fetches the most relevant chunks 
        for a given query.
        """
        # search_kwargs={"k": 4} tells it to fetch the top 4 chunks
        return self.vector_store.as_retriever(search_kwargs={"k": 4})
