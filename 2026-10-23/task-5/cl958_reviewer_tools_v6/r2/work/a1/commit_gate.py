#!/usr/bin/env python3
"""commit_gate.py v6 - reviewer's claims gate with scoped value and acceptance checks.

Usage:  python3 commit_gate.py <draft.md> [--expect-sha <64 hex of the local file before fill>] [--allow-typed-time]
Runs on the PC's device shell. T5 root = $T5_ROOT or ~/mnt/task-5. Every path a claim names must
resolve inside T5 and must not look protected; it is checked before anything is opened.
Writes a NEW receipt CLAIMS_<draft>[_n].txt beside the draft each run (earlier receipts are kept);
exit 0 = PASS, 1 = REFUSE. Fills {{NOW}} (UTC+08:00, minute) in the draft first.
Not mechanised: whether every proposition is bound to the right source; implied behaviour claims.
v5: a prose line (outside fenced blocks) that names a code token AND states a quantifier, negation or
rule about it is a code assertion; it needs a C tag (a claim on the code or a stored output) or an
N tag defined as `Nnn | nocode | <reason>` in the claims block. N tags satisfy only this check.
"""
import datetime, glob, hashlib, os, re, sys
from review_rules import Review

T5 = os.path.realpath(os.environ.get("T5_ROOT", os.path.expanduser("~/mnt/task-5")))
WIN = re.compile(r"^(?:D:\\Codex\\2026-10-23\\task-5\\|T5\\)", re.I)
PROTECTED = re.compile(r"(truth|真值|sealed|封存|_sealed|DEV_TRUTH|confirmation)", re.I)
HEX = re.compile(r"\b[0-9a-f]{64}\b")
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|(?<![-\w])only\b(?![.。)）])|恰好|必须看到|应当看到|预期|唯一|仅", re.I)
TYPED_TIME = re.compile(r"(Written|写前读钟|写于|finalised at).*\b\d{1,2}:\d{2}\b")
TAG = re.compile(r"\[(C\d+)\]")
NTAG = re.compile(r"\[(N\d+)\]")
CODE_TOKEN = re.compile(r"`[^`\n]+`|\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b|\b[\w-]+\.(?:py|sh|json|npz|npy|csv|h5)\b|[≤≥<>]\s*\d|\b[A-Za-z]\w*\s*(?:==|=|≤|≥|<|>)\s*[\w(]")
QUANT = re.compile(r"没有|否则|不会|不可能|不产生|不需要|不存在|不含|无(?:删除|替换|候选|动作|输出|窗)|只有|只在|只取|全部|所有|每个|每一|一律|总是|都会|都不|会拒绝|拒收|会列出|会报错|才会|\b(?:always|never|none|every|all|no)\b", re.I)
STATUS = re.compile(r"\bCL\d{3}[a-z]?\b.*\b(running|started|launched|released|finished|completed|has not run|not yet run|stopped|in progress)\b|\bCL\d{3}[a-z]?\b.*(已启动|已放行|在跑|正在跑|未跑|还没跑|已完成|已停|已结束)", re.I)
TIER = re.compile(r"^\s*(?:Tier|级别)\s*([0-3])\b", re.M)
ACTION = re.compile(r"^\s*Action:\s*([a-z-]+)", re.M)
ACTION_TIER = {"none": 0, "read-only": 0, "run": 1, "approve": 1, "release": 2, "launch": 2,
               "truth-read": 3, "seal": 3, "freeze": 3, "delete": 3, "push": 3}
NEEDS_EXEC = {"run", "approve", "release", "launch", "truth-read", "seal", "delete", "push"}
RISKY = re.compile(r"ACCESS_LOG|访问日志|truth|真值|seal|封存|freeze|冻结|\bpush\b|\bssh\b|10\.4\.\d+\.\d+|launch|daemon|train_entry|resume|续跑|批准|放行|approve", re.I)

class Refuse(Exception):
    pass

def local(p):
    p = p.strip().strip("`")
    if WIN.match(p):
        p = os.path.join(T5, WIN.sub("", p).replace("\\", "/"))
    elif not os.path.isabs(p):
        p = os.path.join(T5, p.replace("\\", "/"))
    rp = os.path.realpath(p)
    if not (rp == T5 or rp.startswith(T5 + os.sep)):
        raise Refuse(f"path outside T5 refused before reading: {p}")
    if PROTECTED.search(os.path.relpath(rp, T5)):
        raise Refuse(f"protected-looking path refused before reading: {p}")
    return rp

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def read_lines(p):
    with open(p, "rb") as f:
        return f.read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")

def fields(line):
    return [x.replace("\\|", "|").strip() for x in re.split(r"(?<!\\)\|", line)]

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    draft = sys.argv[1]
    allow_time = "--allow-typed-time" in sys.argv
    if "--expect-sha" in sys.argv:
        want = sys.argv[sys.argv.index("--expect-sha") + 1]
        got0 = sha(draft)
        if got0 != want:
            print(f"STOP: the file on disk ({got0}) is not the draft you committed ({want}); stale commit? nothing checked")
            sys.exit(2)
    text = open(draft, encoding="utf-8").read()
    side = draft + ".nowfill"
    filled = {}
    if os.path.exists(side):
        for row in open(side, encoding="utf-8").read().splitlines():
            k, v = row.split("\t", 1); filled[int(k)] = v
    if "{{NOW}}" in text:
        now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
        for i, l in enumerate(text.split("\n"), 1):
            if "{{NOW}}" in l:
                filled[i] = l.replace("{{NOW}}", now)
        text = text.replace("{{NOW}}", now)
        open(draft, "w", encoding="utf-8", newline="").write(text)
        open(side, "w", encoding="utf-8").write("\n".join(f"{k}\t{v}" for k, v in sorted(filled.items())))
    blocks = list(re.finditer(r"```claims\n(.*?)```", text, re.S))
    flags, out, ok_hex, defined, exec_claims, deferred = [], [], {}, set(), 0, 0
    if not blocks:
        flags.append("no claims block")
        prose = text
        claims = []
    else:
        m = blocks[-1]
        prose = text[: m.start()]
        if text[m.end():].strip():
            flags.append("text after the last claims block")
        claims = [l for l in m.group(1).split("\n") if l.strip()]

    action = ACTION.search(prose)
    review = Review(os.path.basename(draft), prose, action.group(1) if action else "", local, read_lines)
    for c in claims:
        parts = fields(c)
        cid, kind = parts[0], (parts[1] if len(parts) > 1 else "")
        if cid in defined:
            flags.append(f"duplicate claim id {cid}")
        defined.add(cid)
        res = False
        try:
            extension = review.claim(parts) if len(parts) >= 2 else None
            if extension is not None:
                out.append(extension)
                res = True
            elif kind in ("line", "ruling", "time"):
                p, n = local(parts[2]), int(parts[3])
                want = re.match(r'contains\s+"(.*)"$', parts[4]).group(1)
                got = read_lines(p)[n - 1]
                res = want in got
                if res and kind == "ruling" and review.m1 and n > 0:
                    review.quotes[cid] = got
                out.append(f"{cid} {kind} {p}:{n} expected contains {want!r} | observed {got.strip()[:160]!r} | {'MATCH' if res else 'NO MATCH'}")
            elif kind in ("sha", "exec"):
                p, want = local(parts[2]), parts[3]
                got = sha(p); res = got == want
                ok_hex.setdefault(want, set()).add(cid)
                if kind == "exec":
                    exec_claims += 1
                out.append(f"{cid} {kind} {p} expected {want} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "count":
                pat, want = local(parts[2]), int(parts[3])
                matches = glob.glob(pat)
                for mp in matches:
                    local(mp)  # every expanded match must itself be inside T5 and not protected
                got = len(matches); res = got == want
                out.append(f"{cid} count {pat} expected {want} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "output":
                p = local(parts[2])
                rx = re.match(r"regex\s+(.*)$", parts[3]).group(1)
                ex = int(re.match(r"exactly\s+(\d+)$", parts[4]).group(1))
                got = sum(1 for l in read_lines(p) if re.search(rx, l)); res = got == ex
                out.append(f"{cid} output {p} regex {rx!r} expected {ex} | observed {got} | {'MATCH' if res else 'NO MATCH'}")
            elif kind == "nocode":
                res = len(parts) > 2 and bool(parts[2])
                out.append(f"{cid} NOCODE disposition (reviewer's statement that the tagged line asserts nothing about code): {parts[2] if len(parts) > 2 else '(no reason)'}")
            elif kind == "server":
                res = True; deferred += 1
                out.append(f"{cid} DEFERRED to executor step 1 (not checked here): {' | '.join(parts[2:])}")
            else:
                out.append(f"{cid} UNKNOWN KIND {kind!r}")
        except Refuse as e:
            out.append(f"{cid} REFUSED {e}")
        except Exception as e:
            out.append(f"{cid} ERROR {type(e).__name__}: {e}")
        if not res:
            flags.append(f"claim {cid} failed")
        elif len(parts) >= 2:
            review.claims[cid] = parts

    warnings = sorted(set(m.group(0) for m in RISKY.finditer(prose)))
    tm, am = TIER.search(prose), ACTION.search(prose)
    if not tm:
        flags.append("no tier line (Tier N / 级别 N)")
    if not am or am.group(1) not in ACTION_TIER:
        flags.append("no valid Action line (none | read-only | run | approve | release | launch | truth-read | seal | freeze | delete | push)")
    if tm and am and am.group(1) in ACTION_TIER:
        tier, act = int(tm.group(1)), am.group(1)
        if tier < ACTION_TIER[act]:
            flags.append(f"tier {tier} below minimum {ACTION_TIER[act]} for action {act!r}")
        if act in NEEDS_EXEC and exec_claims == 0:
            flags.append(f"action {act!r} without an exec claim naming the script that will run")

    fence = False
    for i, line in enumerate(prose.split("\n"), 1):
      if line.lstrip().startswith("```"):
          fence = not fence  # fenced lines keep every v4 check; only the v5 code-assertion check skips them
      if TYPED_TIME.search(line) and filled.get(i) != line and not allow_time:
          flags.append(f"line {i}: typed time; use {{{{NOW}}}}: {line.strip()[:120]}")
      for l in [s for s in re.split(r"(?<=[.。;；!?！？])\s+", line) if s.strip()]:
        tags = set(TAG.findall(l))
        ntags = set(NTAG.findall(l))
        for t in (tags | ntags) - defined:
            flags.append(f"line {i}: tag [{t}] has no claim")
        for h in HEX.findall(l):
            if tags & ok_hex.get(h, set()):
                continue
            accepted = False
            for p in re.findall(r"(?:D:\\Codex\\2026-10-23\\task-5\\|T5\\)[^\s`'\"|，。）)]+", l):
                try:
                    lp = local(p)
                    if os.path.isfile(lp) and sha(lp) == h:
                        accepted = True
                except Refuse as e:
                    flags.append(f"line {i}: {e}")
            if not accepted:
                flags.append(f"line {i}: digest {h[:12]}… not bound (needs a tagged sha/exec claim or its own path on the line)")
        if LINEREF.search(l) and not tags:
            flags.append(f"line {i}: line reference without claim tag: {l.strip()[:120]}")
        if STATUS.search(l) and not tags:
            flags.append(f"line {i}: status of another line without claim tag (bind it to that line's latest file): {l.strip()[:120]}")
        if EXPECT.search(l) and not tags:
            flags.append(f"line {i}: expectation without claim tag: {l.strip()[:120]}")
        code_ntags = {t for t in ntags if t not in review.claims or review.claims[t][1] != "nonacceptance"}
        if not fence and CODE_TOKEN.search(l) and QUANT.search(l) and not tags and not code_ntags:
            flags.append(f"line {i}: code assertion without claim (tag a claim on the code or a stored output, or an Nnn nocode disposition): {l.strip()[:120]}")

    flags.extend(review.finish(prose, EXPECT))
    base = os.path.join(os.path.dirname(os.path.abspath(draft)), "CLAIMS_" + os.path.splitext(os.path.basename(draft))[0])
    res_name, n = base + ".txt", 1
    while os.path.exists(res_name):
        n += 1; res_name = f"{base}_{n}.txt"
    verdict = "REFUSE" if flags else "PASS"
    lines = [f"commit_gate v6 on {draft}", f"draft sha256 after fill: {sha(draft)}", f"claims: {len(claims)} (deferred to executor: {deferred})",
             *out, f"warnings for the reviewer (risky words mentioned; not refusals): {warnings}",
             f"flags: {len(flags)}", *flags, f"RESULT: {verdict}"]
    open(res_name, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines)); print(f"receipt: {res_name}")
    sys.exit(1 if flags else 0)

if __name__ == "__main__":
    main()
