"""Verify the saved read-only receipt and extract exact process bindings from both payloads."""
import base64
import hashlib
import json
import re
from pathlib import Path

from compare_start_sources import STARTS, ROOT

HERE = Path(__file__).resolve().parent
LOG = ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241"
AUDIT = re.compile(r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(item, observed, expected):
    print(json.dumps({"item": item, "observed": observed, "expected": expected, "match": observed == expected},
                     sort_keys=True))
    if observed != expected:
        raise ValueError(item)


def record(folder):
    return [json.loads(line) for line in (folder / "stdout.txt").read_text(encoding="utf-8").splitlines()
            if line.startswith("{")]


def env_paths(value, path="payload"):
    if isinstance(value, dict):
        if "PYTHONPATH" in value:
            yield path, {k: value.get(k) for k in ("PYTHONPATH", "PYTHONHASHSEED", "CUDA_VISIBLE_DEVICES")}
        for key, child in value.items():
            yield from env_paths(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from env_paths(child, f"{path}[{index}]")


def bindings():
    for label, (path, expected) in STARTS.items():
        start = (ROOT / path).read_bytes()
        check(label + " source SHA", sha(start), expected)
        match = re.search(rb"(?ms)job/job_payload\.json\" <<'B64_EOF'\r?\n(.*?)^B64_EOF", start)
        content = base64.b64decode(b"".join(match[1].split()), validate=True)
        pin = re.search(rb"(?m)^([a-f0-9]{64})  job/job_payload.json\r?$", start)[1].decode()
        check(label + " payload SHA", sha(content), pin)
        payload = json.loads(content)
        print(json.dumps({"item": label + " program env bindings", "locations": list(env_paths(payload))}))
        yield payload["common"]["approved_environment_exceptions"], list(env_paths(payload))


def main():
    meta = json.loads((LOG / "meta.json").read_bytes())
    text = (LOG / "request.txt").read_text(encoding="utf-8")
    raw = (LOG / "stdout.txt").read_bytes()
    errors = (LOG / "stderr.txt").read_bytes()
    check("SSH host and remote rc", [meta["host"], meta["rc"]], ["10.4.42.241", 0])
    check("SSH frozen request", sha((HERE / "read_v2_provenance_241.sh").read_bytes()), meta["request_sha256"])
    check("SSH recorded request", sha(text.encode()), meta["request_sha256"])
    check("SSH stdout", sha(raw), meta["stdout_sha256"])
    check("SSH stderr", sha(errors), meta["stderr_sha256"])
    observed = record(LOG)
    runtime = next(row for row in observed if row["item"] == "historical_import_record")
    config = next(row for row in observed if row["item"] == "historical_config")["values"]
    check("historical runtime bound", runtime["state"], "bound")
    check("v2 config vs launcher PYTHONPATH", runtime["launch"]["required_process_env"]["PYTHONPATH"]["value"],
          config["required_process_env"]["PYTHONPATH"])
    check("v2 config vs actual entry PYTHONPATH", runtime["startup"]["env"]["PYTHONPATH"]["value"],
          config["required_process_env"]["PYTHONPATH"])
    check("v2 deployed source/payload/config exact file count",
          sum(x["byte_match"] for x in observed if x["item"] == "historical_deployed_file"), 6)
    for current in (row for row in observed if row["item"] == "current_package_init"):
        historical = runtime["modules"][current["module"]]
        check(current["module"] + " v2 and current init path/SHA",
              (current["path"], current["sha256"], current["byte_match"]),
              (historical["file"], historical["sha256"], True))
    (old_exceptions, old_envs), (candidate_exceptions, candidate_envs) = bindings()
    check("v2 vs v3 approved_environment_exceptions", old_exceptions, candidate_exceptions)
    paths = config["required_process_env"]["PYTHONPATH"]
    check("v2 all bound PYTHONPATH values", sorted({env["PYTHONPATH"] for _, env in old_envs}), [paths])
    check("v3 all bound PYTHONPATH values", sorted({env["PYTHONPATH"] for _, env in candidate_envs}), [paths])
    print(json.dumps({"item": "record scan", "serial": meta["n"], "start": meta["start"], "end": meta["end"],
                      "destructive_pattern_hits": AUDIT.findall(text), "request": len(text.splitlines()),
                      "stdout": len(raw.splitlines()), "stderr": len(errors.splitlines())}))
    print("SCOPE: one frozen SSH request, its exact receipt and two named local start artifacts")
    print("MANUAL: other local actions were named-file reads, sealed comparison, plan and report writes")
    print("GAPS: scan does not cover other sessions, external processes, or historical finder source mappings")


if __name__ == "__main__":
    main()
