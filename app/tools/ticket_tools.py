# bu dosyanin amaci, teknik destek ticketlerini oluşturmak ve yönetmek için gerekli araçları sağlamaktır. Bu araçlar, belirli bir müşteri için yeni bir ticket oluşturmak için kullanılabilir.

from langchain.tools import tool
from app.data.customer_data import CUSTOMERS, TICKETS

@tool
def create_ticket(customer_id: str, issue: str, priority: str = "medium") -> dict:
    """
        Müşteri problemi için yeni bir teknik destek ticket kaydı oluşturur.
    """

    if customer_id.upper() not in CUSTOMERS:
        return {
            "created": False,
            "message": "Customer ID not found. Cannot create ticket."
        }

    # yeni ticket id
    ticket_id = f"TKT-{len(TICKETS) + 1:04d}"

    # yeni ticket kaydını oluştur
    ticket = {
        "ticket_id": ticket_id,
        "customer_id": customer_id.upper(),
        "issue": issue,
        "priority": priority,
        "status": "open"
    }

    TICKETS.append(ticket)

    return {
        "created": True,
        "ticket": ticket
    }