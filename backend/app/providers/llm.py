from typing import Protocol

from openai import AsyncOpenAI

from backend.app.schemas.analysis import LLMAnalysisPayload


SYSTEM_PROMPT = (
    "You are an expert English language tutor for Russian-speaking learners. "
    "Analyze the target English word or phrase strictly within the given context sentence. "
    "Provide its dictionary base form (lemma), part of speech (pos), accurate Russian translation "
    "in this context, literal translation if it is an idiom or phrasal verb, a clear grammar "
    "explanation in Russian, usage nuances if relevant, and 1-2 short example sentences."
)


class LLMProvider(Protocol):
    async def analyze_phrase(self, target_text: str, context_text: str) -> LLMAnalysisPayload:
        ...

