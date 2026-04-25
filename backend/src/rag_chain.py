from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from .config import OLLAMA_MODEL, OLLAMA_BASE_URL

class RAGChainManager:
    def __init__(self, retriever):
        self.retriever = retriever
        
        # Initialize the local Ollama LLM execution via the modern package
        self.llm = OllamaLLM(
            model=OLLAMA_MODEL,
            base_url=OLLAMA_BASE_URL,
            temperature=0  # 0 makes it factual and deterministic based on the provided text
        )

        # Create a custom prompt to instruct Gemma precisely on how to answer
        prompt_template = """You are a helpful assistant serving as a personal knowledge base.
Use the following pieces of retrieved context to answer the question. 
If you don't know the answer or the answer is not in the context, just say that you don't know. 
Do not make up information.

Context: 
{context}

Question:
{input}

Answer:
"""
        self.prompt = PromptTemplate.from_template(prompt_template)

    def get_chain(self):
        """
        Creates and returns the LangChain LCEL retrieval chain.
        """
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        rag_chain = (
            {"context": self.retriever | format_docs, "input": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
        
        return rag_chain
