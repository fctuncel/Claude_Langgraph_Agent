from langchain.tools import tool
from app.data.customer_data import CUSTOMERS

@tool
def get_customer_info(customer_id: str) -> dict:
    """
    Bu araç, verilen müşteri kimliğine göre müşteri bilgilerini döndürür.
    """
    customer_info = CUSTOMERS.get(customer_id.upper())
    if customer_info is None:
        return {
            "found": False,
            "message": "No customer found."
        }

    return {
        "found": True,
        "customer": customer_info
    }