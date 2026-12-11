"""Archive one completed Anthropic API review into the ARIS trace schema."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def canonical(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=False)
            + "\n").encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("record_dir")
    parser.add_argument("trace_dir")
    parser.add_argument("call_number", type=int)
    parser.add_argument("purpose")
    args = parser.parse_args()

    record = Path(args.record_dir).resolve()
    trace = Path(args.trace_dir).resolve()
    meta = json.loads((record / "CALL_META.json").read_bytes())
    request_raw = (record / "API_REQUEST_NO_SECRET.json").read_bytes()
    response_raw = (record / "REVIEW_RESPONSE.md").read_bytes()
    inputs = json.loads((record / "INPUT_MANIFEST.json").read_bytes())
    prefix = "%03d-%s" % (args.call_number, args.purpose)
    request_path = trace / (prefix + ".request.json")
    response_path = trace / (prefix + ".response.md")
    meta_path = trace / (prefix + ".meta.json")
    for target in (request_path, response_path, meta_path):
        if target.exists():
            raise RuntimeError("trace target already exists: %s" % target)

    request = {
        "call_number": args.call_number,
        "purpose": args.purpose,
        "timestamp": meta["started_at"],
        "tool": meta["tool"],
        "backend": meta["backend"],
        "model": meta["requested_reviewer_model"],
        "effort": "max_tokens_16000",
        "status": "completed",
        "reviewer_model": meta["reported_reviewer_model"],
        "review_independence": meta["review_independence"],
        "acceptance_status": meta["acceptance_status"],
        "review_completed": meta["review_completed"],
        "review_scope_complete": meta["review_scope_complete"],
        "review_positive": meta["review_positive"],
        "verdict": meta["verdict"],
        "executor": "codex",
        "executor_model": "gpt-5",
        "executor_model_source": "caller-declared",
        "executor_family": "openai",
        "reviewer_model_source": meta["reviewer_model_source"],
        "reviewer_family": "anthropic",
        "requested_reviewer_model": meta["requested_reviewer_model"],
        "reported_reviewer_model": meta["reported_reviewer_model"],
        "thread_id": meta["request_id"],
        "files_referenced": [item["path"] for item in inputs["files"]],
        "prompt": request_raw.decode("utf-8"),
    }
    call_meta = {
        "call_number": args.call_number,
        "purpose": args.purpose,
        "timestamp": meta["finished_at"],
        "thread_id": meta["request_id"],
        "model": meta["reported_reviewer_model"],
        "model_family": "anthropic",
        "effort": "max_tokens_16000",
        "status": "completed",
        "reviewer_model": meta["reported_reviewer_model"],
        "review_independence": meta["review_independence"],
        "acceptance_status": meta["acceptance_status"],
        "review_completed": meta["review_completed"],
        "review_scope_complete": meta["review_scope_complete"],
        "review_positive": meta["review_positive"],
        "verdict": meta["verdict"],
        "executor": "codex",
        "executor_model": "gpt-5",
        "executor_model_source": "caller-declared",
        "executor_family": "openai",
        "reviewer_model_source": meta["reviewer_model_source"],
        "requested_reviewer_model": meta["requested_reviewer_model"],
        "reported_reviewer_model": meta["reported_reviewer_model"],
        "duration_ms": meta["duration_ms"],
        "usage": meta["usage"],
    }
    trace.mkdir(parents=True, exist_ok=True)
    request_path.write_bytes(canonical(request))
    response_path.write_bytes(response_raw)
    meta_path.write_bytes(canonical(call_meta))
    print(json.dumps({
        "status": "PASS",
        "request_sha256": hashlib.sha256(request_path.read_bytes()).hexdigest(),
        "response_sha256": hashlib.sha256(response_path.read_bytes()).hexdigest(),
        "meta_sha256": hashlib.sha256(meta_path.read_bytes()).hexdigest(),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
