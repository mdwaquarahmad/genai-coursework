"""Offline tests for the tools. These must pass in CI. Add tests for the loop as you build it."""
from tools import calculator, word_count


def test_calculator_basic():
    assert calculator("2 * (3 + 4)") == "14"


def test_calculator_division():
    assert calculator("10 / 4") == "2.5"


def test_calculator_handles_bad_input():
    assert calculator("2 +").startswith("error")


def test_word_count():
    assert word_count("hello there world") == "3"
