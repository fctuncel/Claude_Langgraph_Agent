# bu dosyanin amaci, uzman ajanlardan gelen sonuçları birleştirecek merkezi ajan prompt'unu oluşturmaktır. Bu prompt, kullanıcı talebini dikkate almak, talep analiz sonucunu incelemek, müşteri ve operasyon sonucunu değerlendirmek, bilgi ajanından gelen bilgileri kullanmak, varsa kök neden analizini dikkate almak, kullanıcı için net bir final cevap oluşturmak ve yöneticiler için kısa bir yönetici özeti üretmek için kullanılacaktır.

from langchain_core.prompts import ChatPromptTemplate

# Uzman ajanlardan gelen sonuçları birleştirecek Merkezi Ajan prompt'unu oluşturur.
central_agent_prompt = ChatPromptTemplate.from_messages(
    [
        ( # bu alanda su gerceklestirilir: Claude modeline, merkezi ajan olarak görev yapması ve uzman ajanlardan gelen sonuçları birleştirmesi talimatı verilir. Bu talimatlar, kullanıcı talebini dikkate almak, talep analiz sonucunu incelemek, müşteri ve operasyon sonucunu değerlendirmek, bilgi ajanından gelen bilgileri kullanmak, varsa kök neden analizini dikkate almak, kullanıcı için net bir final cevap oluşturmak ve yöneticiler için kısa bir yönetici özeti üretmek gibi görevleri içerir.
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
        ( # bu alanda su gerceklestirilir: Claude modeline, kullanıcı talebini, talep analiz sonucunu, müşteri ve operasyon sonucunu, bilgi ajanından gelen bilgileri ve varsa kök neden analizini içeren bir insan mesajı verilir. Bu mesaj, merkezi ajan prompt'unun bir parçasıdır ve Claude modeline gönderilecek olan kullanıcı talebini ve uzman ajanlardan gelen sonuçları içerir.   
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