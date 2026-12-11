"""Update one top-level execution-policy entry while preserving all other bytes."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
POLICY = PROJECT / "aris-handoff" / "config" / "execution_policy.json"
ROOT = (PROJECT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_REVIEW_094_LOCAL_PREPARATION_20261031")
UPDATE = ROOT / "POLICY_TARGET_UPDATE_POST094_V1.json"
AUDIT = ROOT / "POLICY_KEYED_UPDATE_AUDIT_POST094_V1.json"


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_file(path):
    return sha256_bytes(path.read_bytes())


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def aggregate_other_entries(value, target):
    rows = []
    for key, item in value.items():
        if key != target:
            rows.append([key, sha256_bytes(canonical(item))])
    return sha256_bytes(canonical(rows))


def find_top_level_value_span(text, wanted):
    decoder = json.JSONDecoder()
    position = 0
    while position < len(text) and text[position].isspace():
        position += 1
    if position >= len(text) or text[position] != "{":
        raise ValueError("policy root is not an object")
    position += 1
    found = None
    while True:
        while position < len(text) and (text[position].isspace() or text[position] == ","):
            position += 1
        if position < len(text) and text[position] == "}":
            break
        key, key_end = decoder.raw_decode(text, position)
        if not isinstance(key, str):
            raise ValueError("top-level policy key is not a string")
        position = key_end
        while position < len(text) and text[position].isspace():
            position += 1
        if position >= len(text) or text[position] != ":":
            raise ValueError("top-level policy key lacks colon")
        position += 1
        while position < len(text) and text[position].isspace():
            position += 1
        value_start = position
        _, value_end = decoder.raw_decode(text, value_start)
        if key == wanted:
            if found is not None:
                raise ValueError("target policy key occurs more than once")
            found = (value_start, value_end)
        position = value_end
    if found is None:
        raise KeyError("target policy key is absent")
    return found


def render_nested_object(value, newline):
    rendered = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2)
    return rendered.replace("\n", newline + "  ")


def main():
    if AUDIT.exists() or AUDIT.is_symlink():
        raise RuntimeError("audit output already exists")
    raw_before = POLICY.read_bytes()
    patch_raw = UPDATE.read_bytes()
    update = json.loads(patch_raw.decode("utf-8"))
    expected_before = update["expected_before_policy_sha256"]
    if sha256_bytes(raw_before) != expected_before:
        raise RuntimeError("policy before SHA-256 differs")
    text_before = raw_before.decode("utf-8")
    before = json.loads(text_before)
    target = update["target_entry"]
    if target not in before or not isinstance(before[target], dict):
        raise RuntimeError("target policy entry is unavailable")
    before_target = before[target]
    after_target = dict(before_target)
    after_target.update(update["updates"])
    for key in update["required_false_switches"]:
        if after_target.get(key) is not False:
            raise RuntimeError("operation switch is not false: " + key)
    if after_target.get("execution_forbidden") is not True:
        raise RuntimeError("execution_forbidden must remain true")

    start, end = find_top_level_value_span(text_before, target)
    newline = "\r\n" if "\r\n" in text_before else "\n"
    replacement = render_nested_object(after_target, newline)
    text_after = text_before[:start] + replacement + text_before[end:]
    raw_after = text_after.encode("utf-8")
    after = json.loads(text_after)

    if list(before) != list(after):
        raise RuntimeError("top-level policy key order changed")
    for key in before:
        if key != target and before[key] != after[key]:
            raise RuntimeError("non-target policy entry changed: " + key)
    before_other = aggregate_other_entries(before, target)
    after_other = aggregate_other_entries(after, target)
    if before_other != after_other:
        raise RuntimeError("non-target canonical aggregate differs")
    prefix_bytes = text_before[:start].encode("utf-8")
    suffix_bytes = text_before[end:].encode("utf-8")
    replacement_bytes = replacement.encode("utf-8")
    if (raw_after[:len(prefix_bytes)] != prefix_bytes
            or raw_after[len(prefix_bytes) + len(replacement_bytes):] != suffix_bytes):
        raise RuntimeError("bytes outside the target value changed")

    pending = POLICY.with_name(POLICY.name + ".post094.pending")
    if pending.exists() or pending.is_symlink():
        raise RuntimeError("policy pending path already exists")
    pending.write_bytes(raw_after)
    os.replace(str(pending), str(POLICY))
    written = POLICY.read_bytes()
    if written != raw_after:
        raise RuntimeError("policy writeback differs from validated candidate")
    reread = json.loads(written.decode("utf-8"))
    for key in before:
        if key != target and before[key] != reread[key]:
            raise RuntimeError("non-target entry differs after writeback: " + key)

    changed_keys = sorted(
        key for key in set(before_target) | set(after_target)
        if before_target.get(key) != after_target.get(key)
    )
    audit = {
        "schema": "skillformer_policy_keyed_update_audit_v1",
        "target_entry": target,
        "update_payload_sha256": sha256_bytes(patch_raw),
        "updater_sha256": sha256_file(Path(__file__)),
        "policy_sha256_before": expected_before,
        "policy_sha256_after": sha256_bytes(written),
        "top_level_key_order_unchanged": True,
        "non_target_entry_count": len(before) - 1,
        "non_target_entries_equal": True,
        "non_target_canonical_aggregate_sha256_before": before_other,
        "non_target_canonical_aggregate_sha256_after": after_other,
        "raw_prefix_before_target_unchanged": True,
        "raw_suffix_after_target_unchanged": True,
        "changed_target_keys": changed_keys,
        "required_switches_false": {key: reread[target][key]
                                    for key in update["required_false_switches"]},
        "execution_forbidden": reread[target]["execution_forbidden"],
        "server_connection_performed": False,
        "self_review_performed": False
    }
    AUDIT.write_bytes((json.dumps(audit, ensure_ascii=False, sort_keys=True,
                                  indent=2, allow_nan=False) + "\n").encode("utf-8"))
    print(json.dumps({"policy_sha256_after": audit["policy_sha256_after"],
                      "non_target_entries_equal": True,
                      "changed_target_keys": changed_keys}, sort_keys=True))


if __name__ == "__main__":
    main()
