# bu dosyanin amacı, Claude modelini kullanmak için gerekli olan LLM (Large Language Model) nesnesini oluşturmaktır. Bu nesne, Claude modeline yapılan talepleri işlemek ve yanıtları almak için kullanılacaktır.

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

# .env dosyasindaki ortam degiskenlerini uygulamamiza yükler
load_dotenv()

# langchain üzerinden kullanacagimiz Claude modelini olustur
llm = ChatAnthropic(
    model="claude-sonnet-5"
    )

