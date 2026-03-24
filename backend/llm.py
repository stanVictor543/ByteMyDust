"""
llm.py – LLM integration stub
==============================
Your friend fills in the real model call here (OpenAI, Ollama, HuggingFace, etc.).
"""

import logging

logger = logging.getLogger(__name__)


async def generate_answer(question: str, context_chunks: list[str]) -> str:
    """
    Generate an answer given a question and retrieved context chunks.

    Args:
        question:       The user's raw question.
        context_chunks: List of relevant text chunks from ChromaDB.

    Returns:
        A string answer from the LLM.

    TODO (your friend): replace the stub below with a real LLM call, e.g.:

    --- OpenAI example ---
        import openai
        context_text = "\\n\\n".join(context_chunks) or "No context available."
        prompt = build_prompt(question, context_text)
        response = await openai.ChatCompletion.acreate(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    --- Ollama (local) example ---
        import httpx
        async with httpx.AsyncClient() as client:
            r = await client.post("http://localhost:11434/api/generate", json={
                "model": "llama3",
                "prompt": build_prompt(question, "\\n\\n".join(context_chunks)),
                "stream": False,
            })
        return r.json()["response"]
    """
    logger.debug(f"generate_answer called (stub) – question: '{question}'")

    if not context_chunks:
        return (
            "I couldn't find relevant documents to answer your question. "
            "Please make sure documents have been loaded into the database."
        )

    # Stub: echo back that context was found but LLM isn't wired yet
    preview = context_chunks[0][:120] + "..." if len(context_chunks[0]) > 120 else context_chunks[0]
    return (
        f"[LLM stub] Found {len(context_chunks)} context chunk(s). "
        f"First chunk preview: \"{preview}\". "
        f"Wire up the real model in llm.py to get a proper answer."
    )


def build_prompt(question: str, context: str) -> str:
    """
    Assemble the RAG prompt sent to the LLM.
    Centralised here so all teammates can tweak it in one place.
    """
    return (
        "You are a helpful assistant. Answer the question below using ONLY "
        "the provided context. If the context does not contain enough "
        "information, say so clearly.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )