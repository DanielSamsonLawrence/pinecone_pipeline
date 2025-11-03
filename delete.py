from pinecone import Pinecone
pc = Pinecone(api_key="pcsk_5r8QyR_FajQBa876Uvu6uqM9b1MF4VFJYzJjiALdCQuxuBRt9mFCATKWvAa1xy416qZyiq")
pc.delete_index("bible-embeddings")