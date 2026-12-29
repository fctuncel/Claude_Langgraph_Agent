from app.data.diagnostic_logs import DIAGNOSTIC_LOGS
from app.graph.workflow import multi_agent_graph

user_request = (
    "Müşteri ID: CUST-1002. "
    "İnternet bağlantım son iki gündür aralıklı olarak kesiliyor. "
    "Bölgemde bir arıza olup olmadığını kontrol edin ve problemin nedenini araştırın."
)

result = multi_agent_graph.invoke(
    {
        "user_request": user_request,
        "diagnostic_logs": DIAGNOSTIC_LOGS
    }
)

print("Talep analizi:")
print(result["request_analysis"])
print()

print("Müşteri ve operasyon sonucu")
print(result.get("customer_operations_result", "Bu ajan çalıştırılmadı"))
print()

print("RAG:")
print(result.get("knowledge_result", "Bu ajan çalıştırılmadı"))
print()

print("Kök neden analizi")
print(result.get("root_cause_result", "Kök neden analizi gerekli görülmedi"))
print()

print("Yönetici özeti")
print(result["executive_summary"])

print()
print("Nihai müşteri cevabı:")
print(result["final_answer"])
