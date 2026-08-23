from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.pipeline.rag_pipeline import answer_question


app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


class AnswerResponse(BaseModel):
    question: str
    answer: str


@app.get("/")
def home():
    return {"message": "DoubtAI API is running"}


@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    answer = answer_question(request.question)

    return {
        "question": request.question,
        "answer": answer
    }