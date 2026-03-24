"""
database.py – ChromaDB connection
======================================
Verbindt met de lokale ChromaDB database en haalt documenten op voor de RAG.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
import chromadb
import logging

# Voeg deze regel toe om INFO logs zichtbaar te maken in je terminal:
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)
# ---------------------------------------------------------------------------
# Globale variabelen voor de ChromaDB client en collectie
# ---------------------------------------------------------------------------
chroma_client = None
chroma_collection = None

# Het juiste pad naar jouw database map
DB_PATH = "./DB_kjell/database" 

# De naam van de collectie (tabel) in de database
COLLECTION_NAME = "txt_collection" 

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan handler.
    Start de verbinding met de lokale ChromaDB op wanneer de API start.
    """
    # --- STARTUP ---
    global chroma_client, chroma_collection

    logger.info("Verbinden met lokale ChromaDB...")
    
    # We gebruiken PersistentClient om de lokale database map uit te lezen
    chroma_client = chromadb.PersistentClient(path=DB_PATH)
    
    try:
        # GEFIXT: get_or_create voorkomt een crash als de collectie nog niet bestaat!
        chroma_collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)
        logger.info(f"ChromaDB succesvol verbonden. Collectie '{COLLECTION_NAME}' geladen of aangemaakt.")
    except Exception as e:
        logger.error(f"Fout bij laden of aanmaken van collectie: {e}")
        chroma_collection = None

    yield  # <-- app runs here

    # --- SHUTDOWN ---
    logger.info("ChromaDB connectie sluiten...")


def get_collection():
    """
    Dependency – inject the ChromaDB collection into route handlers.
    """
    if chroma_collection is None:
        return None
    return chroma_collection


async def query_documents(query_text: str, n_results: int = 5) -> list[str]:
    """
    Haalt de top-n meest relevante document chunks op voor een zoekopdracht.
    Geeft een lijst met strings (de tekst) terug om als context aan de LLM te geven.
    """
    if chroma_collection is None:
        logger.warning("Database is niet correct geladen. Retourneert een lege lijst.")
        return []

    logger.info(f"Zoeken in documenten naar: '{query_text}'")
    
    try:
        # De daadwerkelijke zoekopdracht naar de database sturen
        results = chroma_collection.query(
            query_texts=[query_text],
            n_results=n_results,
        )
        
        # ChromaDB geeft een 'dictionary' terug met geneste lijsten.
        # We hebben alleen de gevonden tekst nodig uit ["documents"][0]
        if results and "documents" in results and results["documents"]:
            return results["documents"][0]
    except Exception as e:
        logger.error(f"Fout tijdens het zoeken in ChromaDB: {e}")
        
    return []