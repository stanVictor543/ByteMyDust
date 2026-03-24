"""
database.py – ChromaDB connection stub
======================================
Your friend fills in the real ChromaDB logic here.
For now everything is mocked so the rest of the app starts cleanly.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
import logging

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Global "client" placeholder – swap out for a real chromadb.Client() later
# ---------------------------------------------------------------------------
chroma_client = None
chroma_collection = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan handler.
    Runs startup code before `yield`, shutdown code after.
    Replace the stubs below with real ChromaDB init when ready.
    """
    # --- STARTUP ---
    global chroma_client, chroma_collection

    logger.info("Connecting to ChromaDB...")
    # TODO (your friend): uncomment and configure when ChromaDB is ready
    # import chromadb
    # chroma_client = chromadb.HttpClient(host="localhost", port=8000)
    # chroma_collection = chroma_client.get_or_create_collection("documents")
    logger.info("ChromaDB stub initialised (not yet connected).")

    yield  # <-- app runs here

    # --- SHUTDOWN ---
    logger.info("Closing ChromaDB connection...")
    # TODO: chroma_client.close() if needed


def get_collection():
    """
    Dependency – inject the ChromaDB collection into route handlers.
    Usage in a route:
        from database import get_collection
        collection = Depends(get_collection)
    """
    if chroma_collection is None:
        # Return None for now; routes handle the None case gracefully
        return None
    return chroma_collection


async def query_documents(query_text: str, n_results: int = 5) -> list[str]:
    """
    Retrieve the top-n most relevant document chunks for a query.
    Returns a list of text strings that will be passed to the LLM as context.

    TODO (your friend): replace stub with real ChromaDB query logic, e.g.:
        results = chroma_collection.query(
            query_texts=[query_text],
            n_results=n_results,
        )
        return results["documents"][0]
    """
    logger.debug(f"query_documents called with: '{query_text}' (stub)")
    # Stub: return empty context until ChromaDB is wired up
    return []