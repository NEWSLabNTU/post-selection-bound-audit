"""Case A only: rehearse the audit transport without reading any label array."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pc_audit_relay_candidate as relay

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "code"))
import ho7b_join_reader as reader

SERVER = r'''
import hashlib, json, sys
from pathlib import Path

base = Path("/home/thsxw/cl999_glue_rehearsal/join_build")
root = base / "g4_05"
entry = json.loads((root / "standins.json").read_text())["configs"]["A"]
cfg_path = root / "configs/config_A.json"
raw = cfg_path.read_bytes()
assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
cfg = json.loads(raw)
rc = cfg["reader"]
h5 = root / "heldout.h5"
assert cfg["mode"] == "rehearsal" and Path(rc["h5"]) == h5
assert Path(rc["release_path"]) == root / "release_A.md"
assert Path(rc["approval_path"]) == root / "approval.md"
assert Path(rc["cache_dir"]) == root / "cache"
binding_file = root / "binding_A.json"
b = json.loads(binding_file.read_text())
assert Path(b["standin_root"]) == root
sys.path[:0] = [str(base / "code_g4_05"), cfg["bound_dir"], cfg["code_r3"]]
import ho7b_join_reader as r
assert r.own_sha256() == "e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5"
binding = r.Binding(**b)
print("CASE_A " + json.dumps([rc["release_sha256"], r.own_sha256(), binding.a1_manifest_sha256]), flush=True)
log = RemoteAccessLog(rc["access_log"], sys.stdout, sys.stdin, r.AccessLog.now_241)
source_sha = r.sha_file
opens = []
def observe(path):
    if Path(path) == h5:
        assert log.entry == 1
        opens.append("after_pc_ack")
    return source_sha(path)
r.sha_file = observe
with (root / "cache/WINDOWS.jsonl").open() as fh:
    key = next(row["window_id"] for row in map(json.loads, fh) if row["status"] == "cached")
subject = r.LabelReader.heldout(str(h5), rc["cache_dir"], rc["cache_windows_sha256"], [key],
    rc["approval_path"], rc["approval_sha256"], rc["release_path"], rc["release_sha256"],
    log, rc["pc_time"], binding)
assert opens == ["after_pc_ack"]
log.finish(subject.windows_read, 0)
print("CASE_A_ORDER PASS: one stand-in hash after PC ACK; no label array read", flush=True)
'''
check = reader.own_sha256()
assert check == "e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5"
local_log = HERE / "CASE_A_STANDIN_PC_AUDIT_20261209.md"
if local_log.exists():
    raise SystemExit("Stand-in audit receipt already exists")
remote = base64.b64encode((HERE.joinpath("pc_audit_relay_candidate.py").read_text(encoding="utf-8") + "\n" + SERVER).encode()).decode()
python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
command = python + " -I -B -u -c \"import base64;exec(base64.b64decode('" + remote + "'))\""
argv = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
        "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o",
        "ServerAliveCountMax=4", "thsxw@10.4.42.241", command]
with subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8") as child:
    hello = child.stdout.readline()
    if not hello.startswith("CASE_A "):
        child.stdin.close()
        raise SystemExit("Existing case A not bound; no audit reply sent")
    digests = json.loads(hello[len("CASE_A "):])
    assert digests[1] == check
    sink = reader.AccessLog(local_log)
    result = relay.pc_bridge(child, sink, digests, sys.stdout)
if result != 0 or sink._entries() != ([1], [1]):
    raise SystemExit("Stand-in did not return both audit lines")
print("PC_RECEIPT_SHA256", hashlib.sha256(local_log.read_bytes()).hexdigest())
