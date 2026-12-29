# Bu dosya, Claude ajanının sorgulayacağı örnek müşteri verilerini ve sistemdeki paketleri tutar.
# ileride bu veriler bir veritabanından veya başka bir kaynaktan alınabilir, ancak şimdilik örnek veriler olarak burada tutuluyor.

# Ajanın sorgulayacağı örnek müşteri bilgilerini tutar.
CUSTOMERS = {
    "CUST-1001": {
        "customer_id": "CUST-1001",
        "city": "Berlin",
        "district": "Kreuzberg",
        "package_code": "FIBER100",
        "status": "active",
    },
    "CUST-1002": {
        "customer_id": "CUST-1002",
        "city": "İstanbul",
        "district": "Kadıköy",
        "package_code": "CloudFiber200",
        "status": "active",
    },
    "CUST-1003": {
        "customer_id": "CUST-1003",
        "city": "Frankfurt",
        "district": "Sachsenhausen",
        "package_code": "PeeringFiber300",
        "status": "active",
    },
}


# Sistemde bulunan örnek internet paketlerini tutar.
PACKAGES = {
    "FIBER100": {
        "name": "Fiber 100 Mbps",
        "speed": "100 Mbps",
        "monthly_price": 50,
    },
    "CloudFiber200": {
        "name": "Cloud Fiber 200 Mbps",
        "speed": "200 Mbps",
        "monthly_price": 150,
    },
    "PeeringFiber300": {
        "name": "Peering Fiber 300 Mbps",
        "speed": "300 Mbps",
        "monthly_price": 250,
    },
}


# Aktif bölgesel arızaları tutar.
OUTAGES = [
    {
        "city": "Berlin",
        "district": "Kreuzberg",
        "description": "Fiber infrastructure outage",
        "estimated_resolution": "22:30",
    },
    {
        "city": "Frankfurt",
        "district": "Sachsenhausen",
        "description": "Regional power outage affecting VDSL services",
        "estimated_resolution": "21:00",
    },
]


# Oluşturulan teknik destek ticket kayıtlarını tutar.
TICKETS = []