#!/usr/bin/env python3
"""commit_gate.py - reviewer's claims gate (v1, 2026-11-23).

Usage:  python3 commit_gate.py <draft.md> [--allow-typed-time]
Runs on the PC's device shell. T5 root = $T5_ROOT or ~/mnt/task-5.
Writes CLAIMS_<draft name>.txt beside the draft; exit 0 = PASS, 1 = REFUSE.
Fills {{NOW}} (Asia/Taipei, minute) in the draft before checking.
Format of the claims block: see README.md.
"""
import datetime, glob, hashlib, os, re, sys

T5 = os.environ.get("T5_ROOT", os.path.expanduser("~/mnt/task-5"))
WIN = re.compile(r"^(?:D:\\Codex\\2026-10-23\\task-5\\|T5\\)", re.I)
HEX = re.compile(r"\b[0-9a-f]{64}\b")
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|恰好|必须看到|应当看到|预期", re.I)
TYPED_TIME = re.compile(r"(Written|写前读钟|写于|finalised at).*\b\d{1,2}:\d{2}\b")
TAG = re.compile(r"\[C\d+\]")

def local(p):
    p = p.strip().strip("`")
    if WIN.match(p):
        p = WIN.sub("", p).replace("\\", "/")
        return os.path.join(T5, p)
    return p.replace("\\", "/") if not os.path.isabs(p) else p

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def read_lines(p):
    with open(p, "rb") as f:
        return f.read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    draft = sys.argv[1]
    allow_time = "--allow-typed-time" in sys.argv
    text = open(draft, encoding="utf-8").read()
    orig_lines = text.split("\n")
    if "{{NOW}}" in text:
        now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
        text = text.replace("{{NOW}}", now)
        open(draft, "w", encoding="utf-8", newline="").write(text)
    m = re.search(r"```claims\n(.*?)```", text, re.S)
    claims = [l for l in (m.group(1).split("\n") if m else []) if l.strip()]
    prose = text[: m.start()] if m else text
    out, refuse, ok_hex = [], False, set()

    for c in claims:
        parts = [x.strip() for x in c.split("|")]
        cid, kind = parts[0], (parts[1] if len(parts) > 1 else "")
        try:
            if kind in ("line", "ruling", "time"):
                p, n, cond = local(parts[2]), int(parts[3]), parts[4]
                want = re.match(r'contains\s+"(.*)"$', cond).group(1)
                got = read_lines(p)[n - 1]
                res = want in got
                out.append(f"{cid} {kind} {p}:{n} expected contains {want!r} | observed {got.strip()[:160]!r} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "sha":
                p, want = local(parts[2]), parts[3]
                got = sha(p); res = got == want; ok_hex.add(want)
                out.append(f"{cid} sha {p} expected {want} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "count":
                pat, want = local(parts[2]), int(parts[3])
                got = len(glob.glob(pat)); res = got == want
                out.append(f"{cid} count {pat} expected {want} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "output":
                p, rx, ex = local(parts[2]), re.match(r"regex\s+(.*)$", parts[3]).group(1), int(re.match(r"exactly\s+(\d+)$", parts[4]).group(1))
                got = sum(1 for l in read_lines(p) if re.search(rx, l)); res = got == ex
                out.append(f"{cid} output {p} regex {rx!r} expected {ex} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "server":
                res = True
                out.append(f"{cid} server (executor verifies at step 1): {' | '.join(parts[2:])}")
            else:
                res = False
                out.append(f"{cid} UNKNOWN KIND {kind!r}")
        except Exception as e:
            res = False
            out.append(f"{cid} ERROR {type(e).__name__}: {e}")
        refuse |= not res

    flags = []
    for i, l in enumerate(prose.split("\n"), 1):
        tagged = bool(TAG.search(l))
        for h in HEX.findall(l):
            if h in ok_hex:
                continue
            # auto-accept a digest whose file path is on the same line
            paths = re.findall(r"(?:D:\\Codex\\2026-10-23\\task-5\\|T5\\)[^\s`'\"|，。）)]+", l)
            if any(os.path.isfile(local(p)) and sha(local(p)) == h for p in paths):
                continue
            flags.append(f"line {i}: digest {h[:12]}… has no sha claim and no matching path on the line")
        if LINEREF.search(l) and not tagged:
            flags.append(f"line {i}: line reference without claim id: {l.strip()[:120]}")
        if EXPECT.search(l) and not tagged:
            flags.append(f"line {i}: expectation without claim id: {l.strip()[:120]}")
        orig = orig_lines[i - 1] if i - 1 < len(orig_lines) else l
        if TYPED_TIME.search(orig) and "{{NOW}}" not in orig and not allow_time:
            flags.append(f"line {i}: typed time; use {{{{NOW}}}}: {l.strip()[:120]}")
    refuse |= bool(flags)

    res_name = os.path.join(os.path.dirname(os.path.abspath(draft)), "CLAIMS_" + os.path.splitext(os.path.basename(draft))[0] + ".txt")
    lines = [f"commit_gate v1 on {draft}", f"draft sha256 after fill: {sha(draft)}", f"claims: {len(claims)}", *out,
             f"prose flags: {len(flags)}", *flags, "RESULT: " + ("REFUSE" if refuse else "PASS")]
    open(res_name, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    sys.exit(1 if refuse else 0)

if __name__ == "__main__":
    main()
