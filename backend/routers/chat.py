"""
routers/chat.py – /api/chat endpoint
=====================================
This is what the frontend's script.js calls.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
import logging

from database import query_documents
from llm import generate_answer

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Chat"])


# ---------------------------------------------------------------------------
# Request / Response schemas  (Pydantic validates these automatically)
# ---------------------------------------------------------------------------

class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000, description="The user's question")

class ChatResponse(BaseModel):
    answer: str = Field(..., description="The LLM-generated answer")
    sources_found: int = Field(..., description="Number of context chunks retrieved from ChromaDB")


# ---------------------------------------------------------------------------
# Endpoint
# ---------------------------------------------------------------------------

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main RAG endpoint.

    Flow:
        1. Receive question from the frontend.
        2. Query ChromaDB for relevant document chunks (stub for now).
        3. Pass question + context to the LLM (stub for now).
        4. Return the answer to the frontend.
    """
    logger.info(f"Received question: '{request.question}'")

    try:
        # Step 1 – Retrieve relevant context from ChromaDB
        context_chunks = await query_documents(request.question)
        logger.info(f"Retrieved {len(context_chunks)} chunk(s) from ChromaDB")

        # Step 2 – Generate answer with LLM
        answer = await generate_answer(request.question, context_chunks)
        logger.info("Answer generated successfully")

        return ChatResponse(answer=answer, sources_found=len(context_chunks))

    except Exception as e:
        logger.error(f"Error processing chat request: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Something went wrong on the server.")