import os
import json
from tqdm import tqdm
from dotenv import load_dotenv
from pinecone import Pinecone,ServerlessSpec

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV", "us-east-1")
INDEX_NAME = "bible-embeddings"
NAMESPACE = "bible"

pc = Pinecone(api_key=PINECONE_API_KEY)

if not pc.has_index(INDEX_NAME):
    pc.create_index_for_model(
        name=INDEX_NAME,
        cloud="aws",
        region="us-east-1",
        embed={
            "model":"llama-text-embed-v2",
            "field_map":{"text": "chunk_text"}
        } 
    )
index_info = pc.describe_index(INDEX_NAME)
print(index_info)
index = pc.Index(INDEX_NAME)

def chunk_text(text, max_length=1000):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + max_length, len(text))
        chunks.append(text[start:end])
        start = end
    return chunks

def batch(iterable, n=100):
    """Yield successive n-sized batches from iterable."""
    for i in range(0, len(iterable), n):
        yield iterable[i:i + n]

def upsert_embeddings(json_file, batch_size=90):
    with open(json_file, "r", encoding="utf-8") as f:
        pdf_texts = json.load(f)
    records = []
    for doc in tqdm(pdf_texts, desc="Processing PDFs"):
        chunks = chunk_text(doc['text'])
        for i, chunk in enumerate(chunks):
            if chunk.strip():
                record = {
                    "_id": f"{doc['filename']}_{i}",
                    "chunk_text": chunk,
                    "source": doc['filename']
                }
                records.append(record)
    # Upsert in batches
    for rec_batch in tqdm(list(batch(records, batch_size)), desc="Upserting batches"):
        index.upsert_records(NAMESPACE, rec_batch)
    print("Upserted all records to Pinecone.")

if __name__ == "__main__":
    upsert_embeddings("pdf_texts.json")