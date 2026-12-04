from pydantic import Field, BaseModel


class AnalyzeRequest(BaseModel):
    target_text: str = Field(..., min_length=1, max_length=500)
    context_text: str = Field(..., min_length=1, max_length=4000)

class LLMAnalysisPayload(BaseModel):
    lemma: str
    pos: str
    translation: str
    literal_translation: str | None = None
    gramma_explanations: str
    nuances: str | None = None
    examples: list[str] = Field(default_factory=list)

class AnalyzeResponse(BaseModel):
    context_hash: str
    target_text: str
    context_text: str
    model_name: str
    cached: bool
    analysis: LLMAnalysisPayload
