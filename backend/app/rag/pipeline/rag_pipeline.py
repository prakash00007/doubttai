from app.rag.embeddings.embedding_model import embed_text
from app.rag.vector_store.pinecone_store import query_chunks
from app.rag.generation.llm import generate_answer

def answer_question(question):
    query_embedding = embed_text(question)

    results = query_chunks(query_embedding)

    context = "\n\n".join(
        match["metadata"]["text"]
        for match in results["matches"]
    )

    answer = generate_answer(question, context)

    return answer