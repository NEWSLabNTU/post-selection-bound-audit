"""Shadow-only approval, watcher release and independent exit interfaces.
The host transport supplies CMD and REQUEST only after separate signed approval.
"""
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import socket
import stat
import subprocess
import sys
import tempfile
import time

ROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")
PY = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
UID = 1000090
LOCK_PATH = "control/site_lock.json"
APPROVAL_PATH = "control/approval.json"
READY_PATH = "records/controller_ready.json"
HANDOFF_PATH = "records/launch_handoff.json"
ATTEMPT_PATH = "records/attempt_started.json"
SUP = "control/supervise_private_scope.py"
BROKER = "control/identity_broker.py"
OBS = "control/host_evidence.py"
KNOWN = {
    SUP: "34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b",
    BROKER: "a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03",
    OBS: "56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3",
}
HEX = re.compile(r"[0-9a-f]{64}\Z")


def need(flag, reason):
    if not flag:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def local_bytes(relative, limit=1024*1024):
    path = ROOT / relative
    st = path.lstat()
    need(path.resolve(strict=True) == path and stat.S_ISREG(st.st_mode)
         and st.st_uid == UID and st.st_nlink == 1 and st.st_size <= limit,
         "unbound file: " + relative)
    return path.read_bytes()


def module(relative):
    data = local_bytes(relative)
    need(sha(data) == KNOWN[relative], "loaded role changed")
    return runpy.run_path(str(ROOT / relative))


def validate(request, lockraw, readyraw, appraw, now, root):
    required = {"authority_dispatch_sha256", "site_lock_sha256", "approval_sha256",
                "ready_sha256", "prepare_sha256", "deploy_sha256"}
    need(required <= request.keys() and all(HEX.fullmatch(request[key]) for key in required),
         "unbound authorization and site digests")
    need([sha(lockraw), sha(readyraw), sha(appraw)] ==
         [request["site_lock_sha256"], request["ready_sha256"], request["approval_sha256"]],
         "handoff digests do not bind exact bytes")
    lock, ready, app = (json.loads(raw) for raw in (lockraw, readyraw, appraw))
    need(lock["state"] == "APPROVED_SHARED_241_LAB_ONLY" and
         lock["schema"] == "cl417-lab-site-lock-v1" and
         lock["attempt_id"] == ready["attempt_id"] == root.name and lock["canonical_shadow_root"] == str(root),
         "scope identity differs")
    site = lock["site"]
    need((site["gpu_index"], site["shadow_gpu_ordinal"], site["gpu_bdf"], site["gpu_uuid"]) ==
         (1, 0, "00000000:04:00.0", "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"), "bound physical GPU differs")
    mounts = site["observation_mount_namespaces"]
    need(set(mounts) == {"host", "projected"} and len(set(mounts.values())) == 2
         and all(re.fullmatch(r"mnt:\[[0-9]+\]", ns) for ns in mounts.values()),
         "bound observer namespaces differ")
    need(app == {"action": "LAB_AB_ONE_ATTEMPT", "attempt_id": root.name,
                 "lock_sha256": request["site_lock_sha256"]}, "approval does not match the live lock")
    need(lock["preparation_sha256"] == request["prepare_sha256"], "preparation differs")
    need(lock["shadow_pid_integration_r3"]["controller_ready_sha256"] == request["ready_sha256"]
         and lock["bundle_file_sha256"]["control/deploy_inputs.json"] == request["deploy_sha256"]
         and ready["prepare_deadline_monotonic_ns"] == lock["binding_deadline_monotonic_ns"],
         "deployment, ready or clock boundary differs")
    if now is not None:
        need(now + 2_000_000_000 < ready["prepare_deadline_monotonic_ns"], "preparation window expired")
    return lock, ready


def exclusive(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    sync(path.parent)


def sync(directory):
    if os.name == "posix":
        fd = os.open(directory, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def handoff_argv(request, root):
    return [PY, "-I", "-B", "-S", str(root / SUP), "request-launch", str(root),
            "--preparation-sha256", request["prepare_sha256"], "--ready-sha256", request["ready_sha256"],
            "--lock-sha256", request["site_lock_sha256"], "--approval-sha256", request["approval_sha256"]]


def release_line(identity, table, start_sha):
    path = "00000000_04_00.0/" + identity + "/start_241.sh"
    need(table == {path: start_sha} and HEX.fullmatch(start_sha), "release script pin differs")
    return f"RELEASE mx {identity} {start_sha}\n".encode()


def release_atomic(target, raw):
    fd, path = tempfile.mkstemp(prefix=".cl417-release-", dir=target.parent)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    rename = ctypes.CDLL(None, use_errno=True).renameat2
    rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
    if rename(-100, os.fsencode(path), -100, os.fsencode(target), 1):
        raise OSError(ctypes.get_errno(), "exclusive watcher release publication failed; preserve evidence")
    sync(target.parent)


def alive(boot, expected_pid, expected_ticks):
    row = module(BROKER)["snapshot"](expected_pid, boot, UID, owned=True)
    need(row and row["ticks"] == expected_ticks and row["directory_uid"] == UID,
         "bound site process birth gone or changed")
    return row


def verified_watcher(lock, ready, request):
    expect = request["watcher_birth"]
    watcher = alive(ready["boot_id"], expect["pid"], expect["ticks"])
    init = ready["pid1_birth"]
    alive(ready["boot_id"], init["pid"], init["ticks"])
    need(watcher["namespace"] == ready["live_namespaces"]["pid"] and
         watcher["cgroup"] == ready["cgroup_record"] and watcher["nspid"][-1] == expect["inner_pid"],
         "watcher outside the live scope")
    path = "control/watcher/watch_shared.py"
    cmdline = Path(f'/proc/{watcher["pid"]}/cmdline').read_bytes().split(b"\x00")
    need(os.fsencode(ROOT / path) in cmdline and sha(local_bytes(path)) == lock["bundle_file_sha256"][path],
         "not the bound watcher command")
    log = [json.loads(row) for row in local_bytes("control/watcher/watch.log").splitlines()]
    need(any(row.get("event") == "watch_start" and row.get("pid") == expect["inner_pid"] for row in log),
         "watcher start has not been observed")
    phase = json.loads(local_bytes("control/watcher/state.json"))["mx"]
    need(phase["phase"] == "waiting_release", "watcher is not waiting for this release")
    table_path = "control/watcher/SCRIPT_SHA256.json"
    table = local_bytes(table_path)
    need(sha(table) == lock["bundle_file_sha256"][table_path], "watcher table changed")
    start_path = "control/watcher/scripts/00000000_04_00.0/" + ROOT.name + "/start_241.sh"
    want = lock["bundle_file_sha256"][start_path]
    need(sha(local_bytes(start_path)) == want, "start script changed")
    token = release_line(ROOT.name, json.loads(table), want)
    need(phase["release_expected"] == token.decode().strip(), "watcher expects a different token")
    return token


def find_watcher(lock, ready, request):
    init = ready["pid1_birth"]
    alive(ready["boot_id"], init["pid"], init["ticks"])
    broker = module(BROKER)
    pending, seen, matches = [init["pid"]], set(), []
    while pending:
        pid = pending.pop()
        need(pid not in seen and len(seen) < 32, "unexpected private scope size")
        seen.add(pid)
        row = broker["snapshot"](pid, ready["boot_id"], UID, owned=True)
        if row is None or row["namespace"] != ready["live_namespaces"]["pid"]:
            continue
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\x00")
        if os.fsencode(ROOT / "control/watcher/watch_shared.py") in cmd:
            matches.append({"pid": pid, "ticks": row["ticks"], "inner_pid": row["nspid"][-1]})
        pending.extend(map(int, Path(f"/proc/{pid}/task/{pid}/children").read_text().split()))
    need(len(matches) == 1, "one prepared watcher has not been observed")
    token = verified_watcher(lock, ready, {**request, "watcher_birth": matches[0]})
    return {"state": "WATCHER_WAITING_RELEASE", "watcher_birth": matches[0],
            "release_sha256": sha(token), "release_line": token.decode()}


def main(mode, request):
    actions = {"handoff": "LAB_AB_ONE_ATTEMPT", "release": "LAB_AB_WATCHER_RELEASE",
               "watcher-identity": "LAB_AB_READBACK", "observe": "LAB_AB_READBACK",
               "independent-readback": "LAB_AB_READBACK"}
    need(mode in actions and request["authorized_action"] == actions[mode],
         "action does not match its reviewed authority")
    need(socket.gethostname() == "newslab-server-241" and os.getuid() == os.geteuid() == UID
         and ROOT.resolve(strict=True) == ROOT, "unexpected host, uid or root")
    readyraw = local_bytes(READY_PATH)
    if mode == "handoff":
        lockraw = bytes.fromhex(request["candidate_site_lock_hex"])
        appraw = bytes.fromhex(request["signed_approval_hex"])
        lock, ready = validate(request, lockraw, readyraw, appraw, time.monotonic_ns(), ROOT)
        need(sha(local_bytes("control/prepare_scope.json")) == request["prepare_sha256"]
             and sha(local_bytes("control/deploy_inputs.json")) == request["deploy_sha256"],
             "physical deployment or preparation differs")
        alive(ready["boot_id"], ready["pid1_birth"]["pid"], ready["pid1_birth"]["ticks"])
        sup = module(SUP)
        with sup["gate"](ROOT):
            need(not sup["held"](ROOT) and
                 not any(os.path.lexists(ROOT / name) for name in (LOCK_PATH, APPROVAL_PATH, HANDOFF_PATH, ATTEMPT_PATH)),
                 "a prior handoff, approval or hold exists")
            validate(request, lockraw, readyraw, appraw, time.monotonic_ns(), ROOT)
            exclusive(ROOT / LOCK_PATH, lockraw)
            exclusive(ROOT / APPROVAL_PATH, appraw)
        os.execv(PY, handoff_argv(request, ROOT))
    lock, ready = validate(request, local_bytes(LOCK_PATH), readyraw, local_bytes(APPROVAL_PATH), None, ROOT)
    if mode == "watcher-identity":
        marker = local_bytes(ATTEMPT_PATH)
        actual = json.loads(marker)
        need((actual["attempt_id"], actual["lock_sha256"], actual["approval_sha256"]) ==
             (ROOT.name, request["site_lock_sha256"], request["approval_sha256"]),
             "consumption record belongs to another authorization")
        remaining = ((actual["started_monotonic_ns"] + actual["run_limit_seconds"] * 10**9)
                     - time.monotonic_ns()) // 10**9
        print(json.dumps({"state": "ATTEMPT_MARKER", "record_sha256": sha(marker),
                          "remaining_action_seconds": remaining, "attempt": actual}), flush=True)
        need(remaining > 0, "GPU action window expired")
        print(json.dumps(find_watcher(lock, ready, request)), flush=True)
        return
    if mode == "release":
        exact = json.loads(local_bytes(ATTEMPT_PATH))
        need((exact["attempt_id"], exact["lock_sha256"], exact["approval_sha256"]) ==
             (ROOT.name, request["site_lock_sha256"], request["approval_sha256"]),
             "release would target a different consumed attempt")
        sup = module(SUP)
        with sup["gate"](ROOT):
            need(not sup["held"](ROOT) and time.monotonic_ns() <
                 exact["started_monotonic_ns"] + exact["run_limit_seconds"] * 1000000000,
                 "release after hold or deadline")
            raw = verified_watcher(lock, ready, request)
            target = ROOT / "control/watcher/release/mx"
            if not target.parent.exists():
                target.parent.mkdir(mode=0o700)
            st = target.parent.lstat()
            need(target.parent.resolve(strict=True) == target.parent and
                 stat.S_ISDIR(st.st_mode) and st.st_uid == UID and not os.path.lexists(target),
                 "release path occupied or unbound")
            release_atomic(target, raw)
        print(json.dumps({"state": "RELEASE_WRITTEN", "bytes_sha256": sha(raw)}), flush=True)
        return
    need(mode in ("observe", "independent-readback"), "unsupported exact operation")
    relative = "records/host_entry.json" if mode == "observe" else "records/exit_births.json"
    target = ROOT / OBS
    need(sha(local_bytes(OBS)) == KNOWN[OBS] and sha(local_bytes(relative)) == request["receipt_sha256"],
         "evidence input or reader changed")
    os.execv(PY, [PY, "-I", "-B", "-S", str(target), mode, str(ROOT),
                  "--lock-sha256", request["site_lock_sha256"], "--approval-sha256", request["approval_sha256"],
                  "--receipt-sha256", request["receipt_sha256"], "--query-seconds", "30"])


if __name__ == "__main__":
    main(CMD, REQUEST)
