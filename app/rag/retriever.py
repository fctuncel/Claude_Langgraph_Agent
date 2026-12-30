import os
import re
from functools import lru_cache


# Metni arama için kelimelere ayır.
def tokenize(text):
    return re.findall(r"\w+", text.casefold())


# BM25 arama indeksini oluştur.
@lru_cache(maxsize=1)
def get_bm25_index():

    from rank_bm25 import BM25Okapi
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from app.data.knowledge_documents import KNOWLEDGE_DOCUMENTS

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(
        KNOWLEDGE_DOCUMENTS
    )

    corpus = [
        tokenize(doc.page_content)
        for doc in chunks
    ]

    index = BM25Okapi(corpus)

    return index, chunks, corpus


# Seçilen RAG motoru üzerinden dokümanları getir.
def retrieve_documents(query: str, k: int = 3):

    backend = os.getenv("RAG_BACKEND", "vector").lower()

    if backend == "bm25":

        index, chunks, corpus = get_bm25_index()

        tokens = tokenize(query)

        if not tokens:
            return []

        scores = index.get_scores(tokens)

        ranked = sorted(
            range(len(chunks)),
            key=lambda i: scores[i],
            reverse=True
        )

        matches = [
            chunks[i]
            for i in ranked
            if set(tokens).intersection(corpus[i])
        ]

        return matches[:k]

    if backend == "vector":

        from app.rag.vector_store import vector_store

        return vector_store.similarity_search(
            query=query,
            k=k
        )

    raise ValueError(f"Unknown RAG backend: {backend}")