from app.rag.ingestion.pdf_parser import extract_text
from app.rag.ingestion.chunker import chunk_text


text = extract_text("../data/textbooks/sample.pdf")

chunks = chunk_text(text)

print(f"Number of chunks: {len(chunks)}")

print("\n--- FIRST CHUNK ---\n")
print(chunks[0])