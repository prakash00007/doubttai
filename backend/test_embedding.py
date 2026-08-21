from app.rag.ingestion.pdf_parser import extract_text
from app.rag.ingestion.chunker import chunk_text
from app.rag.embeddings.embedding_model import embed_texts


text = extract_text("../data/textbooks/sample.pdf")

chunks = chunk_text(text)

embeddings = embed_texts(chunks)

print(f"Number of chunks: {len(chunks)}")
print(f"Embeddings shape: {embeddings.shape}")
print("\nFirst embedding:")
print(embeddings[0][:10])