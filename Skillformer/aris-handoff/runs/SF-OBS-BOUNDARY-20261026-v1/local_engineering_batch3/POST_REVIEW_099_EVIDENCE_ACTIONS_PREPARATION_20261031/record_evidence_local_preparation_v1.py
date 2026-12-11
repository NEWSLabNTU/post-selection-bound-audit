"""Record completed local preparation while leaving every action locked."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


TARGET = "post_review_099_scaleout_evidence_actions_20261031"
EXPECTED_BEFORE = "a22c60666dd1ba246df52eb79376216f4e67d457b0afb853f68fdc91056c0bc9"


class Refused(Exception):
    pass


def require(value, message):
    if not value:
        raise Refused(message)


def digest(value):
    return hashlib.sha256(value).hexdigest()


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
        key, key_end = decoder.raw_decode(text, pos)
        pos = key_end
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
    require(found is not None, "target is absent")
    return found


def run(policy, audit):
    require(policy.is_file() and not policy.is_symlink(), "policy is not a plain file")
    require(not audit.exists() and not audit.is_symlink(), "audit already exists")
    raw = policy.read_bytes()
    require(digest(raw) == EXPECTED_BEFORE, "policy before SHA differs")
    text = raw.decode("utf-8")
    before = json.loads(text)
    require(len(before) == 47 and isinstance(before.get(TARGET), dict), "policy shape differs")
    entry = json.loads(json.dumps(before[TARGET]))
    require(entry.get("execution_forbidden") is True
            and not any(value for key, value in entry.items() if key.endswith("_authorized")),
            "target is not fully locked")
    prep = Path(__file__).resolve().parent
    summary = prep / "LOCAL_SYNTHETIC_TEST_SUMMARY_V1.json"
    require(digest(summary.read_bytes()) ==
            "a6eabf904da5fa02396c3ee824788f53348a52d04d7cbd476ba31c6096a75bf5",
            "test summary SHA differs")
    entry["status"] = (
        "LOCAL_PREPARATION_COMPLETE_ALL_OPERATIONAL_SWITCHES_LOCKED_"
        "PENDING_CROSS_FAMILY_REVIEW")
    entry["local_preparation"] = {
        "accepted_test_attempt": 3,
        "test_summary_path": str(summary),
        "test_summary_sha256": digest(summary.read_bytes()),
        "gate_tests": "9_OF_9_PASS",
        "runner_rejection_tests": "5_OF_5_PASS",
        "python_ast_files": 6,
        "bash_n_scripts": 5,
        "attempt1_status": "FAILED_PRESERVED",
        "attempt2_status": "INVALID_ORCHESTRATION_PRESERVED",
        "server_connection_performed": False,
        "self_review_performed": False,
    }
    entry["prepared_artifact_sha256"] = {
        "runner_v1": "298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0",
        "gate_v4": "a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015",
        "stat_prepare": "27e87b4e3c8a44b48f7bf3c4b8e4cb722857baaedc97c4e081f1f0b4ef1490fd",
        "stat_finalize": "3bfc13699b43c90447e932d1690e0542caa38acf0dc960b973817af5a169b777",
        "map_prepare": "ddc667b4d0df8ea17fd5e4c6dda9801d576dbcf4839fd4cf1e887ec0d8f9937b",
        "map_execute": "c5306e7b784751754ca434151143129f2304fd005e589bfb9655b52df427ca95",
        "map_readback": "95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c",
        "gate_v3_to_v4_full_diff": "4e560e676535a451846d53d6eb7e45bc5ae1417b1fb08f373b4a76c0bf7454e3",
        "server_runner_v2_to_evidence_runner_v1_full_diff":
            "9020e15b64d51e5dfb83cd1b310217b4cc5717161ac746156c823b1a6f751e7e",
    }

    start, end = find_span(text)
    newline = "\r\n" if "\r\n" in text else "\n"
    replacement = json.dumps(entry, ensure_ascii=False, indent=2).replace("\n", newline + "  ")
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
            "raw bytes outside target changed")
    pending = policy.with_name(policy.name + ".local-preparation.pending")
    require(not pending.exists(), "pending path exists")
    pending.write_bytes(after_raw)
    os.replace(str(pending), str(policy))
    result = {
        "schema": "skillformer_local_preparation_policy_audit_v1",
        "target_entry": TARGET, "updater_sha256": digest(Path(__file__).read_bytes()),
        "policy_sha256_before": EXPECTED_BEFORE,
        "policy_sha256_after": digest(policy.read_bytes()),
        "changed_target_keys": ["status", "local_preparation", "prepared_artifact_sha256"],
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
