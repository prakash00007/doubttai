from fastapi import FastAPI
from app.rag.pipeline.rag_pipeline import answer_question


app = FastAPI()


@app.get("/")
def home():
    return {"message": "DoubtAI API is running"}

@app.post("/ask")
def ask_question(question: str):
    answer = answer_question(question)

    return {
        "question": question,
        "answer": answer
    }