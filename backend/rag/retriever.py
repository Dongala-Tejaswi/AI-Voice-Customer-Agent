# backend/rag/retriever.py

from rag.embeddings import collection


def retrieve_answer(query: str, k: int = 3) -> list[str]:
    if not query.strip():
        return []

    try:
        count = collection.count()
        if count == 0:
            return []

        results = collection.query(
            query_texts=[query],
            n_results=min(k, count),
        )

        documents = results.get("documents", [[]])
        return documents[0] if documents and documents[0] else []

    except Exception as exc:
        print(f"RAG retrieval error: {exc}")
        return []
