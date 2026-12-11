import base64
import hashlib
import json
from pathlib import Path

here = Path(__file__).resolve().parent
journal = here.parent / "cl131_post_seed2_tools/phase_b/ssh_log"
new = journal / "3030_10.4.42.241"
old = journal / "3029_10.4.42.241"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(condition, reason):
    if not condition:
        raise SystemExit(f"STOP: {reason}")


meta = json.loads((new / "meta.json").read_bytes())
raw = (new / "stdout.txt").read_bytes()
check(meta["rc"] == 0 and sha(raw) == meta["stdout_sha256"]
      and sha((new / "stderr.txt").read_bytes()) == meta["stderr_sha256"], "SSH receipt mismatch")
check(meta["request_sha256"] == "7e80a8592813f03a9852a584bcbbbaa1ed11b0aa71e46759f7244f7a1edfc906",
      "request SHA mismatch")
previous = (old / "stdout.txt").read_bytes()
check(sha(previous) == "ef5d7933825db17a9f711d3a9cf94273a69b563e09184d81130e2a4c56e0a91f",
      "prior observation SHA mismatch")
prior = next(json.loads(line[10:]) for line in previous.splitlines() if line.startswith(b"S1_DIRECT "))
last = prior["state"]["last_receipt"]
expected = prior["receipts"][last]["sha256"]
names = [json.loads(line.split(b" ", 1)[1]) for line in raw.splitlines() if line.startswith(b"CL645_RECORD_NAMES ")]
check(names == [[f"after_{epoch:03d}" for epoch in range(23, 100)]], f"unexpected receipt sequence: {names}")
rows = [json.loads(line.split(b" ", 1)[1]) for line in raw.splitlines() if line.startswith(b"CL645_FILE ")]
paths = {name: f"{last}/{name}" for name in ("stdout.txt", "judge_stdout.txt", "receipt.json")}
mx = "/home/thsxw/cl417_exposure/mx_r3"
native = "a93dde243a8a4fddbdc3ff9f5bb9387b"
paths.update({"terminal.json": mx + "/code/job/terminal.json",
              "run_record.json": mx + f"/runtime/cl417-mx-s20261007-v3/runs/{native}/run_record.json"})
check(len(rows) == len(paths) and {row["name"] for row in rows} == paths.keys(), "unexpected file set")
decoded = {}
for row in rows:
    name = row["name"]
    data = base64.b64decode(row.pop("base64"), validate=True)
    check(row["path"] == paths[name] and sha(data) == row["sha256"] and len(data) == row["bytes"],
          f"{name}: transfer integrity mismatch")
    check(name not in expected or row["sha256"] == expected[name], f"{name}: differs from #3029")
    decoded[name] = data
terminal = json.loads(decoded["terminal.json"])
check(terminal.get("state") == "completed_finished" and terminal.get("result", {}).get("terminal_state") == "finished",
      "terminal differs from r2")
run = json.loads(decoded["run_record.json"])
check(run.get("run_identity") == "cl417-mx-s20261007-v3" and run.get("run_id", native) == native, "run identity mismatch")
verdict = json.loads(decoded["receipt.json"])["verdict"]
check(verdict["status"] == "ALL_HOLD" and verdict["verified_epoch"] == 100
      and verdict["epochs"] == list(range(1, 101)), "receipt differs from r2")
judge = decoded["judge_stdout.txt"].splitlines()
check(all(any(line.startswith(f"SUMMARY E{n} PASS".encode()) for line in judge) for n in range(1, 6))
      and judge[-1] == b"JUDGE ALL_HOLD", "judge differs from r2")

out = here / "originals_3030"
out.mkdir()
for name, data in decoded.items():
    (out / name).write_bytes(data)
(out / "records_names.json").write_text(json.dumps(names[0], indent=2) + "\n", encoding="utf-8")
(out / "SHA256_MANIFEST.json").write_text(json.dumps({"ssh": meta, "originals": rows}, indent=2) + "\n", encoding="utf-8")
for row in rows:
    print(row["sha256"], row["name"], row["bytes"])
print(f"PASS: {len(names[0])} receipt names, epoch {verdict['verified_epoch']}, {terminal['state']}")
