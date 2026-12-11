"""Offline regression for the Python 3.9 evidence writer; never uses network."""
import json
import importlib.util
import os
import tempfile
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("claude_api_review_runner_v2", HERE / "claude_api_review_runner_v2.py")
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class FakeResponse:
    status = 200
    headers = {"request-id": "synthetic-request-id"}

    def __init__(self, raw):
        self.raw = raw

    def __enter__(self):
        return self

    def __exit__(self, *unused):
        return False

    def read(self):
        return self.raw


def main():
    review = (
        "VERDICT: PASS\n"
        "SCOPE_COMPLETE: yes\n"
        "BLOCKING_COUNT: 0\n"
        "\nEvidence\nUTF-8 中文证据。\n"
    )
    response = {
        "model": runner.v1.MODEL,
        "stop_reason": "end_turn",
        "usage": {"input_tokens": 11, "output_tokens": 7},
        "content": [{"type": "text", "text": review}],
    }
    raw = runner.v1.canonical_bytes(response)
    with tempfile.TemporaryDirectory(prefix="claude-writer-v2-") as tmp:
        record = Path(tmp)
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "synthetic-not-a-secret"}, clear=False), \
             patch.object(runner.urllib.request, "urlopen", return_value=FakeResponse(raw)):
            code = runner.call_once({"model": runner.v1.MODEL}, record)
        assert code == 0
        assert (record / "REVIEW_RESPONSE.md").read_bytes() == review.encode("utf-8")
        assert (record / "API_RESPONSE_RAW.json").read_bytes() == raw
        meta = json.loads((record / "CALL_META.json").read_bytes())
        assert meta["request_id"] == "synthetic-request-id"
        assert meta["review_positive"] is True
        assert meta["response_text_sha256"] == runner.v1.sha256_bytes(review.encode("utf-8"))
    print("PASS: Python 3.9-safe exact UTF-8 response evidence write")


if __name__ == "__main__":
    main()
