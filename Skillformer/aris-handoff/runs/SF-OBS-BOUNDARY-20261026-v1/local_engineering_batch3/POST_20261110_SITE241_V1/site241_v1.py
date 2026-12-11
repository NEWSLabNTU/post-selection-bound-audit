# -*- coding: utf-8 -*-
"""Server 241 access for the engineering benchmark (test only; not part of the reviewed chain).

- One SSH call per invocation with the reviewed transport's fixed options (`first_d0_server_request_runner_v3`), the
  local key, strict host-key checking against the existing known_hosts entry, no retry, no agent or port
  forwarding. Every call is recorded under SITE241_CALLS/<label>/ (argv, payload SHA, exit code, stdout, stderr).
- Our root on 241: /home/thsxw/skillformer_obs_boundary_v1 (HDD, our account's home). The lab-shared NVMe
  (/mnt/evo) and the other mainline's environment and files are never written or used.
- GPU: only GPU0, by UUID (GPU1 belongs to the other mainline).
User decision 2026-11-10 (verbatim): "可以，现在241上面跑一个短基准，看看瓶颈在哪里，然后再敲定数据分别放在哪个盘。…
数据采用服务器之间直传（另一主线也是这样子的）。"
usage: python -I -B site241_v1.py probe <label>
       python -I -B site241_v1.py run <label> <remote command> [payload file]
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT_DIR = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT_DIR / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

HOST = "thsxw@10.4.42.241"
ROOT = "/home/thsxw/skillformer_obs_boundary_v1"
GPU0_UUID = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
PROBE = ("/usr/bin/timeout -k 5 60 /bin/sh -ec 'ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args; echo ===GPU; "
         "nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits; "
         "echo ===APPS; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits; "
         "echo ===LOAD; cat /proc/loadavg; free -m | head -2'")
CALLS = HERE / "SITE241_CALLS"


def argv(command):
    return [str(transport.SSH)] + transport.SSH_OPTIONS + [HOST, command]


def call(label, command, payload=None, timeout=600):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", label):
        raise SystemExit("label must be a plain name")
    folder = CALLS / label
    folder.mkdir(parents=True, exist_ok=False)
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv(command), input=payload, capture_output=True, timeout=timeout,
                              stdin=None if payload is not None else subprocess.DEVNULL)
        code, out, err, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, out, err, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    (folder / "stdout.txt").write_bytes(out)
    (folder / "stderr.txt").write_bytes(err)
    record = {"label": label, "host": HOST, "argv": argv(command), "connections": 1, "retry": False,
              "payload_sha256": hashlib.sha256(payload).hexdigest() if payload else None, "exit_code": code,
              "error": error, "started_at_utc": started, "finished_at_utc": datetime.now(timezone.utc).isoformat(),
              "stdout_sha256": hashlib.sha256(out).hexdigest()}
    (folder / "CALL.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    return code, out, err


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "probe":
        code, out, err = call(sys.argv[2], PROBE, timeout=120)
    else:
        payload = Path(sys.argv[4]).read_bytes() if len(sys.argv) > 4 else None
        code, out, err = call(sys.argv[2], sys.argv[3], payload)
    sys.stdout.write(out.decode("utf-8", "replace")[-12000:])
    sys.stderr.write(err.decode("utf-8", "replace")[-2000:])
    raise SystemExit(0 if code == 0 else 2)
