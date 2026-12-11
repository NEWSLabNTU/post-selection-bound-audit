# Upload stop_b6_after_run2.sh to /home/thsxw/skillformer_obs_boundary_v1/ops/ and start it detached (setsid nohup,
# nice 19) with one SSH call through the 241 site transport. Records METHOD.json, stdout, stderr here.
import hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"))
import first_d0_server_request_runner_v3 as transport
script = (HERE / "stop_b6_after_run2.sh").read_bytes()
assert b"\r" not in script
D = "/home/thsxw/skillformer_obs_boundary_v1/ops"
remote = ("/usr/bin/timeout -k 5 60 /bin/sh -ec 'umask 077; mkdir -p %s; test ! -e %s/stop_b6_after_run2.sh; "
          "cat > %s/stop_b6_after_run2.sh; sha256sum %s/stop_b6_after_run2.sh; "
          "setsid nohup nice -n 19 /bin/bash %s/stop_b6_after_run2.sh >> %s/stop_b6_after_run2.log 2>&1 < /dev/null & "
          "echo WATCHER_PID=$!'" % (D, D, D, D, D, D))
argv = [str(a) for a in transport.ssh_argv(remote)]
t0 = datetime.now(timezone.utc).isoformat()
proc = subprocess.run(argv, input=script, capture_output=True, timeout=90)
rec = {"started_at_utc": t0, "finished_at_utc": datetime.now(timezone.utc).isoformat(), "argv": argv,
       "exit_code": proc.returncode, "script_sha256": hashlib.sha256(script).hexdigest(),
       "user_order": "I need you to stop after the run2 finished. this is my order. (2026-11-20)"}
(HERE / "METHOD.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
(HERE / "stdout.txt").write_bytes(proc.stdout)
(HERE / "stderr.txt").write_bytes(proc.stderr)
print(proc.returncode, proc.stdout.decode(), proc.stderr.decode()[-500:], rec["script_sha256"])
