# Bu dosyanin amaci, kesintileri kontrol etmek ve yönetmek için gerekli araçları sağlamaktır. Bu araçlar, belirli bir şehir ve bölgedeki aktif internet kesintilerini kontrol etmek için kullanılabilir.

from langchain.tools import tool
from app.data.customer_data import OUTAGES

@tool
def check_regional_outage(city: str, district: str) -> dict:
    """
        Belirtilen şehir ve bölgede aktif internet arızası olup olmadığını kontrol eder.
    """

    for outage in OUTAGES:
        if (
            outage["city"].casefold() == city.casefold() and outage["district"].casefold() == district.casefold()
        ):
            return {
                "outage_found": True,
                "outage": outage
            }

    return {
        "outage_found": False,
        "message": "There is no outage in the specified city and district."
    }