"""One-shot Anthropic reviewer, with Python 3.9-safe evidence writes.

Version 2 intentionally reuses the reviewed v1 whitelist and request builder.
Only the response/evidence writer is reimplemented so REVIEW_RESPONSE.md is
written as exact UTF-8 bytes instead of Path.write_text(..., newline=...),
which is not supported by Python 3.9.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
V1_SPEC = importlib.util.spec_from_file_location(
    "claude_api_review_runner_v1", HERE / "claude_api_review_runner_v1.py")
v1 = importlib.util.module_from_spec(V1_SPEC)
V1_SPEC.loader.exec_module(v1)


def call_once(payload, record_dir):
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        raise v1.Refused("ANTHROPIC_API_KEY is not present in process environment")
    raw_request = v1.canonical_bytes(payload)
    request = urllib.request.Request(
        v1.API_URL,
        data=raw_request,
        method="POST",
        headers={
            "content-type": "application/json",
            "x-api-key": key,
            "anthropic-version": v1.API_VERSION,
        },
    )
    started = time.monotonic()
    started_at = datetime.now(v1.TZ8).isoformat()
    try:
        with urllib.request.urlopen(request, timeout=1800) as response:
            raw_response = response.read()
            request_id = response.headers.get("request-id") or response.headers.get("x-request-id")
            http_status = int(response.status)
    except urllib.error.HTTPError as exc:
        raw_error = exc.read()
        (record_dir / "API_ERROR_RESPONSE.bin").write_bytes(raw_error)
        error_meta = {
            "schema": "skillformer_claude_api_review_error_v1",
            "http_status": int(exc.code),
            "error_body_sha256": v1.sha256_bytes(raw_error),
            "started_at": started_at,
            "finished_at": datetime.now(v1.TZ8).isoformat(),
            "retry_performed": False,
        }
        (record_dir / "ERROR_META.json").write_bytes(v1.canonical_bytes(error_meta))
        return 5
    finally:
        key = ""
    duration_ms = int((time.monotonic() - started) * 1000)
    (record_dir / "API_RESPONSE_RAW.json").write_bytes(raw_response)
    try:
        response_obj = json.loads(raw_response)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return 4
    texts = [block.get("text", "") for block in response_obj.get("content", [])
             if isinstance(block, dict) and block.get("type") == "text"]
    response_text = "\n".join(texts)
    # Python 3.9 Path.write_text has no newline= parameter.  Writing bytes also
    # makes the recorded SHA unambiguous and preserves the API text exactly.
    (record_dir / "REVIEW_RESPONSE.md").write_bytes(response_text.encode("utf-8"))
    verdict_match = re.search(r"(?mi)^VERDICT:\s*(PASS|BLOCK)\s*$", response_text)
    scope_match = re.search(r"(?mi)^SCOPE_COMPLETE:\s*(yes|no)\s*$", response_text)
    count_match = re.search(r"(?mi)^BLOCKING_COUNT:\s*(\d+)\s*$", response_text)
    verdict = verdict_match.group(1).upper() if verdict_match else None
    scope_complete = scope_match.group(1).lower() == "yes" if scope_match else False
    blocking_count = int(count_match.group(1)) if count_match else None
    completed = (
        http_status == 200
        and response_obj.get("model") == v1.MODEL
        and response_obj.get("stop_reason") == "end_turn"
        and bool(response_text.strip())
        and verdict in {"PASS", "BLOCK"}
        and scope_match is not None
        and blocking_count is not None
    )
    positive = completed and scope_complete and verdict == "PASS" and blocking_count == 0
    meta = {
        "schema": "skillformer_claude_api_review_call_meta_v1",
        "backend": "anthropic_messages_api",
        "tool": "POST /v1/messages",
        "fresh": True,
        "requested_reviewer_model": v1.MODEL,
        "reported_reviewer_model": response_obj.get("model"),
        "reviewer_model_source": "api_response_model_field",
        "provider": "Anthropic",
        "model_family": "Claude",
        "review_independence": "cross-family",
        "request_id": request_id,
        "http_status": http_status,
        "started_at": started_at,
        "finished_at": datetime.now(v1.TZ8).isoformat(),
        "duration_ms": duration_ms,
        "stop_reason": response_obj.get("stop_reason"),
        "usage": response_obj.get("usage"),
        "response_raw_sha256": v1.sha256_bytes(raw_response),
        "response_text_sha256": v1.sha256_bytes(response_text.encode("utf-8")),
        "review_completed": completed,
        "review_scope_complete": scope_complete,
        "verdict": verdict,
        "blocking_count": blocking_count,
        "review_positive": positive,
        "acceptance_status": "accepted" if positive else "provisional",
        "retry_performed": False,
    }
    (record_dir / "CALL_META.json").write_bytes(v1.canonical_bytes(meta))
    if not completed or not scope_complete:
        return 4
    if verdict == "BLOCK" or blocking_count != 0:
        return 3
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spec")
    parser.add_argument("record_dir")
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    try:
        spec, payload, manifest = v1.prepare(Path(args.spec), Path(args.record_dir))
        if args.prepare_only:
            print(json.dumps({"status": "PREPARED_NOT_CALLED", **manifest}, sort_keys=True))
            return 0
        code = call_once(payload, Path(args.record_dir))
        print(json.dumps({"status": "CALL_FINISHED", "package_id": spec["package_id"],
                          "exit_code": code}, sort_keys=True))
        return code
    except (v1.Refused, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=os.sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
