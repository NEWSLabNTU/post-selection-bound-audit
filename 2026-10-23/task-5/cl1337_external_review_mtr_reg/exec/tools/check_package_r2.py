"""Check one review package folder (QUESTION.md + request.json) against the original files.
Usage: check_package.py T5 PKGDIR DISPATCH [ALLOW_DENSE]
R1  every material line maps to its file and line, verbatim except server paths; full texts complete;
    excerpts within the bound line +-2; every D1 claim row outside the full texts accounted for once.
R2  no DenseTNT number line (unless reviewed in ALLOW_DENSE), server path, address, account or key.
R3  request.json is the consult.py request whose input is exactly QUESTION.md.
X1  the header asks exactly the dispatch's two questions (dispatch lines 12-13 verbatim, two '?')."""
import pathlib, re, sys, json, hashlib

T5 = pathlib.Path(sys.argv[1]); PKG = pathlib.Path(sys.argv[2]); DISP = pathlib.Path(sys.argv[3])
ALLOWF = pathlib.Path(sys.argv[4]) if len(sys.argv) > 4 else None
SERVER = re.compile(r"(?<![\w:/.\]\)])/(?:home|tmp\d*|mnt|data\d*|root|srv|opt|media|scratch|var|usr)(?:/[^\s|`'\"(),;\[\]<>]*[^\s|`'\"(),;\[\]<>.:])?")
SERVERROOT = re.compile(r"(?<![\w:/.\]\)])/(?:home|tmp\d*|mnt|data\d*|root|srv|opt|media|scratch|var|usr)/")
IPV4 = re.compile(r"(?<![\d.])\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}(?![\d.])")
ACCOUNT = re.compile(r"thsxw|12254|yatming|yiming|@[A-Za-z0-9-]+\.[A-Za-z]{2,}", re.I)
KEY = re.compile(r"sk-[A-Za-z0-9_-]{16,}|Bearer\s+\S|OPENAI_API_KEY|api[_-]?key\s*[:=]", re.I)
DENSE = re.compile(r"densetnt|\bdense\b|\bS6\b", re.I)
FOLDERTOK = re.compile(r"[\w\\/.-]*(?:_densetnt|densetnt_|dense_)[\w\\/.-]*", re.I)
DNUM = re.compile(r"(?<![A-Za-z\d.])\d+\.\d+|[=≈]\s*[-−]?\d|\d\s*(?:mm|%)")
BADFILE = re.compile(r"label|truth|sumx|statx|private|per_window|perwindow|actions\.jsonl|components\.npz", re.I)
BEGIN_D = re.compile(r"^===== (D\d) BEGIN: (.+) \| (T5\\[^|]+) \| SHA-256 ([0-9a-f]{64}) \| (\d+) lines =====$")
BEGIN_E = re.compile(r"^===== (E\d\d) BEGIN: claim (C\d+) of D1 \| (T5\\[^|]+) \| SHA-256 ([0-9a-f]{64}) \| bound line (\d+) =====$")
MAT = re.compile(r"^ *(\d+) \| (.*)$")
SHAROW = re.compile(r"^(C\d+) \| (T5\\[^|]+) \| ([0-9a-f]{64})$")
WROW = re.compile(r"^(C\d+) \| (T5\\[^|]+) \| line (\d+)$")

def sha(b): return hashlib.sha256(b).hexdigest()
def src_lines(rel):
    b = (T5 / rel[3:]).read_bytes()
    L = b.decode("utf-8").split("\n")
    if L and L[-1] == "": L = L[:-1]
    return b, [s[:-1] if s.endswith("\r") else s for s in L]

fails = {"R1": [], "R2": [], "R3": [], "X1": []}
def fail(row, msg): fails[row].append(msg)

disp = DISP.read_text(encoding="utf-8").split("\n")
dclaims = {}
for s in disp:
    m = re.match(r"^(C0[1-6]) \| sha \| (T5\\[^|]+) \| ([0-9a-f]{64})$", s)
    if m: dclaims[m.group(2)] = m.group(3)
assert len(dclaims) == 6, dclaims
REG = [p for p in dclaims if p.endswith("REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md")][0]
q = (PKG / "QUESTION.md").read_bytes(); text = q.decode("utf-8")
if "\r" in text: fail("R1", "carriage return in package")
lines = text.split("\n")
if lines[-1] != "": fail("R1", "package does not end with a newline")
lines = lines[:-1]

# X1 header
try: hz = lines.index("## Materials")
except ValueError: hz = None; fail("X1", "no '## Materials' line")
header = lines[:hz] if hz is not None else []
for k in (12, 13):
    if disp[k - 1] not in header: fail("X1", f"dispatch line {k} not verbatim in header")
qmarks = "\n".join(header).count("?")
if qmarks != 2: fail("X1", f"header has {qmarks} question marks")

# D1 claim rows
regb, regL = src_lines(REG)
a = regL.index("```claims"); z = regL.index("```", a + 1)
rows = [r.split(" | ") for r in regL[a + 1:z]]
need = {}
for r in rows:
    if r[1] in ("nocode", "nonvalue") or r[2] in dclaims: continue
    need[r[0]] = r
seen = {}

# R1 walk
allow = set()
if ALLOWF:
    for s in ALLOWF.read_text(encoding="utf-8").split("\n"):
        if s and not s.startswith("#"):
            f = s.split(" | "); allow.add((f[0], int(f[1]), f[2]))
flagged = []
i = (hz + 1) if hz is not None else len(lines)
dseen = set(); state = None
while i < len(lines):
    s = lines[i]
    md, me = BEGIN_D.match(s), BEGIN_E.match(s)
    if md or me:
        if md:
            bid, rel, h, n = md.group(1), md.group(3), md.group(4), int(md.group(5))
            if rel not in dclaims: fail("R1", f"{bid} file not named by the dispatch")
            elif dclaims[rel] != h: fail("R1", f"{bid} digest differs from the dispatch")
            dseen.add(rel)
        else:
            bid, cid, rel, h, n = me.group(1), me.group(2), me.group(3), me.group(4), int(me.group(5))
            r = need.get(cid)
            if r is None or r[2] != rel or r[1] not in ("line", "value", "ruling") or int(r[3]) != n:
                fail("R1", f"{bid} claim {cid} does not match a D1 line row")
            seen[cid] = seen.get(cid, 0) + 1
            if BADFILE.search(rel): fail("R2", f"{bid} excerpt from a forbidden kind of file")
        b, L = src_lines(rel)
        if sha(b) != h: fail("R1", f"{bid} stated digest differs from the file")
        j = i + 1; nums = []
        while j < len(lines) and lines[j] != f"===== {bid} END =====":
            m = MAT.match(lines[j])
            if not m: fail("R1", f"{bid} unparsed line at package line {j+1}");
            else:
                k, t = int(m.group(1)), m.group(2)
                nums.append(k)
                if not (1 <= k <= len(L)) or SERVER.sub("[server path]", L[k - 1]) != t:
                    fail("R1", f"{bid} line {k} differs from the file")
                ft = FOLDERTOK.sub(" ", t)
                if DENSE.search(ft) and DNUM.search(ft) and (bid, k, sha(t.encode())) not in allow:
                    flagged.append((bid, k, sha(t.encode())))
            j += 1
        if j >= len(lines): fail("R1", f"{bid} has no END line"); break
        if nums != sorted(set(nums)): fail("R1", f"{bid} line numbers not increasing")
        if md and nums != list(range(1, len(L) + 1)): fail("R1", f"{bid} is not the whole file ({len(nums)} of {len(L)} lines)")
        if md and n != len(L): fail("R1", f"{bid} stated line count wrong")
        if me and (n not in nums or any(abs(k - n) > 2 for k in nums)): fail("R1", f"{bid} lines outside bound +-2 or bound missing")
        i = j + 1; continue
    if s == "" or s in ("===== Files bound by SHA-256 only (content not included) =====",
                         "===== Files bound by line whose bound line is not included =====",
                         "===== END OF MATERIALS ====="):
        i += 1; continue
    m1, m2 = SHAROW.match(s), WROW.match(s)
    if m1:
        r = need.get(m1.group(1))
        if r is None or r[1] != "sha" or r[2] != m1.group(2) or r[3] != m1.group(3): fail("R1", f"sha-only row {m1.group(1)} does not match D1")
        seen[m1.group(1)] = seen.get(m1.group(1), 0) + 1
    elif m2:
        r = need.get(m2.group(1))
        if r is None or r[1] == "sha" or r[2] != m2.group(2) or int(r[3]) != int(m2.group(3)): fail("R1", f"withheld row {m2.group(1)} does not match D1")
        seen[m2.group(1)] = seen.get(m2.group(1), 0) + 1
    else:
        fail("R1", f"unparsed line at package line {i+1}")
        ft = FOLDERTOK.sub(" ", s)
        if DENSE.search(ft) and DNUM.search(ft): flagged.append(("outside", i + 1, sha(s.encode())))
    i += 1
if lines and lines[-1] != "===== END OF MATERIALS =====": fail("R1", "last line is not the end marker")
if dseen != set(dclaims): fail("R1", "not every dispatch full text is present")
for cid in need:
    if seen.get(cid) != 1: fail("R1", f"D1 claim {cid} accounted for {seen.get(cid, 0)} times")
for cid in seen:
    if cid not in need: fail("R1", f"unexpected claim {cid}")

# R2 whole-file scans
for n, s in enumerate(lines, 1):
    for name, rx in (("server path", SERVERROOT), ("IPv4 address", IPV4), ("account", ACCOUNT), ("key", KEY)):
        if rx.search(s): fail("R2", f"{name} at package line {n}")
for f in flagged: fail("R2", f"DenseTNT number line not in the reviewed list: {f[0]} line {f[1]} text-sha {f[2]}")

# R3 request
try:
    rb = (PKG / "request.json").read_bytes(); req = json.loads(rb)
    want = dict(model="gpt-6.3-astra", reasoning=dict(effort="max"), max_output_tokens=100000, background=True, input=text)
    if req != want: fail("R3", "request.json is not the consult.py request for this QUESTION.md")
    if req.get("input", "").encode("utf-8") != q: fail("R3", "request input bytes differ from QUESTION.md")
except Exception as e:
    rb = b""; fail("R3", f"request.json unreadable: {type(e).__name__}")

print("package", PKG, "QUESTION.md", sha(q), len(q), "request.json", sha(rb))
print("excerpt and row accounting:", len(need), "claim rows outside the full texts;", sum(seen.values()), "accounted")
for row in ("R1", "R2", "R3", "X1"):
    print(f"ROW {row}: {'PASS' if not fails[row] else 'FAIL'}")
    for m in fails[row][:40]: print("   ", m)
    if len(fails[row]) > 40: print("    ...", len(fails[row]) - 40, "more")
print("RESULT:", "PASS" if not any(fails.values()) else "FAIL")
