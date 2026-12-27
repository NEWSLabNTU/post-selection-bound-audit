"""PC test of status_241.py.   usage: python -I -B test_status_pc.py NEW_FOLDER"""
import json
import subprocess
import sys
from pathlib import Path

ROOT, HERE, good, n = Path(sys.argv[1]), Path(__file__).resolve().parent, 0, 0
ROOT.mkdir(parents=True)
CODE = (HERE / "status_241.py").read_text().replace('os.path.exists("/proc/" + pid.group(1))', 'pid.group(1) == "1"')   # no /proc on the PC: process 1 stands for a living waiter
(ROOT / "status_pc.py").write_text(CODE)
L = lambda c, k, n=10: "".join(json.dumps({"seen": {"chain": c, "chain_programs": k}, "time": "t", "result": "wait", "why": "x"}) + "\n" for _ in range(n))
A = "t W_ARMED pid 1 limit_s 54000\n"
for name, want, wait, looks, queue in (
        ("chain runs", "WAITING", A, L("no EXIT.json", 3), None), ("chain gone, no end mark", "CHAIN_GONE_WITHOUT_END_MARK", A, L("no EXIT.json", 3, 7) + L("no EXIT.json", 0, 3), None),
        ("chain gone in one look only", "WAITING", A, L("no EXIT.json", 3, 9) + L("no EXIT.json", 0, 1), None), ("chain failed", "CHAIN_ENDED_failed", A, L("no EXIT.json", 3, 9) + L("failed", 0, 1), None),
        ("completed, ten looks without a start", "CHAIN_COMPLETED_BUT_HELD_BACK", A, L("completed", 1), None), ("completed just now", "WAITING", A, L("no EXIT.json", 3, 8) + L("completed", 1, 2), None),
        ("limit", "WAITER_ENDED_WITHOUT_START", A + "t W_LIMIT not started\n", L("no EXIT.json", 3), None), ("waiter gone", "WAITER_NOT_ALIVE", A.replace("pid 1 ", "pid 2 "), L("no EXIT.json", 3), None),
        ("run going", "RUNNING rows done 1", A + "t W_STARTED\n", L("completed", 0), "t ZQ_START host 241 pid 5\nt ZQ_ROW_DONE order 06\nt ZQ_STEP x\n"),
        ("run stopped", "RUN_STOPPED", A + "t W_STARTED\n", L("completed", 0), "t ZQ_START host 241 pid 5\nt ZQ_STOP H-1 seed 06: rows differ : report\nRUN_241_END rc 4 t\n"),
        ("run finished", "RUN_FINISHED rows done 1", A + "t W_STARTED\n", L("completed", 0), "t ZQ_START host 241 pid 5\nt ZQ_ROW_DONE order 06\nt ZQ_DONE rows\nRUN_241_END rc 0 t\n")):
    n += 1
    d = ROOT / ("c%02d" % n)
    d.mkdir()
    (d / "wait.log").write_text(wait)
    (d / "wait_decisions.jsonl").write_text(looks)
    if queue:
        (d / "run_s06").mkdir()
        (d / "run_s06/queue.log").write_text(queue)
    x = subprocess.run([sys.executable, "-I", "-B", str(ROOT / "status_pc.py"), str(d)], capture_output=True, text=True)
    ok = x.stdout.startswith("STATUS " + want + " ") and x.returncode == 0
    good += ok
    print("CASE", "PASS" if ok else "FAIL", name, "|", x.stdout.strip()[:150], x.stderr[-200:])
print("TEST_STATUS_PC", "ALL_PASS" if good == n else "FAIL", good, "of", n)
sys.exit(good != n)
