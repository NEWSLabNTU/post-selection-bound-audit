#!/usr/bin/env python3
"""CL665: build the packet = body + excerpts + claims block.

- lints every body line with the sentence rules of commit_gate.py v4 and stops on a hit (the writer fixes the body);
- for every excerpt or scan line of section 8 whose text trips one of those rules, puts a mark [Cnn] at the start of the
  tripping sentence and adds a `line` claim that binds the mark to the source line (so the mark is checked against the file);
- refuses a header-style typed time anywhere, and a 64-hex digest in an excerpt;
- writes the claims block last. Refuses to overwrite the output.
usage: assemble_cl665.py <body.md> <excerpts.md> <out.md>      (run inside the task folder)
"""
import hashlib, os, re, sys

T5 = os.path.realpath(os.environ.get("T5_ROOT", os.path.expanduser("~/mnt/task-5")))
HERE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
UT = "cl649_three_model_tech_survey/repos/UniTraj/unitraj/"
# the rules below are copied from T5/cl637_reviewer_tools_v4/commit_gate.py (v4)
HEX = re.compile(r"\b[0-9a-f]{64}\b")
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|(?<![-\w])only\b(?![.。)）])|恰好|必须看到|应当看到|预期|唯一|仅", re.I)
TYPED_TIME = re.compile(r"(Written|写前读钟|写于|finalised at).*\b\d{1,2}:\d{2}\b")
STATUS = re.compile(r"\bCL\d{3}[a-z]?\b.*\b(running|started|launched|released|finished|completed|has not run|not yet run|stopped|in progress)\b|\bCL\d{3}[a-z]?\b.*(已启动|已放行|在跑|正在跑|未跑|还没跑|已完成|已停|已结束)", re.I)
TAG = re.compile(r"\[(C\d+)\]")
SPLIT = re.compile(r"((?<=[.。;；!?！？])\s+)")


def trips(s):
    return bool(LINEREF.search(s) or STATUS.search(s) or EXPECT.search(s))


def read_lines(p):
    return open(p, "rb").read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")


sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
body_p, exc_p, out_p = sys.argv[1:4]
body = open(body_p, encoding="utf-8").read()
mb = re.search(r"\n```bodyclaims\n(.*?)```\s*$", body, re.S)
assert mb, "body has no bodyclaims block"
body_claims = [c for c in mb.group(1).split("\n") if c.strip()]
body = body[: mb.start()].rstrip("\n")
exc = open(exc_p, encoding="utf-8").read().rstrip("\n").split("\n")

problems = []
for i, line in enumerate(body.split("\n"), 1):
    if HEX.search(line):
        problems.append(f"body line {i}: 64-hex digest")
    if TYPED_TIME.search(line):
        problems.append(f"body line {i}: typed time")
    for s in [x for x in re.split(r"(?<=[.。;；!?！？])\s+", line) if x.strip()]:
        if trips(s) and not TAG.findall(s):
            problems.append(f"body line {i}: untagged sentence trips a gate rule: {s.strip()[:100]}")

builder = "build_excerpts_cl665.py"
claims = [f"C01 | sha | T5\\{HERE}\\{builder} | {sha(builder)}",
          f"C02 | sha | T5\\{HERE}\\{os.path.basename(exc_p)} | {sha(exc_p)}"]
claims += [c.replace("{EXC}", f"T5\\{HERE}\\{os.path.basename(exc_p)}") for c in body_claims]
ids = [int(c.split("|")[0].strip()[1:]) for c in claims]
assert ids == list(range(1, len(ids) + 1)), "body claim ids must run C01, C02, ... without gaps"
used = set(TAG.findall(body))
assert used == {f"C{i:02d}" for i in ids}, ("body marks and body claims differ", sorted(used ^ {f"C{i:02d}" for i in ids}))
n = len(ids)
cur = None
out = []
tagged = 0
for l in exc:
    m = re.match(r"source `T5/(.+?)` sha256", l)
    if m:
        cur = m.group(1)
    if l.startswith("**M"):
        cur = None
    if HEX.search(l):
        problems.append(f"excerpt line carries a 64-hex digest: {l[:80]}")
    if TYPED_TIME.search(l):
        problems.append(f"excerpt line carries a header-style typed time: {l[:80]}")
    if TAG.search(l):
        problems.append(f"excerpt line already carries a mark of its own file: {l[:80]}")
    m1 = re.match(r"(- L(\d+) \| )(.*)$", l)
    m2 = re.match(r"(- (models/mtr/\S+) L(\d+) \| )(.*)$", l)
    if m1 and cur:
        prefix, num, text, rel = m1.group(1), int(m1.group(2)), m1.group(3), cur
    elif m2:
        prefix, num, text, rel = m2.group(1), int(m2.group(3)), m2.group(4), UT + m2.group(2)
    else:
        if trips(l):
            problems.append(f"summary line trips a gate rule and cannot be bound to a source line: {l[:100]}")
        out.append(l)
        continue
    parts = SPLIT.split(text)
    # the gate sees the prefix as part of the first sentence
    hit = [k for k in range(0, len(parts), 2) if parts[k].strip() and trips((prefix if k == 0 else "") + parts[k])]
    if hit:
        n += 1
        cid = f"C{n:02d}"
        src = read_lines(os.path.join(T5, rel))[num - 1]
        key = max((x.strip() for x in re.split(r'["|`\\]', src)), key=len)[:28].strip()
        assert key and key in src, (rel, num)
        claims.append(f"{cid} | line | T5\\{rel.replace('/', chr(92))} | {num} | contains \"{key}\"")
        for k in hit:
            parts[k] = f"[{cid}]" + parts[k]
        tagged += 1
        l = prefix + "".join(parts)
    out.append(l)

if problems:
    print("\n".join(problems))
    sys.exit(f"STOP: {len(problems)} problem(s); nothing written")
text = body + "\n" + "\n".join(out) + "\n\n```claims\n" + "\n".join(claims) + "\n```\n"
with open(out_p, "x", encoding="utf-8", newline="\n") as f:
    f.write(text)
print(f"claims={len(claims)} tagged_excerpt_lines={tagged} out_bytes={len(text.encode())} out_sha256_before_fill={sha(out_p)}")
