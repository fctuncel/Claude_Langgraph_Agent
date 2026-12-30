from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from app.data.knowledge_documents import KNOWLEDGE_DOCUMENTS
from app.rag.embeddings import LocalFastEmbedEmbeddings


# Bilgi dokümanlarını parçalara ayır.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(KNOWLEDGE_DOCUMENTS)


# Kendi ONNX tabanlı embedding adaptörümüz.
embedding_model = LocalFastEmbedEmbeddings()


# Vektör veritabanının oluşturulması.
vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embedding_model
)