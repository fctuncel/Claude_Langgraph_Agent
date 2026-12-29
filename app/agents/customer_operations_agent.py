from langchain.agents import create_agent

from app.llm import llm
from app.tools.customer_tools import get_customer_info
from app.tools.outage_tools import check_regional_outage
from app.tools.package_tools import get_package_info
from app.tools.ticket_tools import create_ticket

tools = [
    get_customer_info,
    get_package_info,
    check_regional_outage,
    create_ticket
]

customer_operations_agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt =(
        "Sen bir telekom müşteri ve operasyon ajanısın. "
        "Müşteri ve operasyon bilgilerine ulaşmak için sana verilen tool'ları kullan. "
        "Sistemde bulunmayan bilgileri tahmin etme. "
        "Müşteri bilgilerini customer_id üzerinden sorgula. "
        "Kullanıcı açıkça destek kaydı oluşturulmasını istediğinde ticket oluştur."
    ),
)