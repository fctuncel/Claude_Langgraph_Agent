# bu dosyanin amacı, Claude modeline gönderilecek örnek müşteri taleplerini tutmaktır. Bu talepler, Claude modelinin müşteri hizmetleri senaryolarında nasıl yanıt vereceğini test etmek için kullanılabilir.

sample_request = (
    {
        "id": 1,
        "text": "Merhaba, siparişimin durumu hakkında bilgi almak istiyorum.",
    },
    {
        "id": 2,
        "text": "Ürünümün teslimat tarihi ne zaman?",
    },
    {
        "id": 3,
        "text": "Siparişimi iptal etmek istiyorum, nasıl yapabilirim?",
    },
    {
        "id": 4,
        "text": "Ürünüm hasarlı geldi, ne yapmam gerekiyor?",
    },
    {
        "id": 5,
        "text": "Siparişimi değiştirmek istiyorum, hangi adımları izlemeliyim?",
    },
)