from sentence_transformers import SentenceTransformer
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)

def embed_text(text: str):
    return model.encode(text)

def embed_texts(texts: list[str]):
    return model.encode(texts)    