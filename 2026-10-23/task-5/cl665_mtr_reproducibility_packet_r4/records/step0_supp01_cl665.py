#!/usr/bin/env python3
"""CL665 supplement 01, executor step 0. Read-only; every file is named here, no folder is listed.

usage: step0_supp01_cl665.py <T5 root> <out.txt>
Checks: the supplement's digest and its receipt; its 13 claims (values copied from its claims block); and prints the full
unified diff between send_packet_cl665.py and send_packet_cl665_r2.py, with the list of changed line numbers of r2.
Every row prints observed and expected. Exit 1 on a difference. Refuses to overwrite <out.txt>.
"""
import difflib, hashlib, os, re, sys

K = "cl665_mtr_reproducibility_packet_r4/"
SUPP = (K + "SUPPLEMENT_01_TO_DISPATCH_CL665.md", "67c257dfcc81568edbe1603c6bbb3d4fb40d6e681d950d986855406b51411d6e",
        K + "CLAIMS_SUPPLEMENT_01_TO_DISPATCH_CL665.txt")
R2 = K + "send_packet_cl665_r2.py"
R1 = K + "send_packet_cl665.py"
REH = K + "records/rehearse_send_check_cl665_r2_out.txt"
SHA = [("C01", R2, "a8c56803677dca721c8ff3bb2183384ab29a11593de3351c7432f42e31200674"),
       ("C02", K + "DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.md", "29a93e7c4970f360e97016057ecf5cd34d438f6541ad94aaaab08513c51b7d25"),
       ("original script, unchanged", R1, "7dd95eb47fd2697d888c0dd1a0649f1263bbc3559931992bbbff7fd65980419a")]
LINE = [("C03", R2, 38, "MAX_TOKENS = 64000"), ("C04", R2, 39, "CAP_USD = 4.0"),
        ("C05", R2, 35, 'PIN = "a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf"'),
        ("C06", R2, 74, 'assert verdicts == ["VERDICT: CLEAN"]'),
        ("C09", "cl252_external_view_round14/response_fable52/run1_32k_max_tokens/META.json", 3, '"stop_reason": "max_tokens"'),
        ("C10", "cl252_external_view_round14/response_fable52/run1_32k_max_tokens/META.json", 15, '"thinking_tokens": 32000'),
        ("C11", "cl252_external_view_round14/response_fable52/META.json", 13, '"output_tokens": 39779'),
        ("C12", "cl252_external_view_round14/response_fable52/META.json", 23, '"max_tokens": 64000'),
        ("C13", "cl638_feasibility_survey_fable/SEND_CL638_FABLE_r2.py", 22, 'MAX_TOKENS = "claude-fable-5-2", 64000')]
REGEX = [("C07", REH, r"keys=\['max_tokens', 'messages', 'model'\]", 1),
         ("C08", REH, r"reserve_usd=\(154456\+8192\)\*8e-06\+64000\*4e-05=3\.8612 cap_usd=4\.0", 1)]

t5, out = sys.argv[1:3]
P = lambda rel: os.path.join(t5, *rel.split("/"))
sha = lambda rel: hashlib.sha256(open(P(rel), "rb").read()).hexdigest()
text = lambda rel: open(P(rel), "rb").read().decode("utf-8", "replace").replace("\r\n", "\n")
buf, bad = [], 0


def row(name, observed, expected):
    global bad
    ok = observed == expected
    bad += not ok
    buf.append(f"{'OK  ' if ok else 'DIFF'} {name}: observed {observed!r} expected {expected!r}")


row("supplement sha256", sha(SUPP[0]), SUPP[1])
c = text(SUPP[2]).rstrip("\n").split("\n")
row("supplement receipt last line", c[-1], "RESULT: PASS")
row("supplement receipt recorded digest", [l.split(": ", 1)[1] for l in c if l.startswith("draft sha256 after fill: ")], [SUPP[1]])
row("supplement receipt claim lines not MATCH", [l[:12] for l in c if re.match(r"C\d+ ", l) and not l.endswith("| MATCH")], [])
row("supplement receipt claim lines count", sum(1 for l in c if re.match(r"C\d+ ", l)), 13)
for cid, rel, digest in SHA:
    row(f"{cid} sha256 {rel}", sha(rel), digest)
for cid, rel, n, needle in LINE:
    L = text(rel).split("\n")
    row(f"{cid} {rel}:{n} contains {needle!r}", needle in L[n - 1], True)
for cid, rel, rx, count in REGEX:
    row(f"{cid} {rel} regex {rx!r} count", len(re.findall(rx, text(rel), re.M)), count)
a, b = text(R1).split("\n"), text(R2).split("\n")
buf.append("---- unified diff, send_packet_cl665.py -> send_packet_cl665_r2.py (no context lines) ----")
d = list(difflib.unified_diff(a, b, "send_packet_cl665.py", "send_packet_cl665_r2.py", n=0, lineterm=""))
buf.extend(d)
buf.append(f"---- lines: original {len(a)} r2 {len(b)}; removed {sum(1 for x in d if x.startswith('-') and not x.startswith('---'))} added {sum(1 for x in d if x.startswith('+') and not x.startswith('+++'))}")
buf.append(f"STEP0_SUPP01 rows_different={bad}")
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(buf) + "\n")
sys.stdout.buffer.write(("\n".join(buf) + "\n").encode("utf-8"))
sys.exit(1 if bad else 0)
