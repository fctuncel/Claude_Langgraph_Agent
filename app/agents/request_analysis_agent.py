# bu dosyanin amaci, Claude modeline gönderilecek müşteri taleplerini analiz etmek için kullanılacak bir ajan oluşturmaktır. Bu ajan, kullanıcı taleplerini analiz eden bir sistem mesajı ve kullanıcı taleplerini içeren bir insan mesajından oluşan bir prompt şablonunu kullanarak, Claude modeline yapılan talepleri işlemek ve yanıtları almak için kullanılacaktır.

from app.llm import llm
from app.prompts import request_analysis_prompt
from app.schema import RequestAnalysis

structured_llm = llm.with_structured_output(RequestAnalysis, method="json_schema")

request_analysis_agent = request_analysis_prompt | structured_llm

def analyze_request(request: str) -> RequestAnalysis:
    return request_analysis_agent.invoke({
        "request": request
        })




  