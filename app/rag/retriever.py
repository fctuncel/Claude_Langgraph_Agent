# bu dosyanin amaci, FAISS üzerinden vektör database'ini oluşturmak ve yönetmek için gerekli araçları sağlamaktır. Bu araçlar, belirli bir metin koleksiyonunu alıp, onu vektörlere dönüştürerek FAISS üzerinde saklamak ve daha sonra benzerlik araması yapmak için kullanılabilir.
# yani README dosyasindaki "Retrieval-Augmented Generation (RAG)" bölümünde 5 numaralı adımda anlatılan işlemleri gerçekleştirmek için gerekli olan kodları içerir.

from app.rag.vector_store import vector_store

def retrieve_documents(query: str, k: int = 3):
    #Hemen asagida: Kullanicinin sorusunu al, vector database'e git, similarity search yap, ve en benzer k tane dokumanı (chunk) döndür.
    documents = vector_store.similarity_search(query=query, k=k)

    return documents