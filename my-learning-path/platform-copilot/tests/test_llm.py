import json
from types import SimpleNamespace

from platform_copilot.config import Settings
from platform_copilot.llm import LLMClient


class FakeCompletions:
    def __init__(self):
        self.last_kwargs = None

    def create(self, **kwargs):
        self.last_kwargs = kwargs
        return SimpleNamespace(
            model="fake-model",
            usage=SimpleNamespace(prompt_tokens=1000, completion_tokens=500),
            choices=[SimpleNamespace(message=SimpleNamespace(content="hi"), finish_reason="stop")],
        )


def make_client(tmp_path, price_in=1.0, price_out=2.0):
    settings = Settings(
        base_url="http://fake/v1",
        api_key="x",
        model="fake-model",
        price_in_per_mtok=price_in,
        price_out_per_mtok=price_out,
        log_path=str(tmp_path / "calls.jsonl"),
    )
    completions = FakeCompletions()
    fake = SimpleNamespace(chat=SimpleNamespace(completions=completions))
    return LLMClient(settings, client=fake), completions


def test_chat_returns_tokens_and_cost(tmp_path):
    llm, _ = make_client(tmp_path)
    r = llm.chat([{"role": "user", "content": "hello"}])
    assert r.text == "hi"
    assert (r.input_tokens, r.output_tokens) == (1000, 500)
    # 1000 * $1/M + 500 * $2/M = $0.002
    assert r.cost_usd == 0.002


def test_params_pass_through(tmp_path):
    llm, completions = make_client(tmp_path)
    llm.chat([{"role": "user", "content": "x"}], temperature=0, max_tokens=10)
    assert completions.last_kwargs["temperature"] == 0
    assert completions.last_kwargs["model"] == "fake-model"


def test_call_is_logged(tmp_path):
    llm, _ = make_client(tmp_path, price_in=0, price_out=0)
    llm.chat([{"role": "user", "content": "x"}], temperature=0.5)
    lines = (tmp_path / "calls.jsonl").read_text().splitlines()
    rec = json.loads(lines[0])
    assert rec["cost_usd"] == 0
    assert rec["params"] == {"temperature": 0.5}
    assert rec["base_url"] == "http://fake/v1"
