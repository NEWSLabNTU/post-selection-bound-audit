"""Derive an unsigned GPU review input from one verified R6 readback receipt."""
import argparse
import datetime as dt
import json

from build_shadow_ordinal_r5 import BUS, GPU, HERE, PREFIX, encode, require, sha
from build_shadow_observation_r6 import LIVE, MANIFEST, READ_WIRE
from build_handoff_tools_r6 import TEMPLATE, RENDERER


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log_number", type=int)
    args = parser.parse_args()
    path = HERE.parents[3] / f"cl131_post_seed2_tools/phase_b/ssh_log/{args.log_number:04d}_10.4.42.241"
    manifest = json.loads((HERE / MANIFEST).read_bytes())
    variant = manifest["variants"]["live"]
    meta_raw, out = (path / "meta.json").read_bytes(), (path / "stdout.txt").read_bytes()
    meta = json.loads(meta_raw)
    require(meta["host"] == "10.4.42.241" and meta["n"] == args.log_number and meta["rc"] == 0
            and meta["request_sha256"] == variant["requests"][READ_WIRE]["sha256"]
            and meta["stdout_sha256"] == sha(out), "R6 exact readback did not succeed")
    lines = out.decode().splitlines()
    require(lines[0] == f"1, {BUS}, {GPU}", "original host GPU identity differs")
    records = {row["event"]: row["value"] for row in map(json.loads, lines[1:])}
    private = records["PRIVATE_SCOPE_CHECK_RAW"]
    require(private["rc"] == 0 and not private["stderr"], "nested exact CPU proof did not succeed")
    inside = json.loads(private["stdout"])
    info = records["LIVE_SITE_READY_FOR_GPU_SIGNOFF"]
    ready, lock = info["ready"], info["candidate_site_lock"]
    raw_ready, raw_lock = encode(ready), encode(lock)
    require(sha(raw_ready) == info["ready_sha256"] and sha(raw_lock) == info["candidate_site_lock_sha256"],
            "canonical receipt serialization differs")
    site = lock["site"]
    require((site["gpu_index"], site["shadow_gpu_ordinal"], site["gpu_bdf"], site["gpu_uuid"]) == (1, 0, BUS, GPU),
            "wrong device mapping")
    require(set(site["observation_mount_namespaces"]) == {"host", "projected"}
            and len(set(site["observation_mount_namespaces"].values())) == 2,
            "unbound observation mount namespaces")
    require(lock["attempt_id"] == ready["attempt_id"] == LIVE
            and lock["canonical_shadow_root"] == variant["root"] == PREFIX + LIVE
            and lock["preparation_sha256"] == variant["prepare_scope_sha256"]
            and lock["bundle_file_sha256"]["control/deploy_inputs.json"] == info["deploy_inputs_sha256"]
            and inside["pid1_cgroup"] == ready["cgroup_record"] == info["private_pid1"]["cgroup"]
            and inside["boot_id"] == ready["boot_id"] == info["private_pid1"]["boot"]
            and "PENDING" in info["authorization"], "inconsistent R6 identity or evidence")
    remain = info["remaining_seconds"]
    require(0 < remain <= 810, "R6 preparation window no longer admitted")
    deadline = dt.datetime.fromisoformat(meta["end"]) + dt.timedelta(seconds=remain)
    evidence = {
        "state": "PENDING_SEPARATE_GPU_SIGNOFF", "attempt_id": LIVE,
        "root": variant["root"], "site_lock_sha256": sha(raw_lock), "candidate_site_lock_hex": raw_lock.hex(),
        "ready_sha256": sha(raw_ready), "deploy_sha256": info["deploy_inputs_sha256"],
        "predecessor_sha256": info["predecessor_exit_sha256"], "prepare_sha256": lock["preparation_sha256"],
        "remaining_seconds_at_readback": remain, "prepare_deadline_monotonic_ns": lock["binding_deadline_monotonic_ns"],
        "approximate_deadline_taipei": deadline.isoformat(timespec="seconds"),
        "consumer_template_sha256": sha((HERE / TEMPLATE).read_bytes()),
        "freezer_sha256": sha((HERE / RENDERER).read_bytes()),
        "readback_log": args.log_number, "raw_stdout_sha256": sha(out), "raw_meta_sha256": sha(meta_raw),
        "observation_mount_namespaces": site["observation_mount_namespaces"],
        "pid1_cgroup": inside["pid1_cgroup"], "observer_cgroup": inside["observer_cgroup"],
        "missing_for_gpu_authority": ["one-attempt approval", "later digest-bound PASS authority"],
    }
    for label, content in (("R6_CONTROLLER_READY_SEEN.json", raw_ready),
                           ("R6_SITE_LOCK_CANDIDATE.json", raw_lock),
                           ("R6_HANDOFF_PENDING_SIGNOFF.json", encode(evidence))):
        with (HERE / label).open("xb") as stream:
            stream.write(content)
        print(label, sha(content))
    print(json.dumps({k: v for k, v in evidence.items() if k != "candidate_site_lock_hex"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
