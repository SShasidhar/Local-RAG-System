import os

# Ollama settings
# Replace 'gemma' with the exact model name you pulled in Ollama (e.g., 'gemma:2b' or 'gemma:7b')
# Assuming 'gemma' based on your request.
OLLAMA_MODEL = "gemma4"
OLLAMA_EMBEDDING_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"

# Document splitting settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Vector database storage path
DB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "chroma_db")
