# Bu dosyanin amaci, elimizdeki metin koleksiyonunu alıp onu vektörlere dönüştürerek FAISS üzerinde saklamak ve daha sonra benzerlik araması yapmak için gerekli araçları sağlamaktır. Bu araçlar, belirli bir metin koleksiyonunu alıp, onu vektörlere dönüştürerek FAISS üzerinde saklamak ve daha sonra benzerlik araması yapmak için kullanılabilir.

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from langchain_community.vectorstores import FAISS

from app.data.knowledge_documents import KNOWLEDGE_DOCUMENTS

# asagida metin koleksiyonunu al, onu parçalara ayır, embedding modelini kullanarak vektörlere dönüştür ve FAISS üzerinde sakla.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 50 
)

chunks = text_splitter.split_documents(KNOWLEDGE_DOCUMENTS)

# asagida embedding modelini kullanarak vektörleri oluştur ve FAISS üzerinde sakla.
embedding_model = HuggingFaceEndpointEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
# asagidaki satirda: chunks'lari embedding modelini kullanarak vektörlere dönüştür ve FAISS üzerinde sakla.
vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embedding_model
)


