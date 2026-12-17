
import os

from typing import Any, Coroutine
from typing_extensions import Protocol

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

DEFAULT_MODEL = "nvidia/nemotron-3.5-lightning:free"


class Summarizer(Protocol):
    def __call__(self, ticket: str) -> Coroutine[Any, Any, str]: ...


async def summarize_ticket(ticket: str) -> str:

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OpenRouter API key is missing")

    client = AsyncOpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1"
    )

    response = await client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
        messages=[
            {
                "role": "user",
                "content": (
                    "Summarize this support ticket in 2 lines:\n\n"
                    f"{ticket}"
                )
            }
        ]
    )

    summary = response.choices[0].message.content

    if not summary:
        raise RuntimeError("Model returned an empty summary")

    return summary
