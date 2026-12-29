from langchain.tools import tool
from app.data.customer_data import CUSTOMERS, PACKAGES

@tool
def get_package_info(package_code: str) -> dict:
    """
    Bu araç, verilen paket koduna göre paket bilgilerini döndürür.
    """
    package_info = PACKAGES.get(package_code.upper())
    if package_info is None:
        return {
            "found": False,
            "message": "No package found."
        }

    return {
        "found": True,
        "package_code": package_code.upper(),
        "package": package_info
    }