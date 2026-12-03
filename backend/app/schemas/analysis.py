from pydantic import Field, BaseModel


class AnalyzeRequest(BaseModel):
    target_text: str = Field(..., min_length=1, max_length=500)
    context_text: str = Field(..., min_length=1, max_length=4000)
