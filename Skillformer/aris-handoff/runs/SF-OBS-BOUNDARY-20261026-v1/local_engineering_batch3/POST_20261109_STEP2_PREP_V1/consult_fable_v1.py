# -*- coding: utf-8 -*-
"""Send DECISION_CONSULT_V1.md to claude-fable-5-1 as one plain user message (v1).

User, 2026-11-09: "需要决定的事项你调用api去问一下fable-5.1模型，争取拿到它原汁原味的建议（意思是你不要引导他回复和建议）".
So: no system prompt, no prefill, no added instructions; the message is exactly the consultation file's bytes. One
request, no retry, streamed (SSE) through the same transport as send_diag_batch_review_v1 (effort high, max_tokens
128,000, server-side fallback allowed and recorded). Writes a new exclusive CONSULT_FABLE_ATTEMPT<k>/ with
REQUEST_RECORD.json, INPUT.md, RESPONSE_STREAM.txt, RESPONSE_RAW.json, RESPONSE_TEXT.md (verbatim text blocks) and
REVIEWER_IDENTITY.json. The key is read from ANTHROPIC_API_KEY (environment or HKCU registry) and never written.
usage: python -I -B consult_fable_v1.py [--send]
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "POST_20261108_DIAG_BATCH_V1"))
import send_diag_batch_review_v1 as sender  # noqa: E402  (post_stream, key_for, constants)

SOURCE = HERE / "DECISION_CONSULT_V1.md"


def main(argv):
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    record = {"model": sender.CLAUDE_MODEL, "effort": sender.CLAUDE_EFFORT, "max_tokens": sender.CLAUDE_MAX_TOKENS,
              "system_prompt": None, "prefill": None, "message": "DECISION_CONSULT_V1.md verbatim",
              "input_sha256": hashlib.sha256(raw).hexdigest(), "input_characters": len(text),
              "family": "same family as the author (Anthropic); the user asked for this model explicitly",
              "user_instruction_verbatim": "需要决定的事项你调用api去问一下fable-5.1模型，争取拿到它原汁原味的建议（意思是你不要引导他回复和建议）",
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    if argv != ["--send"]:
        print(json.dumps(record, ensure_ascii=False, indent=1))
        return 0
    k = 1
    while (HERE / ("CONSULT_FABLE_ATTEMPT%d" % k)).exists():
        k += 1
    out = HERE / ("CONSULT_FABLE_ATTEMPT%d" % k)
    out.mkdir()
    (out / "REQUEST_RECORD.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "INPUT.md").write_bytes(raw)
    status, value = sender.post_stream(
        sender.CLAUDE_URL, {"model": sender.CLAUDE_MODEL, "max_tokens": sender.CLAUDE_MAX_TOKENS, "stream": True,
                            "output_config": {"effort": sender.CLAUDE_EFFORT}, "fallbacks": "default",
                            "messages": [{"role": "user", "content": text}]},
        {"x-api-key": sender.key_for("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01",
         "anthropic-beta": sender.CLAUDE_BETA, "content-type": "application/json"},
        out / "RESPONSE_STREAM.txt")
    (out / "RESPONSE_RAW.json").write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")
    identity = {"served_model": value.get("model"), "stop_reason": value.get("stop_reason"),
                "stop_details": value.get("stop_details"), "usage": value.get("usage"),
                "fallback_blocks": [b for b in value.get("content", []) if b.get("type") == "fallback"]}
    (out / "REVIEWER_IDENTITY.json").write_text(json.dumps(identity, ensure_ascii=False, indent=1), encoding="utf-8")
    texts = [b["text"] for b in value.get("content", []) if b.get("type") == "text"]
    if texts:
        (out / "RESPONSE_TEXT.md").write_text("\n".join(texts), encoding="utf-8")
    print(json.dumps({"attempt": k, "http_status": status, **identity, "error": value.get("error")},
                     ensure_ascii=False, indent=1))
    return 0 if status == 200 and texts and value.get("stop_reason") not in ("refusal", "max_tokens") else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
