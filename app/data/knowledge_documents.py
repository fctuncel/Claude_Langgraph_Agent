from langchain_core.documents import Document


# Sample knowledge documents used by the RAG system.
KNOWLEDGE_DOCUMENTS = [
    Document(
        page_content=(
            "Customers experiencing internet connectivity issues should first "
            "check their modem's power supply and cable connections. "
            "The modem can be switched off and restarted after waiting "
            "approximately 30 seconds. If the connectivity issue persists, "
            "the regional outage status should be checked. If there is no "
            "active outage in the area, a technical support ticket may be "
            "created for further investigation."
        ),
        metadata={
            "source": "internet_connectivity_procedure",
        },
    ),
    Document(
        page_content=(
            "For customers requesting an internet package change, "
            "their current package and available package options should "
            "be reviewed. The customer should be informed about the "
            "connection speed and monthly price of the new package. "
            "After the package change is completed, it may take a short "
            "time for the new package features to appear in the system."
        ),
        metadata={
            "source": "package_change_procedure",
        },
    ),
    Document(
        page_content=(
            "For customers reporting unexpectedly high bills, the billing "
            "period, subscribed services and any additional charges should "
            "first be reviewed. If the customer disputes the charges, "
            "a billing investigation ticket may be created. Once the "
            "investigation is completed, the customer should be informed "
            "of the outcome."
        ),
        metadata={
            "source": "billing_dispute_procedure",
        },
    ),
    Document(
        page_content=(
            "During a regional outage, multiple customers in the same "
            "area may experience connectivity problems. If an active "
            "regional outage is identified, the customer should be "
            "informed about the outage and the estimated resolution time, "
            "if available. While the regional outage remains active, "
            "creating an additional technical support ticket for the "
            "same issue may not be necessary."
        ),
        metadata={
            "source": "regional_outage_procedure",
        },
    ),
    Document(
        page_content=(
            "Cloud customers experiencing connectivity issues between "
            "virtual machines, virtual networks or on-premises environments "
            "should first verify their VPC or VNet configuration, subnet "
            "assignments, routing tables and security rules. Network Security "
            "Groups, security groups and firewall policies should be checked "
            "for blocked traffic. For hybrid cloud connectivity, VPN tunnels, "
            "dedicated connectivity services and BGP session status should "
            "also be verified. DNS resolution and cloud service health should "
            "be checked. If the issue persists, a cloud networking support "
            "ticket should be created with the affected resource IDs, "
            "IP addresses and relevant diagnostic information."
        ),
        metadata={
            "source": "cloud_network_connectivity_procedure",
        },
    ),
    Document(
        page_content=(
            "IXP customers experiencing peering connectivity issues should "
            "first verify the physical interface status, optical signal "
            "levels, VLAN configuration and assigned peering LAN IP addresses. "
            "BGP session status, peer ASN, neighbor IP addresses and prefix "
            "advertisements should be checked. For route server peering, "
            "customers should verify route server session status, routing "
            "policies, IRR and RPKI validation, and maximum prefix limits. "
            "Interface errors, packet loss and MAC address learning should "
            "also be investigated where relevant. If the issue persists, "
            "a technical support ticket should be created with the customer "
            "ASN, affected port, BGP neighbor details and diagnostic outputs."
        ),
        metadata={
            "source": "ixp_bgp_peering_procedure",
        },
    ),
]