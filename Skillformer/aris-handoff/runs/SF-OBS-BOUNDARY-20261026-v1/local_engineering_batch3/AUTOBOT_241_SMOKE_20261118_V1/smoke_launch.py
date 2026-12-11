"""One policy-gated Windows OpenSSH invocation; validate bounded AutoBot smoke evidence."""
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
POLICY = ROOT / "config/execution_policy.json"
MINI = HERE.with_name("PUBLIC_BACKBONE_ACTIONS_20261118_V1") / "MINI_ATTEMPT1/summary.json"
AUTHORIZATION = "public_backbone_autobot_gpu_smoke_20261118"
SSH = Path("C:/Windows/System32/OpenSSH/ssh.exe")
OUTPUT = HERE / "ATTEMPT1"
ENDPOINT = "thsxw@10.4.42.241"
MAX_LOG = 65536


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verified(path, expected):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, f"SHA-256 mismatch: {path.name}")
    return data


def current_authorization(action_sha):
    p = json.loads(POLICY.read_bytes())
    entry = p.get(AUTHORIZATION, {})
    live_rule = p["lab_resources"]["startup_idle_gate"]
    require(live_rule["gpu_start_rule"] == "shared_capacity_v1" and live_rule["gpu_free_margin_mib"] == 2048
            and p["public_backbone_mini_alignment_20261118"]["authorized"] is False,
            "shared GPU rule or mini prerequisite disagrees with the reviewed plan")
    require(entry.get("request_sha256") == action_sha and all(entry.get(flag) is True for flag in (
        "authorized", "server_connection_authorized", "gpu_status_read_authorized", "gpu_execution_authorized",
        "in_memory_code_stream_authorized", "shared_gpu_coexistence_approved", "server_write_authorized",
        "temporary_cleanup_authorized",
    )), "exact GPU action requires approval in live policy")
    require(entry.get("temporary_write_scope") == "/dev/shm/sf_autobot_241_20261118_*"
            and entry.get("real_data_read_authorized") is False
            and isinstance(entry.get("coexistence_attestation"), str) and entry["coexistence_attestation"].strip(),
            "missing coexistence attestation or incorrect action permissions")
    expiry = datetime.fromisoformat(entry.get("expires_at", ""))
    require(expiry.tzinfo is not None and (expiry - datetime.now(timezone.utc)).total_seconds() >= 620,
            "GPU action does not have 620 seconds of authorization remaining")


def source_payload(action, sha):
    names = action["bundle_order"]
    hashes = action["bundle_sha256"]
    require(len(names) == len(set(names)) and set(names) == set(hashes), "source bundle is ambiguous")
    sources = []
    for name in names:
        path = (ROOT / action["bundle_paths"][name]).resolve()
        require(path.is_relative_to(ROOT) and path.name == name + ".py", "source binding path differs")
        sources.append((name, verified(path, hashes[name]).decode("utf-8")))
    remote = verified(HERE / "smoke_remote.py", action["file_sha256"]["smoke_remote.py"])
    return remote + f"\nrun_remote({action!r}, {sha!r}, {sources!r})\n".encode("utf-8")


def validate_success(raw, action, sha):
    lines = [json.loads(line) for line in raw.splitlines()]
    require(all(isinstance(row, dict) and row.get("action_sha256") == sha for row in lines),
            "probe events have an invalid action identity")
    cfg = action["config"]
    cells = [[q, head] for q in cfg["observations"] for head in cfg["heads"]]
    require(len(lines) == 4 + len(cells) * 2, "wrong event count")
    cap = cfg["allocator_cap_mib"]
    for row, phase in zip(lines[:2], ("startup", "post_load")):
        require(row["event"] == "admission" and row["phase"] == phase
                and row["observation"]["gpu_uuid"] == cfg["gpu_uuid"]
                and row["observation"]["available_mib"] >= cap + cfg["startup_margin_mib"], "bad admission receipt")
    runtime = lines[2]
    require(runtime == {"event": "runtime", "action_sha256": sha, "device": "cuda:0", "torch": cfg["torch_version"],
                        "cuda": "12.8", "capability": [12, 0], "allocator": "native", "tf32": False,
                        "allocator_cap_mib": cap}, "unexpected GPU runtime")
    for index, cell in enumerate(cells):
        start, done = lines[3 + 2 * index:5 + 2 * index]
        require(start["event"] == "cell_start" and done["event"] == "cell_pass"
                and start["cell"] == done["cell"] == cell, "missing or out-of-order cell")
        m = done["measurement"]
        require([m["q"], m["head"]] == cell and m["scope"] == "SYNTHETIC_ENGINEERING_ONLY"
                and m["device"] == "cuda:0" and m["dtype"] == "torch.float32"
                and m["seed"] == cfg["seed"] and m["batch_size"] == cfg["batch_size"]
                and m["warmup_updates"] == cfg["warmup_updates"] and m["timed_updates"] == cfg["timed_updates"]
                and m["nonfinite_count"] == 0 and m["fixture_codec_frozen"] is (cell[1] != "raw_waypoint"),
                "measurement config or numeric result differs")
        for key in ("elapsed_seconds", "seconds_p50", "seconds_p90", "records_per_second"):
            require(type(m[key]) in (int, float) and math.isfinite(m[key]) and m[key] > 0, "invalid throughput")
        require(m["seconds_p50"] <= m["seconds_p90"] <= m["elapsed_seconds"]
                and math.isclose(m["records_per_second"],
                                 m["batch_size"] * m["timed_updates"] / m["elapsed_seconds"], rel_tol=1e-8),
                "inconsistent timing")
        require(type(m["peak_allocated_bytes"]) is type(m["peak_reserved_bytes"]) is int
                and 0 < m["peak_allocated_bytes"] <= m["peak_reserved_bytes"] <= cap * 1024 ** 2
                and done["observation"]["gpu_uuid"] == cfg["gpu_uuid"], "invalid GPU memory receipt")
    terminal = lines[-1]
    require(terminal == {"event": "complete", "action_sha256": sha, "cells": len(cells),
                         "updates": len(cells) * (cfg["warmup_updates"] + cfg["timed_updates"])},
            "terminal success receipt differs")
    return terminal


def main():
    require(sys.platform == "win32" and len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{64}", sys.argv[1]),
            "run on Windows with the approved action SHA-256")
    sha = sys.argv[1]
    current_authorization(sha)
    action = json.loads(verified(HERE / "SMOKE_ACTION.json", sha))
    require(action["endpoint"] == ENDPOINT and action["authorization_key"] == AUTHORIZATION
            and action["schema"] == "skillformer_public_backbone_autobot_241_smoke_v1", "wrong action schema")
    verified(Path(__file__).resolve(), action["file_sha256"]["smoke_launch.py"])
    verified(HERE / "241_known_hosts", action["file_sha256"]["241_known_hosts"])
    remote_command = verified(HERE / "smoke_shell.sh", action["file_sha256"]["smoke_shell.sh"]).decode("utf-8")
    require(remote_command == action["remote_command"], "SSH shell differs from the reviewed action")
    mini = json.loads(verified(MINI, action["mini_alignment_summary_sha256"]))
    require(mini["status"] == "PASS" and mini["future_xy_reads"] == 90 and len(mini["records"]) == 3,
            "mini alignment prerequisite not met")
    payload = source_payload(action, sha)
    require(len(payload) < 131072, "stdin code bundle is unexpectedly large")
    argv = [
        str(SSH), "-F", "NUL", "-T", "-p", "22", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes",
        "-o", "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no",
        "-o", f"UserKnownHostsFile={(HERE / '241_known_hosts').as_posix()}", "-o", "GlobalKnownHostsFile=NUL",
        "-o", "ConnectTimeout=4", "-o", "ConnectionAttempts=1", "-o", "ForwardAgent=no",
        "-o", "ClearAllForwardings=yes", ENDPOINT, remote_command,
    ]
    OUTPUT.mkdir()
    receipt = {"action_sha256": sha, "scope": "SYNTHETIC_ENGINEERING_ONLY", "outcome": "FAILED",
               "ssh_exit": None, "transmitted_payload_sha256": hashlib.sha256(payload).hexdigest()}
    try:
        current_authorization(sha)
        result = subprocess.run(argv, input=payload, capture_output=True, timeout=620, check=False)
        receipt["ssh_exit"] = result.returncode
        (OUTPUT / "stdout.jsonl").write_bytes(result.stdout[:MAX_LOG])
        (OUTPUT / "stderr.txt").write_bytes(result.stderr[:MAX_LOG])
        require(len(result.stdout) <= MAX_LOG and len(result.stderr) <= MAX_LOG, "SSH output exceeded log limit")
        require(result.returncode == 0, "SSH or remote smoke exited nonzero")
        success = validate_success(result.stdout, action, sha)
        receipt.update(outcome="PASS", cells=success["cells"], updates=success["updates"])
    except subprocess.TimeoutExpired as exc:
        (OUTPUT / "stdout.jsonl").write_bytes((exc.stdout or b"")[:MAX_LOG])
        (OUTPUT / "stderr.txt").write_bytes((exc.stderr or b"")[:MAX_LOG])
        receipt["error"] = "local 620-second SSH limit"
        raise
    except Exception as exc:
        receipt["error"] = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        partial = OUTPUT / "summary.json.partial"
        partial.write_text(json.dumps(receipt, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
        partial.rename(OUTPUT / "summary.json")


if __name__ == "__main__":
    main()
