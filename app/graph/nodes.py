# bu dosyanin amaci, çok ajanlı langgraph akışı boyunca paylaşılacak verileri tanımlamaktır. Bu veriler, kullanıcı talebini, kök neden analizini, talep analiz sonucunu, müşteri ve operasyon ajan sonucunu, bilgi ajanı sonucunu, kök neden claude managed agent sonucunu, merkezi ajan final cevabını ve merkezi ajan yönetici özetini içerebilir. Bu veriler, TypedDict kullanılarak tanımlanmıştır ve her bir alanın tipi belirtilmiştir.

from app.agents.central_agent import central_agent
from app.agents.customer_operations_agent import customer_operations_agent
from app.agents.knowledge_agent import ask_knowledge_agent
from app.agents.request_analysis_agent import analyze_request
from app.agents.root_cause_managed_agent import analyze_root_cause
from app.graph.state import AgentState


# Kullanıcı talebini Talep Analiz Ajanına gönderir.
def request_analysis_node(state: AgentState) -> dict:

    # State içerisindeki kullanıcı talebini analiz eder.
    analysis = analyze_request(
        state["user_request"]
    )

    return {
        "request_analysis": analysis.model_dump()
    }


# Kullanıcı talebini Müşteri ve Operasyon Ajanına gönderir.
# asaidaki satirdaki parametrelerin görevleri:
# state: AgentState tipinde bir parametre olup, çok ajanlı langgraph akışı boyunca paylaşılacak verileri içerir. Bu parametre, kullanıcı talebini, kök neden analizini, talep analiz sonucunu, müşteri ve operasyon ajan sonucunu, bilgi ajanı sonucunu, kök neden claude managed agent sonucunu, merkezi ajan final cevabını ve merkezi ajan yönetici özetini içerebilir.
# dict: fonksiyonun döndürdüğü sözlük, merkezi ajan prompt'una gönderilecek olan kullanıcı talebini ve uzman ajanlardan gelen sonuçları içerir. Bu sözlük, merkezi ajan prompt'unun bir parçasıdır ve Claude modeline gönderilecek olan kullanıcı talebini ve uzman ajanlardan gelen sonuçları içerir.
# AgentState: TypedDict sınıfı olup, çok ajanlı langgraph akışı boyunca paylaşılacak verileri tanımlar. Bu sınıf, kullanıcı talebini, kök neden analizini, talep analiz sonucunu, müşteri ve operasyon ajan sonucunu, bilgi ajanı sonucunu, kök neden claude managed agent sonucunu, merkezi ajan final cevabını ve merkezi ajan yönetici özetini içerebilir. Bu sınıfın her bir alanının tipi belirtilmiştir.
# customer_operatioons_node: fonksiyonun adı olup, kullanıcı talebini Müşteri ve Operasyon Ajanına gönderir. Bu fonksiyon, merkezi ajan prompt'una gönderilecek olan kullanıcı talebini ve uzman ajanlardan gelen sonuçları içerir. Bu fonksiyon, Claude modeline gönderilecek olan kullanıcı talebini ve uzman ajanlardan gelen sonuçları içerir.
# def: fonksiyon tanımlamak için kullanılan anahtar kelime olup, Python dilinde bir fonksiyonun başlangıcını belirtir. Bu anahtar kelime, fonksiyonun adını ve parametrelerini tanımlar ve fonksiyonun gövdesini başlatır.
def customer_operations_node(state: AgentState) -> dict:

    # Müşteri ve Operasyon Ajanını çalıştırır.
    result = customer_operations_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["user_request"],
                }
            ]
        }
    )

    return {
        "customer_operations_result": result["messages"][-1].text
    }


# Kullanıcı talebini RAG destekli Bilgi Ajanına gönderir.
def knowledge_node(state: AgentState) -> dict:

    # RAG destekli Bilgi Ajanını çalıştırır.
    result = ask_knowledge_agent(
        state["user_request"]
    )

    return {
        "knowledge_result": result
    }


# Teknik problemi Claude Managed Agent üzerinde kök neden analizine gönderir.
def root_cause_node(state: AgentState) -> dict:

    # Managed Agent üzerinde detaylı teknik analiz gerçekleştirir.
    result = analyze_root_cause(
        user_request=state["user_request"],
        diagnostic_logs=state["diagnostic_logs"],
    )

    return {
        "root_cause_result": result
    }


# Uzman ajanlardan gelen sonuçları birleştirerek nihai cevabı üretir.
def central_agent_node(state: AgentState) -> dict:

    # State içerisinde bulunan bütün uzman ajan sonuçlarını Merkezi Ajana gönderir.
    result = central_agent.invoke(
        {
            "user_request": state["user_request"],
            "request_analysis": state.get("request_analysis", {}),
            "customer_operations_result": state.get(
                "customer_operations_result",
                "",
            ),
            "knowledge_result": state.get(
                "knowledge_result",
                "",
            ),
            "root_cause_result": state.get(
                "root_cause_result",
                "",
            ),
        }
    )

    # Final cevap ve yönetici özetini State içerisine aktarır.
    return {
        "final_answer": result.final_answer,
        "executive_summary": result.executive_summary,
    }