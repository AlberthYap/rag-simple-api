from fastapi import FastAPI, HTTPException
from app.logger import configure_logging
from app.schemas import QuestionRequest, RAGResponse
from app.rag_service import answer_question
import logging

configure_logging()

logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask", response_model=RAGResponse)
def ask_question(request: QuestionRequest) -> RAGResponse:
    try:
        result = answer_question(request.question)
        return RAGResponse(**result)
    except Exception as e:
        logger.exception(e)
        raise HTTPException(status_code=500, detail="Internal server error")
