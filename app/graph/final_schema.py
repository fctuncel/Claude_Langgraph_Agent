from pydantic import BaseModel, Field

class FinalResponse(BaseModel):

    final_answer: str = Field(
        description="Kullanıcının talebine verilen nihai cevap"
    )
    executive_summary: str = Field(
        description="Talep ve yapılan işlemlerin kısa yönetici özeti"
    )
    