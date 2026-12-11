"""Exercise the real consumer with a local synthetic scope and intercepted exec."""
from contextlib import nullcontext
import json
from pathlib import Path
import runpy
from types import SimpleNamespace
import tempfile

HERE = Path(__file__).resolve().parent


class Executed(BaseException):
    pass


def check(case, observed, expected):
    print(json.dumps({"case": case, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(case)


def main():
    code = runpy.run_path(str(HERE / "site_handoff_consumer_r6_template.py"))
    active = code["main"].__globals__
    sha, encode = code["sha"], code["encode"]
    with tempfile.TemporaryDirectory(prefix="cl417-synthetic-authority-") as tmp:
        root = Path(tmp).resolve() / "cl417-ab-rehearsal-fixture"
        for relative in ("control/watcher/release", "records"):
            (root / relative).mkdir(parents=True)
        ready = encode({"attempt_id": root.name, "prepare_deadline_monotonic_ns": 9_000_000_000,
                        "boot_id": "synthetic-boot", "pid1_birth": {"pid": 101, "ticks": 5}})
        ready_sha = sha(ready)
        prepare, deploy = b'{"scope":"synthetic"}\n', b'{"staged":"synthetic"}\n'
        lock = encode({"state": "APPROVED_SHARED_241_LAB_ONLY", "schema": "cl417-lab-site-lock-v1",
                       "attempt_id": root.name, "canonical_shadow_root": str(root),
                       "site": {"gpu_index": 1, "shadow_gpu_ordinal": 0,
                                "gpu_bdf": "00000000:04:00.0", "gpu_uuid": "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581",
                                "observation_mount_namespaces": {"host": "mnt:[80]", "projected": "mnt:[81]"}},
                       "shadow_pid_integration_r3": {"controller_ready_sha256": ready_sha},
                       "bundle_file_sha256": {"control/deploy_inputs.json": sha(deploy)},
                       "binding_deadline_monotonic_ns": 9_000_000_000, "preparation_sha256": sha(prepare)})
        lock_sha = sha(lock)
        approval = encode({"action": "LAB_AB_ONE_ATTEMPT", "attempt_id": root.name, "lock_sha256": lock_sha})
        request = {"authorized_action": "LAB_AB_ONE_ATTEMPT", "authority_dispatch_sha256": "c"*64,
                   "site_lock_sha256": lock_sha, "approval_sha256": sha(approval), "ready_sha256": ready_sha,
                   "prepare_sha256": sha(prepare), "deploy_sha256": sha(deploy),
                   "candidate_site_lock_hex": lock.hex(), "signed_approval_hex": approval.hex()}
        for file, raw in (("records/controller_ready.json", ready), ("control/prepare_scope.json", prepare),
                          ("control/deploy_inputs.json", deploy)):
            (root / file).write_bytes(raw)
        calls = []

        def execv(program, args):
            calls.append((program, args))
            raise Executed

        import os
        owner = root.stat().st_uid
        print(json.dumps({"synthetic_directory_owner_operand": owner, "previous_windows_fixture_uid": 1000090}), flush=True)
        active.update(ROOT=root, UID=owner, os=SimpleNamespace(getuid=lambda: owner, geteuid=lambda: owner,
                      path=os.path, execv=execv, fsync=os.fsync, name=os.name),
                      socket=SimpleNamespace(gethostname=lambda: "newslab-server-241"),
                      time=SimpleNamespace(monotonic_ns=lambda: 100),
                      alive=lambda *args: {"pid": 101},
                      local_bytes=lambda name, *_: (root / name).read_bytes(),
                      module=lambda _: {"gate": lambda _: nullcontext(), "held": lambda _: False})
        if os.name == "nt":
            active["os"].name = "nt"
        for field in ("approval_sha256", "deploy_sha256"):
            broken = dict(request, **{field: "0"*64})
            try:
                code["main"]("handoff", broken)
            except ValueError:
                check("rejected singly changed " + field,
                      (root / "control/site_lock.json").exists(), False)
            else:
                raise ValueError("mismatched approval passed")
        try:
            code["main"]("handoff", request)
        except Executed:
            check("exclusive synthetic lock and approval plus exact scoped handoff",
                  [(root / "control/site_lock.json").read_bytes() == lock,
                   (root / "control/approval.json").read_bytes() == approval,
                   calls[-1][1] == code["handoff_argv"](request, root)], [True, True, True])
        else:
            raise ValueError("handoff did not attempt its reviewed entry")
        try:
            code["main"]("handoff", request)
        except ValueError:
            check("second publication blocked", len(calls), 1)
        else:
            raise ValueError("repeat handoff admitted")
        receipt = {"attempt_id": root.name, "lock_sha256": lock_sha, "approval_sha256": sha(approval),
                   "started_monotonic_ns": 100, "run_limit_seconds": 2580}
        (root / "records/attempt_started.json").write_bytes(encode(receipt))
        active["find_watcher"] = lambda *_: {"state": "WATCHER_WAITING_RELEASE", "fixture": True}
        code["main"]("watcher-identity", dict(request, authorized_action="LAB_AB_READBACK"))
        expected = f"RELEASE mx {root.name} {'d'*64}\n".encode()
        table = {"00000000_04_00.0/" + root.name + "/start_241.sh": "d"*64}
        check("original watcher release syntax", code["release_line"](root.name, table, "d"*64).decode(),
              expected.decode())
        active["verified_watcher"] = lambda *_: expected
        active["release_atomic"] = code["exclusive"]
        release = dict(request, authorized_action="LAB_AB_WATCHER_RELEASE")
        code["main"]("release", release)
        check("only the bound watcher release path is written",
              (root / "control/watcher/release/mx").read_bytes().decode(), expected.decode())
        for mode, relative in (("observe", "records/host_entry.json"),
                                ("independent-readback", "records/exit_births.json")):
            raw = encode({"scope": "synthetic readback", "mode": mode})
            (root / relative).write_bytes(raw)
            (root / "control/host_evidence.py").write_bytes(b"synthetic isolated readback fixture")
            active["KNOWN"] = {**code["KNOWN"], code["OBS"]: sha((root / "control/host_evidence.py").read_bytes())}
            try:
                code["main"](mode, dict(request, authorized_action="LAB_AB_READBACK", receipt_sha256=sha(raw)))
            except Executed:
                argv = calls[-1][1]
                check("bound " + mode + " argv", [argv[5], argv[-3], argv[-1]], [mode, sha(raw), "30"])
            else:
                raise ValueError("independent reader was not selected")
        check("test-only fixture; no actual authority", root.name, "cl417-ab-rehearsal-fixture")


if __name__ == "__main__":
    main()
