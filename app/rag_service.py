import time
import logging

from app.embedding import embed_text
from app.vector_store import search
from app.llm import generate_answer
from app.config import get_settings

logger = logging.getLogger(__name__)

settings = get_settings()

def build_prompt(context: str, question: str) -> str:
    return f"""
Answer the question using only the context below.
If the answer is not found in the context, say: Not available in the documents.

Context:
{context}

Question:
{question}

Answer:
""".strip()


def answer_question(question: str) -> dict:
    # Start time
    start_time = time.time()

    logger.info(f"Received question: {question}")

    # Embed query vector
    query_vector = embed_text(question)
    results = search(query_vector, limit=settings.top_k)

    # Filter results by similarity threshold
    filtered_results = [
        r for r in results if r.score >= settings.similarity_threshold
    ]

    # If no results found, return empty response
    if not filtered_results:
        processing_time = int((time.time() - start_time) * 1000)
        return {
            "data": {
                "answer": "Sorry, I don't know the answer.",
                "sources": []
            },
            "meta": {
                "retrieved_documents": 0,
                "model": settings.llm_model,
                "processing_time_ms": processing_time
            }
        }

    # Get retrieved texts
    retrieved_texts = [r.payload["text"] for r in filtered_results]

    # Build context
    context = "\n".join(retrieved_texts)

    # Truncate context if it exceeds max_context_chars
    if len(context) > settings.max_context_chars:
        context = context[:settings.max_context_chars]

    # Build prompt
    prompt = build_prompt(context, question)

    # Generate answer
    answer = generate_answer(prompt)

    # If no answer found, return empty response
    if not answer:
        answer = "Not available in the documents."

    # Calculate processing time
    processing_time = int((time.time() - start_time) * 1000)

    return {
        "data": {
            "answer": answer,
            "sources": [
                {
                    "text": r.payload["text"],
                    "score": round(r.score, 4)
                }
                for r in filtered_results
            ]
        },
        "meta": {
            "retrieved_documents": len(filtered_results),
            "model": settings.llm_model,
            "processing_time_ms": processing_time
        }
    }
