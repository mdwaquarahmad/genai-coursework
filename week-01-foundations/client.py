from dotenv import load_dotenv
from dataclasses import dataclass
import time
from openai import OpenAI
from anthropic import Anthropic
from typing import Iterator
import os

load_dotenv()   

@dataclass
class ChatResult:
    model: str
    text: str
    prompt_tokens: int
    completion_tokens: int
    latency_s: float
    cost_usd: float

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


# (input_per_1M, output_per_1M) in US dollars. EXAMPLE VALUES - verify current pricing.
PRICES = {
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4o": (2.50, 10.00),
    "claude-3-5-haiku-latest": (0.80, 4.00),
    "claude-3-5-sonnet-latest": (3.00, 15.00),
}

# Two GPT models so you can compare without an Anthropic key.
MODELS = ["gpt-4o-mini", "gpt-4o"]

HAVE_OPENAI = bool(os.getenv("OPENAI_API_KEY"))
HAVE_ANTHROPIC = bool(os.getenv("ANTHROPIC_API_KEY"))


def cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    if model not in PRICES:
        raise ValueError(f"No pricing entry for model: {model!r}. Add it to PRICES.")
    input_price, output_price = PRICES[model]
    return prompt_tokens / 1e6 * input_price + completion_tokens / 1e6 * output_price


_openai_client = OpenAI() if HAVE_OPENAI else None
_anthropic_client = Anthropic() if HAVE_ANTHROPIC else None


def complete(prompt: str, model: str, system: str = "You are a helpful assistant.") -> ChatResult:
    start = time.perf_counter()

    if model.startswith("gpt"):
        if _openai_client is None:
            raise RuntimeError("OPENAI_API_KEY not set — cannot call OpenAI models.")
        resp = _openai_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
        )
        latency_s = time.perf_counter() - start

        text = resp.choices[0].message.content
        prompt_tokens = resp.usage.prompt_tokens
        completion_tokens = resp.usage.completion_tokens

        return ChatResult(
            text=text,
            model=model,
            latency_s=latency_s,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            cost_usd=cost_usd(model, prompt_tokens, completion_tokens),
        )

    elif model.startswith("claude"):
        if _anthropic_client is None:
            raise RuntimeError("ANTHROPIC_API_KEY not set — cannot call Anthropic models.")
        resp = _anthropic_client.messages.create(
            model=model,
            max_tokens=512,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        latency_s = time.perf_counter() - start

        text = resp.content[0].text
        prompt_tokens = resp.usage.input_tokens
        completion_tokens = resp.usage.output_tokens

        return ChatResult(
            text=text,
            model=model,
            latency_s=latency_s,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            cost_usd=cost_usd(model, prompt_tokens, completion_tokens),
        )

    else:
        raise ValueError(f"Unknown model: {model}")


def stream(prompt: str, model: str, system: str = "You are a helpful assistant.") -> Iterator[str]:
    if model.startswith("gpt"):
        if _openai_client is None:
            raise RuntimeError("OPENAI_API_KEY not set — cannot call OpenAI models.")
        response = _openai_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            stream=True,
        )
        for chunk in response:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

    elif model.startswith("claude"):
        if _anthropic_client is None:
            raise RuntimeError("ANTHROPIC_API_KEY not set — cannot call Anthropic models.")
        with _anthropic_client.messages.stream(
            model=model,
            max_tokens=512,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        ) as stream_resp:
            for text in stream_resp.text_stream:
                yield text

    else:
        raise ValueError(f"Unknown model: {model}")


def compare(prompt: str, models: list[str]) -> list[ChatResult]:
    results = []
    for m in models:
        try:
            result = complete(prompt, m)
        except Exception as e:
            print(f"[warning] {m} failed: {e}")
            continue
        results.append(result)
    return results