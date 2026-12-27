"""Pre-send gate. Usage: presend.py T5 EXECDIR DISPATCH CHECKOUT
Exits 0 only if: the registration page digest equals dispatch C01; exec\\consult.py equals dispatch C07;
CHECKOUT (check_package run on EXECDIR) ends RESULT: PASS and names the QUESTION.md and request.json
digests that EXECDIR holds now; no SENT.json, ACK.json, ANSWER.md, PARTIAL.txt or RECEIPT.json exists yet."""
import pathlib, re, sys, hashlib
T5, EX, DISP, CO = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]), pathlib.Path(sys.argv[4])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
d = DISP.read_text(encoding="utf-8")
c01 = re.search(r"^C01 \| sha \| (T5\\[^|]+) \| ([0-9a-f]{64})$", d, re.M)
c07 = re.search(r"^C07 \| exec \| (T5\\[^|]+) \| ([0-9a-f]{64})$", d, re.M)
co = CO.read_text(encoding="utf-8").replace("\r", "")
m = re.search(r"^package \S+ QUESTION\.md ([0-9a-f]{64}) \d+ request\.json ([0-9a-f]{64})$", co, re.M)
checks = [
    ("registration page digest", sha(T5 / c01.group(1)[3:]) == c01.group(2)),
    ("exec consult.py equals dispatch C07", sha(EX / "consult.py") == c07.group(2)),
    ("check output ends RESULT: PASS", co.rstrip().endswith("RESULT: PASS")),
    ("check output names the package digests", m is not None),
    ("QUESTION.md is the checked bytes", m is not None and sha(EX / "QUESTION.md") == m.group(1)),
    ("request.json is the checked bytes", m is not None and sha(EX / "request.json") == m.group(2)),
    ("nothing sent yet", not any((EX / n).exists() for n in ("SENT.json", "ACK.json", "ANSWER.md", "PARTIAL.txt", "RECEIPT.json"))),
]
for name, ok in checks: print(("OK   " if ok else "FAIL ") + name)
print("request sha", m.group(2) if m else None)
sys.exit(0 if all(ok for _, ok in checks) else 1)
