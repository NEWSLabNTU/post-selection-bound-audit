"""Export the live readback bytes for separate review; never create approval.json."""
import argparse
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
LOG = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log"
EXPECTED = "be87d12f9e201c1c805acb409b69079bf0cecdac21022e11582dd5ec9814570b"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("number", type=int)
    args = ap.parse_args()
    path = LOG / f"{args.number:04d}_10.4.42.241"
    meta = json.loads((path / "meta.json").read_bytes())
    stdout = (path / "stdout.txt").read_bytes()
    stderr = (path / "stderr.txt").read_bytes()
    assert meta["request_sha256"] == EXPECTED and meta["rc"] == 0 and not stderr
    assert sha(stdout) == meta["stdout_sha256"] and sha(stderr) == meta["stderr_sha256"]
    values = [json.loads(line) for line in stdout.splitlines() if line.startswith(b"{")]
    [site] = [row["value"] for row in values if row["event"] == "LIVE_SITE_READY_FOR_GPU_SIGNOFF"]
    [raw_private] = [row["value"] for row in values if row["event"] == "PRIVATE_SCOPE_CHECK_RAW"]
    assert raw_private["rc"] == 0 and not raw_private["stderr"]
    private = json.loads(raw_private["stdout"])
    lock = encode(site["candidate_site_lock"])
    ready = encode(site["ready"])
    assert sha(lock) == site["candidate_site_lock_sha256"] and sha(ready) == site["ready_sha256"]
    assert site["authorization"] == "PENDING_USER" and site["remaining_seconds"] > 0
    assert private["uid_map"] == ["1000090", "1000090", "1"]
    assert " - proc " in private["active_proc"]["raw"] and private["active_proc"]["mountpoint"] == "/proc"
    assert len(private["protected"]) == 13 and set(private["protected"].values()) == {"ENOENT"}
    assert not private["alternate_proc_mounts"] and private["pid1_host_hidden"]
    assert private["pid1_cgroup"] == site["private_pid1"]["cgroup"] == site["ready"]["cgroup_record"]
    assert private["observer_cgroup"] == private["observer_broker_peer"]["cgroup"]
    lock_doc = site["candidate_site_lock"]
    assert sha(encode(private)) == lock_doc["cpu_live_evidence_sha256"]
    assert lock_doc["bundle_file_sha256"]["control/deploy_inputs.json"] == site["deploy_inputs_sha256"]
    assert lock_doc["shadow_pid_integration_r3"]["predecessor_exit_sha256"] == site["predecessor_exit_sha256"]
    stage = {"state": "PENDING_SEPARATE_GPU_SIGNOFF", "attempt_id": lock_doc["attempt_id"],
             "ready_sha256": site["ready_sha256"], "site_lock_sha256": site["candidate_site_lock_sha256"],
             "prepare_sha256": lock_doc["preparation_sha256"], "deploy_sha256": site["deploy_inputs_sha256"],
             "predecessor_sha256": site["predecessor_exit_sha256"], "candidate_site_lock_hex": lock.hex(),
             "prepare_deadline_monotonic_ns": lock_doc["binding_deadline_monotonic_ns"],
             "remaining_seconds_at_readback": site["remaining_seconds"],
             "approximate_deadline_taipei": (datetime.fromisoformat(meta["end"]) +
                                              timedelta(seconds=site["remaining_seconds"])).isoformat(),
             "consumer_template_sha256": sha((HERE / "site_handoff_consumer_template.py").read_bytes()),
             "missing_for_gpu_authority": ["reviewed binding", "independent LAB_AB_ONE_ATTEMPT approval and PASS"],
             "readback_log": args.number,
             "pid1_cgroup": private["pid1_cgroup"], "observer_cgroup": private["observer_cgroup"]}
    files = {"controller_ready_seen.json": ready, "site_lock_CANDIDATE.json": lock,
             "private_scope_seen.json": encode(private), "HANDOFF_PENDING_SIGNOFF.json": encode(stage)}
    for name, body in files.items():
        with (HERE / name).open("xb") as stream:
            stream.write(body)
    concise = {k: v for k, v in stage.items() if k != "candidate_site_lock_hex"}
    concise["files"] = {name: sha(body) for name, body in files.items()}
    print(json.dumps(concise, sort_keys=True))


if __name__ == "__main__":
    main()
