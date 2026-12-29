from typing import Literal
from pydantic import BaseModel, Field


class RequestAnalysis(BaseModel):

    request_type: Literal[
        "technical_issue",
        "package_info",
        "order_status",
        "order_issue",
        "order_change",
        "order_cancellation",
        "ticket_creation",
        "ticket_status",
        "ticket_closure",
        "general_information"
    ] = Field(..., description="Kullanıcı talebinin türü")

    urgency_level: Literal[
        "Cok Kritik",
        "Öncelikli",
        "Normal",
        "Düşük",
        "Bilgi Talebi"
    ] = Field(..., description="Talebin aciliyet seviyesi")

    sentiment: Literal[
        "positive",
        "negative",
        "neutral"
    ] = Field(..., description="Kullanıcı talebinin duygusal tonu")