"""Read-only checks for CL1182: programs embedded in install_r3.sh, embedded reserve program, batch size against zero difference."""
import base64, difflib, hashlib, json, re, collections
from pathlib import Path
E = Path(r"D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec")
sha = lambda b: hashlib.sha256(b).hexdigest()

txt = (E / r"cl1172_r_full\install\install_r3.sh").read_bytes().decode("utf-8")
parts = re.findall(r"base32 -d > (\S+) <<'NEW'\n(.*?)\nNEW\n", txt, flags=re.S)
for name, body in parts:
    raw = base64.b32decode("".join(body.split()))
    want = (E / "cl1172_r_full" / "v2" / name.replace(".r3tmp", "")).read_bytes()
    print("EMBEDDED", name, sha(raw), "equals v2 file:", raw == want)

# old programs on the PC by digest, own diff
old = {}
for p in (E / "cl1138_gpu1").rglob("*zero_s*.py"):
    old.setdefault(sha(p.read_bytes()), p)
for p in (E / "cl1138_gpu1").rglob("verify_zero_seg*.py"):
    old.setdefault(sha(p.read_bytes()), p)
for p in (E / "cl1138_gpu1").rglob("zero_share*.py"):
    old.setdefault(sha(p.read_bytes()), p)
for pre, new in (("a757cb5a", "zero_share.py"), ("a9e6c7ab", "verify_zero_seg.py")):
    hit = [p for s, p in old.items() if s.startswith(pre)]
    print("OLD", pre, hit[0].relative_to(E) if hit else "NOT FOUND")
    if hit:
        a = hit[0].read_text(encoding="utf-8").splitlines()
        b = (E / "cl1172_r_full" / "v2" / new).read_text(encoding="utf-8").splitlines()
        d = [x for x in difflib.unified_diff(a, b, lineterm="", n=0) if not x.startswith(("---", "+++", "@@"))]
        print("  lines removed", sum(x[0] == "-" for x in d), "added", sum(x[0] == "+" for x in d))
        stored = (E / "cl1172_r_full" / "v2" / ("DIFF_" + new.replace(".py", ".txt"))).read_text(encoding="utf-8").splitlines()
        s = [x for x in stored if not x.startswith(("---", "+++", "@@"))]
        print("  stored diff equals mine:", s == d)

send = (E / r"cl1172_pos06\send_reserve_139.sh").read_text(encoding="utf-8")
body = send.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
print("RESERVE embedded equals reserve_06.py:", body.strip() == (E / r"cl1172_pos06\reserve_06.py").read_text(encoding="utf-8").strip())

rows = collections.defaultdict(list)
for line in (E / r"cl1172_pad\records\PAD_241_01.txt").read_text(encoding="utf-8").splitlines():
    k, _, rest = line.partition(" ")
    try:
        rows[k].append(json.loads(rest))
    except ValueError:
        pass
Z = [r for r in rows["ZERO"]]
N = [r for r in Z if r["n1_rows"]]
print("ZERO windows", len(Z), "with N1 rows", len(N))
print("first_formal_batch below 128, with N1 rows: size -> filled six_m, at_last_size six_m, last_batch, n1_rows")
for r in sorted(N, key=lambda r: r["first_formal_batch"]):
    if r["first_formal_batch"] < 128:
        print("  ", r["first_formal_batch"], r["at_128"]["six_m"], r["at_last_size"] and r["at_last_size"]["six_m"], r["last_batch"], r["n1_rows"], "ordinal", r["ordinal"])
print("all 202 windows: S0 batch size -> windows, equal to 128-row output")
c = collections.defaultdict(lambda: [0, 0, 0.0])
for r in Z:
    q = c[r["first_formal_batch"]]; q[0] += 1; q[1] += r["equal_rows_of_128"] == 128; q[2] = max(q[2], r["at_128"]["six_m"])
for s in sorted(c):
    print("  S0 batch", s, c[s])
print("S0 batch = 128: last batch size -> windows, zero difference (six modes) > 0, max")
c = collections.defaultdict(lambda: [0, 0, 0.0])
for r in N:
    if r["first_formal_batch"] == 128 and r["at_last_size"]:
        q = c[r["last_batch"]]; q[0] += 1; q[1] += r["at_last_size"]["six_m"] > 0; q[2] = max(q[2], r["at_last_size"]["six_m"])
for s in sorted(c):
    print("  last", s, c[s])
print("POS: tail size -> batches, stored==filled on all rows, max six")
c = collections.defaultdict(lambda: [0, 0, 0.0])
for r in rows["POS"] + rows["LIST"]:
    q = c[r["rows"]]; q[0] += 1; q[1] += r["stored_equals_a"] == r["rows"]; q[2] = max(q[2], r["stored_against_a"]["six_m"])
for s in sorted(c):
    print("  tail", s, c[s])
