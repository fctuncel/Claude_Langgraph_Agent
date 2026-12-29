# bu dosyanin amaci 

from app.llm import llm
from app.prompts import knowledge_prompt
from app.rag.retriever import retrieve_documents

knowledge_chain = knowledge_prompt | llm

# kullanıcı sorusuna rag destekli cevap
def ask_knowledge_agent(question: str) -> str:

    documents = retrieve_documents(question)

    # claude için context metni oluşturma 
    context = "\n\n".join(document.page_content for document in documents)

    response = knowledge_chain.invoke(
        {
            "question": question,
            "context": context
        }
    )

    return response.text

