from typing import TypedDict


# Çok ajanlı LangGraph akışı boyunca paylaşılacak veriler
class AgentState(TypedDict, total=False):

    user_request: str  # Kullanıcı talebi

    diagnostic_logs: str  # Teknik diagnostik logları

    request_analysis: dict  # Talep analiz ajanı

    customer_operations_result: str  # Müşteri ve operasyon ajanı

    knowledge_result: str  # RAG bilgi ajanı

    root_cause_result: str  # Claude Managed Agent

    final_answer: str  # Nihai müşteri cevabı

    executive_summary: str  # Yönetici özeti