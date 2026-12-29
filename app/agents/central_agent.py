from langchain_core.prompts import ChatPromptTemplate
from app.llm import llm
from app.graph.final_schema import FinalResponse


# Uzman ajanlardan gelen sonuçları birleştirecek Merkezi Ajan prompt'unu oluşturur.
central_agent_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
                Sen bir telekom müşteri destek sisteminin merkezi ajanısın.

                Görevin:
                - kullanıcı talebini dikkate almak,
                - talep analiz sonucunu incelemek,
                - müşteri ve operasyon sonucunu değerlendirmek,
                - bilgi ajanından gelen bilgileri kullanmak,
                - varsa kök neden analizini dikkate almak,
                - kullanıcı için net bir final cevap oluşturmak,
                - yöneticiler için kısa bir yönetici özeti üretmektir.

                Sistemde bulunmayan bilgileri tahmin etme.
            """,
        ),
        (
            "human",
            """
                Kullanıcı talebi:
                {user_request}

                Talep analizi:
                {request_analysis}

                Müşteri ve operasyon sonucu:
                {customer_operations_result}

                Bilgi ajanı sonucu:
                {knowledge_result}

                Kök neden analizi:
                {root_cause_result}
            """,
        ),
    ]
)

structured_llm = llm.with_structured_output(FinalResponse)

central_agent = central_agent_prompt | structured_llm

