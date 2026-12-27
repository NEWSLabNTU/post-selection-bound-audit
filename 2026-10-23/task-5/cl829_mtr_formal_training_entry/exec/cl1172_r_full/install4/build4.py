"""install_r4.sh, resume_241_r4.sh, arm_241_s08_r4.sh out of the approved r3 files. usage: python -I -B build4.py"""
import base64, hashlib, re
from pathlib import Path
I = Path("../install"); sha = lambda b: hashlib.sha256(b).hexdigest()
NS = ("zero_share.py", "verify_zero_seg.py")
new = {n: Path("../v3", n).read_bytes() for n in NS}; old = {n: sha(Path("../v2", n).read_bytes()) for n in NS}
first = {"zero_share.py": "a757cb5a6958450a49394d3ed6d107239ba22c929ebe256a7c548758c903ce0a", "verify_zero_seg.py": "a9e6c7abb39ed847c01aa3e8f74ba125529123d0eaedee11da5c2b16249740a4"}
place = lambda n: n.replace(".py", "_v2_%s.py" % old[n][:8]); prev = lambda n: n.replace(".py", "_v1_%s.py" % first[n][:8])
b32 = lambda raw: (lambda b: "\n".join(b[i:i + 120] for i in range(0, len(b), 120)))(base64.b32encode(raw).decode())
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a); return s.replace(a, b)
s = (I / "install_r3.sh").read_text(encoding="utf-8")
head, _, rest = s.partition("base32 -d > zero_share.py.r3tmp"); tail = rest[rest.index("cp -p zero_share.py"):]
tail = tail[tail.index("sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt"):]
head = re.sub(r"# CL1172 section 1:.*?usage: bash -s", "# The two programs of arms V and R again (v3): another Top-1 in the last batch of a window is recorded; in a full batch it stops, like V. The v2 files stay under another name\n# (copied first, then the new file takes the name in one step). Starts nothing, no signal, no labels. usage: bash -s", head, flags=re.S)
head = re.sub(r"L=\S+PACKAGE_SHA256\w*\.txt", "L=$P/PACKAGE_SHA256_R3.txt", head); assert head.count("L=$P/PACKAGE_SHA256_R3.txt") == 4
head = rep(head, "for f in PACKAGE_SHA256_R3.txt", "for f in PACKAGE_SHA256_R4.txt")
for n in NS: head = rep(head, prev(n), place(n))
put = "".join('''base32 -d > %s.r4tmp <<'NEW'
%s
NEW
[ "$(sha256sum < %s.r4tmp | cut -d' ' -f1)" = %s ]
''' % (n, b32(new[n]), n, sha(new[n])) for n in NS)
swap = "".join("cp -p %s %s; mv -f %s.r4tmp %s\n" % (n, place(n), n, n) for n in NS)
sed = "sed " + " ".join("-e 's/^%s  %s$/%s  %s\\n%s  %s/'" % (old[n], n, sha(new[n]), n, old[n], place(n)) for n in NS) + ' "$L" > PACKAGE_SHA256_R4.txt\n'
s = head.replace("r3tmp", "r4tmp") + put + swap + sed + tail.replace("_R3.txt", "_R4.txt")
Path("install_r4.sh").write_bytes(s.encode())
t = (I / "resume_241_r3.sh").read_text(encoding="utf-8")
a, b = t.index("  grep -q '^241g1 .* zero 06 750 1500"), t.index("; [ ! -e $N ]")
t = t[:a] + '''  grep -q '^241g1 2026-12-14T13:55:46+0800 zero 06 750 1500: __ZERO_CHECK_FAILED ' $C/STOP_ALL; Z=$(grep ' ZQ_STOP zero 06 750 1500: ' $X/run_s06_gpu1b/queue.log | tail -n 1); echo "$Z" | grep -q '"top1_differs": 91, '; echo "$Z" | grep -q '"last_batch_rows": 91, '; echo "$Z" | grep -q '"V": {"actions": 2171, "formal_sha256": "[0-9a-f]*", "pass": true'; echo "STOP_ALL is the Top-1 of the last batch of window 1078, V passed"''' + t[b:]
t = re.sub(r"# CL1172 section 1, on 241.*?usage: bash -s resume ", "# On 241 after install_r4.sh 241_06: the zero rows of seed 06 go on on GPU1. STOP_ALL of the claim table (written 13:55 for the Top-1 of one last batch) gets another name, nothing is deleted.\n# usage: bash -s resume ", t, flags=re.S)
t = t.replace("after window 760", "after window 1078").replace("PACKAGE_SHA256_R3.txt", "PACKAGE_SHA256_R4.txt").replace("run_241_r3.sh", "run_241_r4.sh")
t = rep(t, "N=$X/r3_cl1172", "N=$X/r4_top1_last"); t = t.replace("STOP_ALL_20261214_R_LIMIT_lifted_by_CL1172", "STOP_ALL_20261214_TOP1_LAST_BATCH_lifted")
assert "r3" not in t.lower().replace("pr3", ""), re.findall(r".*r3.*", t)
Path("resume_241_r4.sh").write_bytes(t.encode())
l3 = (I / "S08_PACKAGE_SHA256_R3.txt").read_text(); out = []
for x in l3.splitlines():
    h, n = x.split("  "); out += ["%s  %s" % (sha(new[n]), n), "%s  %s" % (old[n], place(n))] if n in new else [x]
l4 = "\n".join(out) + "\n"; assert l4.count("_v2_") == 2
Path("S08_PACKAGE_SHA256_R4.txt").write_bytes(l4.encode())
a = (I / "arm_241_s08_r3.sh").read_text(encoding="utf-8").replace("PACKAGE_SHA256_R3.txt", "PACKAGE_SHA256_R4.txt")
a = rep(a, sha(l3.encode()), sha(l4.encode()), 2)
Path("arm_241_s08_r4.sh").write_bytes(a.encode())
for p in ("install_r4.sh", "resume_241_r4.sh", "arm_241_s08_r4.sh", "S08_PACKAGE_SHA256_R4.txt"): print(sha(Path(p).read_bytes()), p)
