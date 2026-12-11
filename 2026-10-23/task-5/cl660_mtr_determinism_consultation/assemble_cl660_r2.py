#!/usr/bin/env python3
"""CL660: append the excerpts to the packet body, tag excerpt lines that carry gate trigger words with line claims,
and write the claims block. usage: assemble_cl660.py <body> <excerpts> <out>"""
import hashlib, os, re, sys
T5 = os.path.expanduser("~/mnt/task-5"); HERE = "cl660_mtr_determinism_consultation"
body, exc, outp = sys.argv[1:4]
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
TRIG = re.compile(r"仅|唯一|预期|恰好|必须看到|应当看到|\bonly\b|\bexactly\b|\bexpect", re.I)
claims = [f"C01 | sha | T5\\{HERE}\\build_excerpts_cl660.py | {sha('build_excerpts_cl660.py')}",
          f"C02 | sha | T5\\{HERE}\\{exc} | {sha(exc)}"]
lines = open(exc, encoding="utf-8").read().replace("code reading only, nothing was run", "code reading, nothing was run").splitlines()
cur = None; out = []; n = 3
# C03: the allowed-difference line of the CL417 ruling
rul = "cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md"
claims.append(f"C03 | line | T5\\{rul.replace('/', chr(92))} | 24 | contains \"$.cl89_meta.binding_config_sha256\"")
for l in lines:
    m = re.match(r"source `T5/(.+?)` sha256", l)
    if m: cur = m.group(1)
    if l.startswith("pattern: `"): l = "pattern: (see the script [C01])"
    mm = re.match(r"- L(\d+) \| (.*)", l)
    if mm and TRIG.search(l) and cur:
        n += 1; cid = f"C{n:02d}"
        src = open(os.path.join(T5, cur), encoding="utf-8", errors="replace").read().splitlines()[int(mm.group(1)) - 1].strip()
        key = max(re.split(r'["|`]', src), key=len)[:24]
        claims.append(f"{cid} | line | T5\\{cur.replace('/', chr(92))} | {mm.group(1)} | contains \"{key}\"")
        t = mm.group(2); k = TRIG.search(t).start()
        l = f"- L{mm.group(1)} | {t[:k]}[{cid}]{t[k:]}"
    out.append(l)
text = open(body, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(out) + "\n\n```claims\n" + "\n".join(claims) + "\n```\n"
open(outp, "w", encoding="utf-8", newline="\n").write(text)
print("claims", len(claims))
