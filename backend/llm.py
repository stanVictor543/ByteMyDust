"""
llm.py – LLM integration met Ollama (llama3.2:1b)
=================================================
"""

import logging
import httpx

logger = logging.getLogger(__name__)


async def generate_answer(question: str, context_chunks: list[str]) -> str:
    """
    Generate an answer given a question and retrieved context chunks using local Ollama.

    Args:
        question:       The user's raw question.
        context_chunks: List of relevant text chunks from ChromaDB.

    Returns:
        A string answer from the LLM.
    """
    logger.debug(f"generate_answer called – question: '{question}'")

    if not context_chunks:
        return (
            "I couldn't find relevant documents to answer your question. "
            "Please make sure documents have been loaded into the database."
        )

    # 1. Combineer de context chunks tot één grote string
    context_text = "\n\n".join(context_chunks)
    
    # 2. Bouw de prompt met de context en de vraag
    prompt = build_prompt(question, context_text)

    # 3. Roep de lokale Ollama API aan
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.1:8b",
        "prompt": prompt,
        "stream": False
    }

    try:
        # We gebruiken een wat hogere timeout (bijv. 60s) omdat lokaal genereren even kan duren
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()  # Gooit een error als de HTTP request faalt
            
            data = response.json()
            return data.get("response", "Geen antwoord ontvangen van Ollama.")
            
    except httpx.RequestError as e:
        logger.error(f"Fout bij verbinden met Ollama: {e}")
        return f"Er is een netwerkfout opgetreden bij het bereiken van Ollama: {e}. Zorg dat Ollama draait."
    except Exception as e:
        logger.error(f"Onverwachte fout: {e}")
        return f"Er is een onverwachte fout opgetreden: {e}"


def build_prompt(question: str, context: str) -> str:
    return (
        "You are a helpful, professional, and direct assistant for our company. "
        "Answer the user's question based ONLY on the provided context.\n\n"
        "Follow these strict rules:\n"
        "1. Start immediately by answering the user's specific question in the very first sentence. Do NOT start with general background information. Get straight to the point.\n"
        "2. Use bullet points and **bold text** to make the answer highly readable and scannable.\n"
        "3. DO NOT use filler phrases like 'Based on the provided context' or 'The text mentions'. Just state the facts.\n"
        "4. If the context does not contain the answer, simply say: 'I cannot find the answer to this in the company documents.'\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )