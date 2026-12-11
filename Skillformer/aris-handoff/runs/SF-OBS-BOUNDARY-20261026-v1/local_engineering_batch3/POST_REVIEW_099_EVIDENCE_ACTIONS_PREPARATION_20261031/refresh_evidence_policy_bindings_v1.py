"""Refresh only reviewed-file bindings in the new, still-locked policy entry."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


TARGET = "post_review_099_scaleout_evidence_actions_20261031"
EXPECTED_BEFORE = "acb5c8b384ba0d08effece9e2c6849bab20a270cb1b4b390bd131aca18c85853"
NEW_GATE = "a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015"
NEW_DOCS = {
    "stat-report-upload": "53a0ee0daf771a4baa1a90ae88a95abd01b6454654232d7ee7285b155857fb16",
    "map-recheck": "916dd2f0fc2ae71211c2969c5906ceacd9127d2dea91744890063edc1c0bd09d",
    "map-reports-readback": "2284001a3fabb7fb000a97d32a82d8183d08a7351d3d5e984cea74a7a74ea358",
}


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def find_span(text):
    decoder, pos, found = json.JSONDecoder(), 0, None
    while text[pos].isspace():
        pos += 1
    require(text[pos] == "{", "policy root differs")
    pos += 1
    while True:
        while text[pos].isspace() or text[pos] == ",":
            pos += 1
        if text[pos] == "}":
            break
        key, end_key = decoder.raw_decode(text, pos)
        pos = end_key
        while text[pos].isspace():
            pos += 1
        require(text[pos] == ":", "policy key colon differs")
        pos += 1
        while text[pos].isspace():
            pos += 1
        start = pos
        _, end = decoder.raw_decode(text, start)
        if key == TARGET:
            found = (start, end)
        pos = end
    require(found is not None, "target absent")
    return found


def run(policy, audit):
    require(policy.is_file() and not policy.is_symlink(), "policy is not a plain file")
    require(not audit.exists() and not audit.is_symlink(), "audit already exists")
    raw = policy.read_bytes()
    require(digest(raw) == EXPECTED_BEFORE, "policy before SHA differs")
    text = raw.decode("utf-8")
    before = json.loads(text)
    require(len(before) == 47 and isinstance(before.get(TARGET), dict), "policy shape differs")
    target = json.loads(json.dumps(before[TARGET]))
    require(target.get("approved_gate_sha256") ==
            "1bb3cb6ac9becabbc8a4ccf4b70a6d511fdb713c9deaee7ec4ac53301710bb35",
            "old gate binding differs")
    target["approved_gate_sha256"] = NEW_GATE
    for action, expected in NEW_DOCS.items():
        target["actions"][action]["request_document_sha256"] = expected
    require(target.get("execution_forbidden") is True
            and not any(value for key, value in target.items() if key.endswith("_authorized")),
            "target is not fully locked")
    start, end = find_span(text)
    newline = "\r\n" if "\r\n" in text else "\n"
    replacement = json.dumps(target, ensure_ascii=False, indent=2).replace("\n", newline + "  ")
    after_text = text[:start] + replacement + text[end:]
    after_raw = after_text.encode("utf-8")
    after = json.loads(after_text)
    require(list(before) == list(after), "top-level order changed")
    other = [key for key in before if key != TARGET]
    require(len(other) == 46 and all(before[key] == after[key] for key in other),
            "non-target entry changed")
    prefix, suffix = text[:start].encode(), text[end:].encode()
    require(after_raw[:len(prefix)] == prefix
            and after_raw[len(prefix) + len(replacement.encode()):] == suffix,
            "target-external raw bytes changed")
    pending = policy.with_name(policy.name + ".binding-refresh.pending")
    require(not pending.exists(), "pending path exists")
    pending.write_bytes(after_raw)
    os.replace(str(pending), str(policy))
    result = {
        "schema": "skillformer_policy_binding_refresh_audit_v1",
        "target_entry": TARGET, "updater_sha256": digest(Path(__file__).read_bytes()),
        "policy_sha256_before": EXPECTED_BEFORE,
        "policy_sha256_after": digest(policy.read_bytes()),
        "changed_target_paths": ["approved_gate_sha256"] + [
            "actions.%s.request_document_sha256" % action for action in NEW_DOCS],
        "other_46_entries_equal": True, "raw_bytes_outside_target_unchanged": True,
        "true_authorization_switches_after": [], "execution_forbidden_after": True,
        "server_connection_performed": False, "process_started": False,
    }
    with open(audit, "xb") as handle:
        handle.write((json.dumps(result, sort_keys=True, indent=2) + "\n").encode())
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        print(json.dumps(run(args.policy, args.audit), sort_keys=True))
        return 0
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
