# backend/rag/embeddings.py

import chromadb

from config.settings import settings

client = chromadb.PersistentClient(path=settings.CHROMA_DB_PATH)

collection = client.get_or_create_collection(
    name="customer_support_docs",
)
