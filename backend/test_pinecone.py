from app.rag.embeddings.embedding_model import embed_text
from app.rag.vector_store.pinecone_store import query_chunks


question = "What is electric charge?"

query_embedding = embed_text(question)

results = query_chunks(query_embedding)

for match in results.matches:
    print("\nScore:", match.score)
    print("Text:", match.metadata["text"])