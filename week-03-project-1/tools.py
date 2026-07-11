"""Tools the assistant can call. Each tool has an implementation and a JSON schema.

The model never runs code. It reads the schemas (names + descriptions), decides which
tool to call and with what arguments, and your code executes the tool and returns the result.
"""
from __future__ import annotations

import ast
import operator


def calculator(expression: str) -> str:
    """Safely evaluate a basic arithmetic expression and return the result as a string."""
    ops = {
        ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
        ast.USub: operator.neg, ast.UAdd: operator.pos,
    }

    def ev(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp):
            return ops[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp):
            return ops[type(node.op)](ev(node.operand))
        raise ValueError("unsupported expression")

    try:
        return str(ev(ast.parse(expression, mode="eval").body))
    except Exception as e:  # noqa: BLE001  (a tool should fail gracefully, not crash the app)
        return f"error: {e}"


def word_count(text: str) -> str:
    """Count the number of words in a piece of text."""
    return str(len(text.split()))


# The schemas the model sees. Clear names and descriptions are how it decides to use a tool.
TOOL_SCHEMAS = [
    {
        "name": "calculator",
        "description": "Evaluate a basic arithmetic expression such as '2 * (3 + 4)'.",
        "parameters": {
            "type": "object",
            "properties": {"expression": {"type": "string", "description": "The arithmetic to evaluate"}},
            "required": ["expression"],
        },
    },
    {
        "name": "word_count",
        "description": "Count the number of words in a piece of text.",
        "parameters": {
            "type": "object",
            "properties": {"text": {"type": "string", "description": "The text to count words in"}},
            "required": ["text"],
        },
    },
]

TOOLS = {"calculator": calculator, "word_count": word_count}
