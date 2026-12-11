import hashlib
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path


EXEC = Path(__file__).resolve().parent
T5 = EXEC.parent.parent
TASK = EXEC.parent
RECORDS = EXEC / "records"
DISPATCH = TASK / "DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md"
RECEIPT = TASK / "CLAIMS_DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.txt"
PINNED_SHA = "eb7c31dd7e533472d9e62abae115a3797125945f1962f348bf2a2a0e0e4eef04"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(label, observed, expected):
    print(f"{label} expected={expected!r} observed={observed!r} match={observed == expected}", flush=True)
    if observed != expected:
        raise RuntimeError(label)


print("OBSERVED_AT", datetime.now(timezone(timedelta(hours=8))).isoformat())
check("dispatch SHA-256", digest(DISPATCH), PINNED_SHA)
receipt = RECEIPT.read_text(encoding="utf-8-sig").strip().splitlines()
check("receipt terminal", receipt[-1], "RESULT: PASS")
check("receipt dispatch digest", receipt[1], "draft sha256 after fill: " + PINNED_SHA)
for line in DISPATCH.read_text(encoding="utf-8-sig").splitlines():
    if not re.match(r"^C\d{2} \| ", line):
        continue
    identifier, kind, relative, argument, *rest = line.split(" | ")
    target = T5 / relative.replace("\\", "/")
    if kind == "sha":
        check(f"{identifier} {target}", digest(target), argument)
    elif kind == "line":
        observed = target.read_text(encoding="utf-8-sig").splitlines()[int(argument) - 1]
        needle = rest[0].removeprefix('contains "')[:-1]
        print(f"{identifier} {target}:{argument} observed={observed!r} required={needle!r}")
        check(f"{identifier} line assertion", needle in observed, True)
    elif kind == "output":
        expression = argument.removeprefix("regex ").replace("\\\\", "\\")
        observed = len(re.findall(expression, target.read_text(encoding="utf-8-sig")))
        check(f"{identifier} regex {expression}", observed, int(rest[0].removeprefix("exactly ")))
    else:
        raise ValueError(f"Unsupported claim {identifier}")

evidence = T5 / "cl722_mtr_trial_dispatch/records/supp04_20261129"
inventory = {}
for line in (evidence / "script_and_relay_digests.tsv").read_text(encoding="utf-8-sig").splitlines()[1:]:
    relative, size, sha = line.split("\t")
    inventory[relative] = (int(size), sha)

for name in ("decode_request.sh", "relay_142_after.sh", "relay142_terminal.txt", "relay_142_result.json"):
    path = evidence / name
    key = path.relative_to(T5).as_posix()
    check(key + " record identity", (path.stat().st_size, digest(path)), inventory[key])

request = (evidence / "decode_request.sh").read_text(encoding="utf-8-sig")
objects = [json.loads(x) for x in re.findall(r"supp04_decode_142\.py '(\{\"0\.h5\":.+\})'", request)]
check("historical decode argument count", len(objects), 1)
binding = objects[0]
check("approved basenames", sorted(binding), ["0.h5", "file_list.pkl"])
reassembly = (evidence / "relay_142_after.sh").read_text(encoding="utf-8-sig")
terminal = (evidence / "relay142_terminal.txt").read_text(encoding="utf-8-sig").splitlines()
chunks = json.loads((evidence / "relay_142_result.json").read_text(encoding="utf-8-sig"))["chunks"]
for name in sorted(binding):
    sha = binding[name]["sha256"]
    check(f"{name} SHA-256 format", re.fullmatch(r"[0-9a-f]{64}", sha) is not None, True)
    check(f"{name} full digest agrees with destination reassembly", bool(re.search(rf"{sha} sample1024/{re.escape(name)}\b", reassembly)), True)
    check(f"{name} destination verification evidence", f"sample1024/{name}: OK" in terminal, True)
    check(f"{name} byte count agrees with source chunks", sum(c["bytes"] for c in chunks[name]), binding[name]["bytes"])
    print(f"TRANSFER_INPUT {name} bytes={binding[name]['bytes']} sha256={sha}")
with (RECORDS / "sample1024_bindings.json").open("x", encoding="utf-8") as stream:
    json.dump(binding, stream, indent=2, sort_keys=True)
    stream.write("\n")
print("DISPATCH_AND_LOCAL_TRANSFER_BINDINGS=PASS")
