 

import os

from anthropic import Anthropic
from dotenv import load_dotenv


# .env dosyasındaki environment değişkenlerini yükler.
load_dotenv()


# Anthropic API istemcisini oluşturur.
client = Anthropic()


# Claude Managed Agent üzerinden kök neden analizi çalıştırır.
def analyze_root_cause(
    user_request: str,
    diagnostic_logs: str,
) -> str:

    # .env dosyasındaki agent ve environment ID değerlerini kullanarak session başlatır.
    session = client.beta.sessions.create(
        agent=os.environ["ROOT_CAUSE_AGENT_ID"],
        environment_id=os.environ["ROOT_CAUSE_ENVIRONMENT_ID"],
        title="Root Cause Analysis",
    )

    task = f"""
Kullanıcı talebi:
{user_request}

Teknik loglar:
{diagnostic_logs}

Logları incele.

Muhtemel kök nedeni belirle.
Kullandığın kanıtları belirt.
Önerilen teknik aksiyonu yaz.
"""

    response_parts = []

    # Managed Agent session event akışını açar.
    with client.beta.sessions.events.stream(session.id) as stream:

        # Teknik inceleme görevini Managed Agent'a gönderir.
        client.beta.sessions.events.send(
            session.id,
            events=[
                {
                    "type": "user.message",
                    "content": [
                        {
                            "type": "text",
                            "text": task,
                        }
                    ],
                }
            ],
        )

        # Agent tamamlanana kadar gelen event'leri işler.
        for event in stream:
            if event.type == "agent.message":
                for block in event.content:
                    if hasattr(block, "text"):
                        response_parts.append(block.text)

            elif event.type == "session.status_idle":
                break

    # Managed Agent'ın ürettiği cevabı döndürür.
    return "\n".join(response_parts)