#!/usr/bin/env python3
"""CL665 executor: step 0 and digest records. Read-only. Every file is named in this script; no folder is listed.

usage: digests_cl665.py step0 <T5 root> <out.txt>     receipts beside the dispatch and the packet + the dispatch's 17 claims
       digests_cl665.py list <T5 root> <out.txt> <name> [<name> ...]   sha256 of the named files of the task folder
Every row prints observed and expected. Exit 1 on a difference. Refuses to overwrite <out.txt>.
"""
import hashlib, os, re, sys

TASK = "cl665_mtr_reproducibility_packet_r4"
DISPATCH = (TASK + "/DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.md", "29a93e7c4970f360e97016057ecf5cd34d438f6541ad94aaaab08513c51b7d25",
            TASK + "/CLAIMS_DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.txt")
PACKET = (TASK + "/PACKET_CL665_MTR_REPRODUCIBILITY_r4.md", "a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf",
          TASK + "/CLAIMS_PACKET_CL665_MTR_REPRODUCIBILITY_r4.txt")
SEND = TASK + "/send_packet_cl665.py"
REH = TASK + "/records/rehearse_send_check_cl665_out.txt"
SHA = [  # the dispatch's sha and exec claims, values copied from its claims block
    ("C01", PACKET[0], PACKET[1]),
    ("C02", SEND, "7dd95eb47fd2697d888c0dd1a0649f1263bbc3559931992bbbff7fd65980419a"),
    ("C07", "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md", "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"),
    ("C08", PACKET[2], "538a0c0d94535557b3a2441478e7415683a5a43d3f8bc18254cf55f31bc1d19e"),
    ("C09", TASK + "/EXCERPTS_CL665_run2.md", "b67f5598fa7a0016c5b1618f4cdd7681929eadda1c3c53bf9053e2bdfeffc225"),
    ("C10", TASK + "/build_excerpts_cl665.py", "c7f2f47bedab63b7f6fa47d126be4bb66319d95c7c7a7628206dfb885114c048"),
    ("C11", TASK + "/assemble_cl665.py", "c4be68a1a1dea3deb48964f16e83d8886a4e52b713d13e262b5da2662294d69a"),
    ("C12", "cl660_mtr_determinism_consultation/DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md", "1d63373cf3b101fae9685702af406d39d7d45d7b312dff398eba4db0baa5dee9"),
    ("C15", "cl637_reviewer_tools_v4/scan_session.py", "9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03"),
]
LINE = [
    ("C03", SEND, 68, 'assert verdicts == ["VERDICT: CLEAN"]'),
    ("C04", SEND, 33, "CAP_USD = 4.0"),
    ("C05", SEND, 32, "MAX_TOKENS = 32000"),
    ("C06", SEND, 29, 'PIN = "a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf"'),
]
REGEX = [
    ("C13", REH, r"reserve_usd=\(154456\+8192\)\*8e-06\+32000\*4e-05=2\.5812 cap_usd=4\.0", 1),
    ("C14", REH, r"keys=\['max_tokens', 'messages', 'model'\]", 1),
    ("C16", PACKET[0], r"^C(3[5-9]|4[0-6]) [|] line [|] ", 12),
    ("C17", PACKET[0], r"^- .*\[C(3[5-9]|4[0-6])\]", 12),
]

mode, t5, out = sys.argv[1:4]
P = lambda rel: os.path.join(t5, *rel.split("/"))
sha = lambda rel: hashlib.sha256(open(P(rel), "rb").read()).hexdigest()
text = lambda rel: open(P(rel), "rb").read().decode("utf-8", "replace").replace("\r\n", "\n")
buf, bad = [], 0


def row(name, observed, expected):
    global bad
    ok = observed == expected
    bad += not ok
    buf.append(f"{'OK  ' if ok else 'DIFF'} {name}: observed {observed!r} expected {expected!r}")


if mode == "step0":
    for what, (doc, digest, claims) in (("dispatch", DISPATCH), ("packet", PACKET)):
        row(f"{what} sha256", sha(doc), digest)
        c = text(claims).rstrip("\n").split("\n")
        row(f"{what} receipt last line", c[-1], "RESULT: PASS")
        row(f"{what} receipt recorded digest", [l.split(": ", 1)[1] for l in c if l.startswith("draft sha256 after fill: ")], [digest])
        row(f"{what} receipt lines not MATCH among the claim lines", [l[:12] for l in c if re.match(r"C\d+ ", l) and not l.endswith("| MATCH")], [])
    for cid, rel, digest in SHA:
        row(f"{cid} sha256 {rel}", sha(rel), digest)
    for cid, rel, n, needle in LINE:
        L = text(rel).split("\n")
        row(f"{cid} {rel}:{n} contains {needle!r}", needle in L[n - 1], True)
    for cid, rel, rx, count in REGEX:
        row(f"{cid} {rel} regex {rx!r} count", len(re.findall(rx, text(rel), re.M)), count)
else:
    assert mode == "list"
    for name in sys.argv[4:]:
        rel = TASK + "/" + name
        buf.append(f"{sha(rel)}  {os.path.getsize(P(rel))}  {name}" if os.path.isfile(P(rel)) else f"ABSENT  {name}")
buf.append(f"{mode.upper()} rows_different={bad}")
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(buf) + "\n")
sys.stdout.buffer.write(("\n".join(buf) + "\n").encode("utf-8"))
sys.exit(1 if bad else 0)
