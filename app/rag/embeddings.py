#  bu dosya orijinal egitimde yok, Render'deki 512 Mb hafiza sorununu asma cercevesinde Langchain'in FastEmbedEmbedding etegrasyonuyla ilgili sorunun cüzmek icin olusturuldu. 

from fastembed import TextEmbedding
from langchain_core.embeddings import Embeddings


class LocalFastEmbedEmbeddings(Embeddings):

    def __init__(self):
        self.model = TextEmbedding(
            model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
            threads=1
        )

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [
            embedding.tolist()
            for embedding in self.model.embed(texts, batch_size=8)
        ]

    def embed_query(self, text: str) -> list[float]:
        return next(self.model.embed([text])).tolist()