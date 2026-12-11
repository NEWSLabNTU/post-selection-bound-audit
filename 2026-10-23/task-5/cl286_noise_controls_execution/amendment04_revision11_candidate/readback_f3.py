"""Reconcile saved F3 witness, controller, and publication evidence offline."""
import hashlib
import json
from pathlib import Path


base = Path(__file__).resolve().parent.parent
records = base / "c827F3/records"
staged = base / "c827_go"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def same(label, observed, expected):
    print(json.dumps(dict(check=label, expected=expected, observed=observed)), flush=True)
    if observed != expected:
        raise ValueError(label)


def output(name, prefix):
    rows = (records / name).read_text(encoding="utf8").splitlines()
    row, = (line for line in rows if line.startswith(prefix))
    return json.loads(row[len(prefix):])


inventory = json.loads((staged / "BEFORE_RUN.json").read_bytes())
for name, pin in inventory["files"].items():
    same(name, digest(staged / name), pin)
for line in (Path(__file__).parent / "CANDIDATE_SHA256SUMS_F3.txt").read_text().splitlines():
    pin, name = line.split("  ", 1)
    same("candidate/" + name, digest(staged / "p14_small_payload_cl562/candidate" / name), pin)
before = output("f3_witness_before.stdout.txt", "F3_WITNESS ")
after = output("f3_witness_after.stdout.txt", "F3_WITNESS ")
result = json.loads((records / "NATIVE_RESULT.json").read_bytes())
same("native disposition", result["passed"], True)
same("native generations", [before["terminal"]["generation"], after["terminal2"]["generation"]], [1, 2])
same("native terminal", [before["terminal"]["status"], after["terminal2"]["status"]], ["ack_timeout", "completed"])
same("run identity", before["launch"]["run_id"], after["launch2"]["run_id"])
same("different requests", before["launch"]["request"] != after["launch2"]["request"], True)
same("generation one exited", [before["quiescence"][-1][k] for k in ("same","group","starter")], [False]*3)
same("recovered A1", [after["replay"]["generation"], after["replay"]["role"]], [2, "A1"])
same("A1 journal accepted", after["second"]["acknowledged"], before["first"]["acknowledged"])
pin = before["receipt"]["payload_sha256"]
for label, actual in [("first input",before["first"]["received_sha256"]), ("second input",after["second"]["received_sha256"]),
                      ("first actual",before["actual_sha256"]), ("final actual",after["actual_sha256"]),
                      ("final envelope",after["receipt"]["payload_sha256"])]:
    same(label, actual, pin)
same("published envelope retained", before["receipt"] == after["receipt"], True)
same("A1 durable state", [after["actual"][k] for k in ("role","status","child_exitcode")], ["A1","completed",1])
roles = ["A1","A2","A3"] + [f"{family}{index}" for index in range(1,7) for family in ("B","C")]
same("spawn order", [r["role"] for r in after["spawn"]], roles)
comparison = output("compare.stdout.txt", "P14_COMPARISON ")
same("synthetic comparison", [comparison[k] for k in ("passed","roles","crosses","real_HDF5_opens")], [True,15,6,0])
same("reference payloads", result["reference_results"], 15)
same("report digest", result["publication"]["sha256"], comparison["report_sha256"])
same("publication", result["publication"]["appended"], True)
same("log acknowledgements", result["log_entries"], 15)
pre = json.loads((records / "native.before.json").read_bytes())
post = json.loads((records / "native.after.json").read_bytes())
same("formal log unchanged", post["formal_sha256"], pre["formal_sha256"])
same("controller failure", post["error"], None)
