# Tests for Part 1.
from client import ChatResult, PRICES, cost_usd, MODELS, complete, HAVE_OPENAI


def test_chatresult_total_tokens():
    r = ChatResult(
        model="test-model",
        text="hello",
        prompt_tokens=10,
        completion_tokens=5,
        latency_s=0.1,
        cost_usd=0.0,
    )
    assert r.total_tokens == 15


def test_cost_usd():
    inp, out = PRICES["gpt-4o-mini"]
    assert abs(cost_usd("gpt-4o-mini", 1000, 500) - (1000/1e6*inp + 500/1e6*out)) < 1e-9


def test_cost_usd_again():
    inp, out = PRICES["gpt-4o"]
    assert abs(cost_usd("gpt-4o", 2000, 1000) - (2000/1e6*inp + 1000/1e6*out)) < 1e-9


def test_unknown_model_raises():
    try:
        complete("hi", "not-a-real-model")
        assert False, "should have raised"
    except (ValueError, NotImplementedError):
        pass


def live_smoke():
    if not HAVE_OPENAI:
        print("Set OPENAI_API_KEY to run the live smoke test. Skipping.")
        return
    for m in MODELS:
        r = complete("Say hello in one short sentence.", m)
        assert isinstance(r, ChatResult) and r.text.strip()
        print(f"live smoke OK: {r.model} | {r.text[:60]} | ${r.cost_usd:.6f} | {r.latency_s:.2f}s")


if __name__ == "__main__":
    test_chatresult_total_tokens()
    test_cost_usd()
    test_cost_usd_again()
    test_unknown_model_raises()
    live_smoke()
    print("all tests passed")