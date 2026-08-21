import os

from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY is not set")

pc = Pinecone(api_key=PINECONE_API_KEY)

INDEX_NAME = "doubtai"

index = pc.Index(INDEX_NAME)


def upsert_chunks(chunks, embeddings):
    vectors = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        vectors.append({
            "id": f"chunk-{i}",
            "values": embedding.tolist(),
            "metadata": {
                "text": chunk
            }
        })

    index.upsert(vectors=vectors)

def query_chunks(query_embedding, top_k: int = 3):
    results = index.query(
    vector=query_embedding.tolist(),
    top_k=top_k,
    include_metadata=True
    )

    return results 