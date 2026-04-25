# Local RAG Brain 🧠

A private, local Retrieval-Augmented Generation (RAG) system built with **FastAPI**, **ChromaDB**, and **Ollama**. This project allows you to chat with your documents 100% offline.

## Features
- **Admin Portal:** Secure document ingestion (PDF/TXT) and testing.
- **User Portal:** Query-only chat interface for end-users.
- **Local Intelligence:** Uses Ollama for state-of-the-art local LLM performance (Gemma).
- **Persistent Storage:** Local vector database using ChromaDB.

## Prerequisites
1. **Ollama:** Install from [ollama.com](https://ollama.com).
2. **Models:** Run the following commands to pull the required models:
   ```bash
   ollama pull gemma4
   ollama pull nomic-embed-text
   ```

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/SShasidhar/Local-RAG-System
cd shashi-Rag_antigravity
```

### 2. Backend Setup
1. Navigate to the backend folder:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Run the Application
Start the FastAPI server:
```bash
uvicorn main:app --reload
```

## Usage
- **User Portal:** [http://localhost:8000](http://localhost:8000)
- **Admin Portal:** [http://localhost:8000/admin](http://localhost:8000/admin)

## Tech Stack
- **Backend:** FastAPI, LangChain, ChromaDB, Ollama.
- **Frontend:** Vanilla HTML5, CSS3, JavaScript.

---
Built with ❤️ for local-first AI.
