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

class OpenAICompatProvider:
    def __init__(self, base_url: str, api_key: str, model: str, timeout: float) -> None:
        self.model = model
        self._client = AsyncOpenAI(base_url=base_url, api_key=api_key, timeout=timeout)

    async def analyze_phrase(self, target_text: str, context_text: str) -> LLMAnalysisPayload:
        user_prompt =  f'Target phrase: "{target_text}"\nContext sentence: "{context_text}"'
        response = await self._client.chat.completions.parse(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            response_format=LLMAnalysisPayload,
            temperature=0.2,
        )
        parsed = response.choices[0].message.parsed
        if parsed is None:
            raise ValueError('LLM returned empty parsed response')
        return parsed

    async def close(self) -> None:
        await self._client.close()
