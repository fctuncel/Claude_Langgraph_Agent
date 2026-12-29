from langgraph.graph import END, START, StateGraph

from app.graph.nodes import (
    central_agent_node,
    customer_operations_node,
    knowledge_node,
    request_analysis_node,
    root_cause_node,
)
from app.graph.state import AgentState


# Talep türüne göre ilk uzman ajanı belirler.
def route_after_analysis(state: AgentState) -> str:

    # Talep Analiz Ajanının belirlediği talep türünü alır.
    request_type = state["request_analysis"]["request_type"]

    # Teknik sorun ve paket taleplerini Operasyon Ajanına yönlendirir.
    if request_type in [
        "technical_issue",
        "package_info",
    ]:
        return "customer_operations_agent"

    # Diğer talepleri RAG Bilgi Ajanına yönlendirir.
    return "knowledge_agent"


# Bilgi Ajanından sonra hangi node'un çalışacağını belirler.
def route_after_knowledge(state: AgentState) -> str:

    # Teknik problemlerde Kök Neden Analizi Ajanını çalıştırır.
    if state["request_analysis"]["request_type"] == "technical_issue":
        return "root_cause_agent"

    # Diğer talepleri doğrudan Merkezi Ajana gönderir.
    return "central_agent"


# Çok ajanlı LangGraph yapısını oluşturur.
workflow = StateGraph(AgentState)


# Sistemdeki bütün ajan node'larını graph'a ekler.
workflow.add_node(
    "request_analysis_agent",
    request_analysis_node,
)

workflow.add_node(
    "customer_operations_agent",
    customer_operations_node,
)

workflow.add_node(
    "knowledge_agent",
    knowledge_node,
)

workflow.add_node(
    "root_cause_agent",
    root_cause_node,
)

workflow.add_node(
    "central_agent",
    central_agent_node,
)


# Akışı Talep Analiz Ajanından başlatır.
workflow.add_edge(
    START,
    "request_analysis_agent",
)


# Talep türüne göre uzman ajan yönlendirmesi yapar.
workflow.add_conditional_edges(
    "request_analysis_agent",
    route_after_analysis,
)


# Operasyon sonucundan sonra Bilgi Ajanını çalıştırır.
workflow.add_edge(
    "customer_operations_agent",
    "knowledge_agent",
)


# Bilgi sonucuna göre Managed Agent veya Merkezi Ajanı seçer.
workflow.add_conditional_edges(
    "knowledge_agent",
    route_after_knowledge,
)


# Kök neden analizinden sonra sonucu Merkezi Ajana gönderir.
workflow.add_edge(
    "root_cause_agent",
    "central_agent",
)


# Merkezi Ajan tamamlandıktan sonra graph'ı bitirir.
workflow.add_edge(
    "central_agent",
    END,
)


# Graph yapısını çalıştırılabilir hale getirir.
multi_agent_graph = workflow.compile()