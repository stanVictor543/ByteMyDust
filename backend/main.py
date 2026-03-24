from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import chat
from database import lifespan

app = FastAPI(
    title="Byte My Dust – RAG Backend",
    description="Question-answering backend using ChromaDB + LLM",
    version="0.1.0",
    lifespan=lifespan,
)

# --- CORS ---
# Allows the frontend (running on a different port) to talk to this API.
# In production, replace "*" with your actual frontend origin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Routers ---
app.include_router(chat.router, prefix="/api")


@app.get("/health", tags=["Health"])
async def health_check():
    """Simple liveness probe – useful for Docker / CI."""
    return {"status": "ok"}