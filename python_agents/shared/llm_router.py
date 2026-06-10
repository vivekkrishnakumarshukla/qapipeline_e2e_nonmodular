from __future__ import annotations
import json
from typing import Type, TypeVar
from pydantic import BaseModel
from .config import settings

T = TypeVar('T', bound=BaseModel)

class DirectStructuredClient:
    """Direct API client for structured JSON decisions.

    Keep this limited to routing-grade decisions: quality score, failure classification,
    drift detection, report payloads. Do not use this for repo-wide code generation.
    """
    def __init__(self):
        self.provider = settings.direct_api_provider.lower()

    def complete_json(self, prompt: str, schema_model: Type[T], fallback: T) -> T:
        if self.provider == 'anthropic' and settings.anthropic_api_key:
            return self._anthropic_json(prompt, schema_model, fallback)
        if self.provider == 'openai' and settings.openai_api_key:
            return self._openai_json(prompt, schema_model, fallback)
        return fallback

    def _anthropic_json(self, prompt: str, schema_model: Type[T], fallback: T) -> T:
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
            resp = client.messages.create(
                model=settings.anthropic_model,
                max_tokens=2048,
                messages=[{'role': 'user', 'content': prompt + '\nReturn JSON only.'}],
            )
            text = resp.content[0].text
            return schema_model.model_validate_json(text)
        except Exception:
            return fallback

    def _openai_json(self, prompt: str, schema_model: Type[T], fallback: T) -> T:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=settings.openai_api_key)
            resp = client.responses.create(
                model=settings.openai_structured_model,
                input=prompt + '\nReturn JSON only.',
            )
            return schema_model.model_validate_json(resp.output_text)
        except Exception:
            return fallback
