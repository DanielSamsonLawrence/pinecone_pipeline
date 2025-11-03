import os
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV", "us-east-1")
INDEX_NAME = "bible-embeddings"
NAMESPACE = "bible"

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)

def query_pinecone(query, top_k=5):
    results = index.search(
        namespace=NAMESPACE,
        query={
            "top_k": top_k,
            "inputs": {
                "text": query
            }
        }
    )
    for hit in results['result']['hits']:
        print(f"id: {hit['_id']}")
        print(f"Score: {hit['_score']:.2f}")
        print(f"Source: {hit['fields'].get('source', '')}")
        print(f"Text: {hit['fields'].get('chunk_text', '')[:300]}...\n")

if __name__ == "__main__":
    user_query = input("Enter your query: ")
    query_pinecone(user_query)