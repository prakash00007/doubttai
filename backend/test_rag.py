from app.rag.pipeline.rag_pipeline import answer_question


question = "What is electric charge?"

answer = answer_question(question)

print(answer)