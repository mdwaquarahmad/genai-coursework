"""The tool-calling loop. TODO: wire it to your provider (OpenAI or Anthropic)."""
from __future__ import annotations

from tools import TOOLS, TOOL_SCHEMAS  # noqa: F401  (TOOL_SCHEMAS used once you implement the loop)

MAX_STEPS = 5  # bound the loop so it cannot run away


def run_agent(user_message: str) -> str:
    """Run the tool-calling loop and return the final answer.

    The loop:
      1. Send the user message and the tool schemas to the model.
      2. If the model asks for a tool, look it up in TOOLS, validate the arguments, execute it,
         and append the result to the conversation.
      3. Repeat until the model returns a final answer or MAX_STEPS is reached.

    OpenAI sketch (function calling):
        from openai import OpenAI
        import json
        client = OpenAI()
        tools = [{"type": "function", "function": s} for s in TOOL_SCHEMAS]
        messages = [{"role": "user", "content": user_message}]
        for _ in range(MAX_STEPS):
            resp = client.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=tools)
            msg = resp.choices[0].message
            if not msg.tool_calls:
                return msg.content
            messages.append(msg)
            for call in msg.tool_calls:
                args = json.loads(call.function.arguments)
                result = TOOLS[call.function.name](**args)
                messages.append({"role": "tool", "tool_call_id": call.id, "content": str(result)})
        return "Stopped after MAX_STEPS without a final answer."
    """
    raise NotImplementedError("Implement the tool-calling loop in run_agent().")
