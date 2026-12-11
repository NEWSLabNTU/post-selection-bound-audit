import base64
import datetime
import hashlib
import json
from pathlib import Path


work = Path(__file__).resolve().parent
root = work.parents[2]
ssh_log = root / "cl131_post_seed2_tools/phase_b/ssh_log/2824_10.4.42.241"
meta = json.loads((ssh_log / "meta.json").read_text(encoding="utf-8"))
stdout = (ssh_log / "stdout.txt").read_bytes()
stderr = (ssh_log / "stderr.txt").read_bytes()
request = (ssh_log / "request.txt").read_bytes()
reader = (work / "read_terminal_241.sh").read_bytes()


def check(label, value, expected):
    print(f"{label}: observed={value!r}; expected={expected!r}", flush=True)
    if value != expected:
        raise ValueError(f"Mismatch: {label}")


def digest(value):
    return hashlib.sha256(value).hexdigest()


check("host", meta["host"], "10.4.42.241")
check("remote rc", meta["rc"], 0)
check("bound source SHA", digest(reader), "60a45ae963e80b6780ccba6a128dfd62a5031248479655a182018b98e4bcf9c0")
check("request SHA", digest(request.replace(b"\r\n", b"\n")), digest(reader))
check("request metadata SHA", meta["request_sha256"], digest(reader))
check("stdout SHA", digest(stdout), meta["stdout_sha256"])
check("stderr SHA", digest(stderr), meta["stderr_sha256"])
check("stderr bytes", len(stderr), 0)
fields = dict(line.split("=", 1) for line in stdout.decode("utf-8").splitlines()
              if line.startswith(("terminal_sha256=", "terminal_base64=", "result=")))
raw = base64.b64decode(fields["terminal_base64"], validate=True)
check("terminal SHA", digest(raw), fields["terminal_sha256"])
record = json.loads(raw.decode("utf-8"))
check("run ID", record["started_runs"], ["cl417-mx-s20261007-v2"])
check("state", record["state"], "completed_finished")
check("result.terminal_state", record["result"]["terminal_state"], "finished")
check("reader result", fields["result"], "W4_DUAL_STATE_MATCH")
epoch_seconds = record["time_ns"] // 1_000_000_000
taipei_offset = datetime.timezone(datetime.timedelta(hours=8))
print("terminal_at=" + datetime.datetime.fromtimestamp(epoch_seconds, taipei_offset).isoformat())
print("completed_epochs_reported=" + str(record["result"].get("completed_epochs")))
with (work / "records/terminal.json").open("xb") as output:
    output.write(raw)
