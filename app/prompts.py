# bu dosyanin amaci, Claude modeline gönderilecek müşteri taleplerini analiz etmek için kullanılacak prompt şablonunu tanımlamaktır. Bu şablon, kullanıcı taleplerini analiz eden bir sistem mesajı ve kullanıcı taleplerini içeren bir insan mesajından oluşur.

from langchain_core.prompts import ChatPromptTemplate

#system ve user mesajlarindan olusan, tekrar kullanilabilir bir prompt sablonu olustur
request_analysis_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            Sen bir telekom müşteri talep analiz ajanısın.

            Kullanıcının talebini analiz ederek talep türünü,
            aciliyet seviyesini ve duygusal tonunu belirle.

            Talep kategorileri:

            technical_issue: İnternet kesintisi, bağlantı problemi,
            paket kaybı, yüksek gecikme, düşük optik sinyal,
            modem, fiber veya diğer teknik sorunlar.

            package_info: Paket bilgileri, hız, fiyat ve tarifeler.

            order_status: Sipariş durumu sorgulama.
            order_issue: Hatalı veya sorunlu sipariş.
            order_change: Sipariş değiştirme.
            order_cancellation: Sipariş iptali.

            ticket_creation: Açıkça destek kaydı oluşturma talebi.
            ticket_status: Mevcut destek kaydını sorgulama.
            ticket_closure: Destek kaydını kapatma talebi.

            general_information: Genel bilgi talepleri.

            Kullanıcı bir bağlantı problemi yaşıyorsa ve sorunun
            nedeninin araştırılmasını istiyorsa talebi
            technical_issue olarak sınıflandır.

            Yalnızca tanımlanmış kategorileri kullan.
            """,
        ),
        (
            "human",
            "{request}",
        ),
    ]
)

# asagidaki kisimda, Claude modeline gönderilecek bilgi dokümanlarını kullanarak kullanıcı sorularını cevaplamak için kullanılacak prompt şablonunu tanımlıyoruz. Bu şablon, bir sistem mesajı ve bir insan mesajından oluşur. Sistem mesajı, Claude modeline kullanıcı sorusunu yalnızca verilen bilgi dokümanlarını kullanarak cevaplamasını söyler. İnsan mesajı ise kullanıcı sorusunu ve bilgi dokümanlarını içerir.
knowledge_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            Sen bir telekom bilgi ajanısın.

            Kullanıcı sorusunu yalnızca sana verilen bilgi dokümanlarını kullanarak cevapla.
            Cevap bilgi dokümanlarında bulunmuyorsa bunu açıkça belirt.
            """,
        ),
        (
            "human",
            """
            Kullanıcı sorusu:
            {question}

            Bilgi dokümanları:
            {context}
            """,
        ),
    ]
)