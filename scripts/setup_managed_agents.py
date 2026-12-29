# bu dosyanin amaci, Claude Managed Agents API'sini kullanarak bir kök neden analizi ajanı ve onun çalışacağı bir cloud environment oluşturmak için gerekli olan betiği sağlamaktır. Bu betik, Anthropic API istemcisini kullanarak Managed Agent'ı ve onun çalışacağı environment'ı oluşturur ve daha sonraki session'larda kullanılacak ID değerlerini gösterir.

from anthropic import Anthropic
from dotenv import load_dotenv


# .env dosyasındaki Anthropic API anahtarını yükler.
load_dotenv()


# Anthropic Managed Agents API istemcisini oluşturur.
client = Anthropic()


# Teknik logları inceleyecek Kök Neden Analizi Ajanını oluşturur.
agent = client.beta.agents.create(
    name="Root Cause Analysis Agent",
    model="claude-sonnet-5",
    system=(
        "Sen bir telekom kök neden analizi ajanısın. "
        "Sana verilen bağlantı ve modem loglarını detaylı şekilde incele. "
        "Gerekirse bash veya Python kullanarak loglarda tekrar eden hata örüntülerini analiz et. "
        "Sonuçta muhtemel kök nedeni, kanıtları ve önerilen aksiyonu kısa şekilde açıkla."
    ),
    tools=[
        {
            "type": "agent_toolset_20260401",
            "default_config": {
                "enabled": False
            },
            "configs": [
                {
                    "name": "bash",
                    "enabled": True,
                },
                {
                    "name": "read",
                    "enabled": True,
                },
                {
                    "name": "write",
                    "enabled": True,
                },
            ],
        }
    ],
)


# Managed Agent'ın çalışacağı Anthropic cloud environment'ını oluşturur.
environment = client.beta.environments.create(
    name="root-cause-analysis-env",
    config={
        "type": "cloud",
        "networking": {
            "type": "unrestricted"
        },
    },
)


# Daha sonraki session'larda kullanılacak ID değerlerini gösterir.
print(f"ROOT_CAUSE_AGENT_ID={agent.id}")
print(f"ROOT_CAUSE_ENVIRONMENT_ID={environment.id}")