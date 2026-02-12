from pydantic import BaseModel
from typing import List


class QuestionRequest(BaseModel):
    question: str


class SourceItem(BaseModel):
    text: str
    score: float


class ResponseData(BaseModel):
    answer: str
    sources: List[SourceItem]


class ResponseMeta(BaseModel):
    retrieved_documents: int
    model: str
    processing_time_ms: int


class RAGResponse(BaseModel):
    data: ResponseData
    meta: ResponseMeta
