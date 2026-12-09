# ByteMyDust

ByteMyDust is a local retrieval-augmented generation (RAG) chat application for asking questions about a small set of company documents.

The frontend sends a question to a FastAPI backend. The backend retrieves relevant text chunks from a local ChromaDB database and sends that context to a locally hosted Ollama model. The application is designed to answer only from the retrieved documents and to report when it cannot find the answer.

## Features

- Chat-style browser interface
- Retrieval of the top matching document chunks with ChromaDB
- Context-grounded answers from Ollama
- Live context-precision check with an LLM-as-a-judge prompt
- Markdown rendering in bot responses
- Configurable chat background color
- Local-only document processing and model execution
- Model benchmarking helper using LlamaIndex

## Architecture

```text
Browser frontend
      |
      | POST /api/chat
      v
FastAPI backend
      |
      +--> ChromaDB: retrieve relevant document chunks
      |
      +--> Ollama llama3.1:8b: evaluate context and generate answer
```

## Project Structure

```text
ByteMyDust/
|-- backend/
|   |-- main.py             FastAPI application and CORS configuration
|   |-- database.py         ChromaDB connection and document retrieval
|   |-- llm.py              Ollama prompts, answer generation, and precision check
|   |-- requirements.txt    Backend dependencies
|   `-- routers/
|       `-- chat.py         /api/chat request and response handling
|-- frontend/
|   |-- index.html          Chat interface
|   |-- script.js           Browser-side API and chat logic
|   `-- byte_my_dust_nob.png
|-- DB_kjell/
|   |-- database/           Existing persistent ChromaDB data
|   |-- db_creator.py       Experimental document indexing script
|   `-- *.txt               Source documents converted to text
|-- ModelTesting.py         Optional local model benchmark
|-- questions.txt           Example questions
`-- database/               Additional ChromaDB data directory
```

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer
- [Ollama](https://ollama.com/)
- A browser

The project uses FastAPI, Uvicorn, Pydantic, ChromaDB, and HTTPX for the backend.

## Setup

### 1. Install and start Ollama

Install Ollama, then pull the model used by the backend:

```powershell
ollama pull llama3.1:8b
ollama serve
```

Ollama must remain available at `http://localhost:11434`.

### 2. Install Python dependencies

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
```

On macOS or Linux, activate the environment with:

```bash
source .venv/bin/activate
```

### 3. Start the backend

Run from the repository root so the backend can find `./DB_kjell/database`:

```powershell
uvicorn backend.main:app --host 127.0.0.1 --port 8050 --reload
```

The API is available at `http://127.0.0.1:8050`.

Useful endpoints:

- `GET /health` - backend liveness check
- `POST /api/chat` - submit a question
- `GET /docs` - interactive Swagger API documentation

Example chat request:

```json
{
  "question": "What is corruption?"
}
```

Example response:

```json
{
  "answer": "Corruption is...",
  "sources_found": 5
}
```

### 4. Start the frontend

In a second terminal, from the repository root:

```powershell
python -m http.server 5500 --directory frontend
```

Open `http://127.0.0.1:5500` in a browser.

The frontend is configured to call `http://localhost:8050/api/chat`. If you change the backend host or port, update `API_URL` in `frontend/script.js`.

## Document Database

The backend opens a persistent ChromaDB collection named `txt_collection` at:

```text
./DB_kjell/database
```

The repository includes an existing database, so no indexing step is required for the normal application flow.

`DB_kjell/db_creator.py` is an experimental indexing script that reads the text files in `DB_kjell/` and creates or updates a ChromaDB database. Before using it for this application, review and align its database path and collection name with `backend/database.py`.

## Optional Model Benchmark

`ModelTesting.py` loads text files from a `Documents/` directory, builds a local LlamaIndex vector index, and writes responses to a text file for each tested model.

It requires additional packages:

```powershell
python -m pip install pandas llama-index llama-index-llms-ollama llama-index-embeddings-huggingface
```

Create a `Documents/` directory in the repository root and place `.txt` or `.pdf` files in it before running:

```powershell
python ModelTesting.py
```

The benchmark currently tests `llama3.2:1b`; pull that model before running it:

```powershell
ollama pull llama3.2:1b
```

## How It Works

1. The browser submits the question to `POST /api/chat`.
2. FastAPI passes the question to `query_documents()`.
3. ChromaDB searches the local `txt_collection` collection and returns up to five text chunks.
4. `llm.py` asks Ollama to judge whether those chunks contain the answer.
5. The answer-generation prompt instructs the model to use only the retrieved chunks.
6. The answer and retrieved-chunk count are returned to the browser.

If no relevant chunks are found, the application asks the model to respond from an empty context and provides a fallback message instead.

## Troubleshooting

### Ollama connection errors

- Confirm Ollama is running: `ollama serve`
- Confirm the model is installed: `ollama list`
- Pull the model again if needed: `ollama pull llama3.1:8b`
- Verify that `http://localhost:11434/api/generate` is reachable

### ChromaDB collection is empty or missing

- Start Uvicorn from the repository root.
- Confirm `DB_kjell/database/chroma.sqlite3` exists.
- Check the backend startup logs for collection-loading messages.

### Frontend cannot reach the backend

- Confirm the backend is running on port `8050`.
- Open `http://127.0.0.1:8050/health`.
- Confirm the API URL in `frontend/script.js` matches the backend port.

### Slow responses

The backend allows up to 120 seconds for the Ollama evaluation and 60 seconds for answer generation. Smaller hardware or larger context payloads may require longer request timeouts or a smaller Ollama model.
