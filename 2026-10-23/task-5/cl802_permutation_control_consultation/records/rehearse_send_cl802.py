#!/usr/bin/env python3
"""CL802 rehearsal of send_packet_cl802.py on COPIES in records/rehearsal_01 (must not exist). No network, no real key.
Cases follow ACCEPTANCE_PLAN_CL802.md. usage: python -I -B rehearse_send_cl802.py"""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(errors="backslashreplace")
HERE = Path("D:/Codex/2026-10-23/task-5/cl802_permutation_control_consultation")
REC = HERE / "records"
ROOT = REC / "rehearsal_01"
SCRIPT_SHA = "e169dc58ed4e24912af1f0006f60861c52ac65b4c63a52fbc35ac7ac73238de1"
PACKET_SHA = "de0a21f1a8e62af2e1db9b339b14c0cf83156a81c12da7f100d883053ee4e0ae"
FAKE_KEY = "fake-key-for-rehearsal-0000"
PY = sys.executable
results = []


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(name, observed, expected):
    ok = observed == expected
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}\n  observed={observed!r}\n  expected={expected!r}")


def case(name, packet=None, review=None, extra=()):
    d = ROOT / name
    d.mkdir(parents=True)
    shutil.copyfile(HERE / "send_packet_cl802.py", d / "send_packet_cl802.py")
    (d / "PACKET_CL802_r4.md").write_bytes(packet if packet is not None else (HERE / "PACKET_CL802_r4.md").read_bytes())
    if review is not False:
        (d / "PRE_SEND_REVIEW_CL802.md").write_bytes(review if review is not None else (HERE / "PRE_SEND_REVIEW_CL802.md").read_bytes())
    for f in extra:
        (d / f).write_text("earlier send\n", encoding="utf-8")
    check(f"{name}: copy of send script sha256", sha(d / "send_packet_cl802.py"), SCRIPT_SHA)
    return d


def run(args, cwd):
    p = subprocess.run([PY, "-I", "-B", *map(str, args)], cwd=cwd, capture_output=True, text=True, errors="backslashreplace")
    print(f"  rc={p.returncode} stdout={p.stdout.strip()[-300:]!r} stderr_tail={p.stderr.strip()[-300:]!r}")
    return p


ROOT.mkdir()
real_packet = (HERE / "PACKET_CL802_r4.md").read_bytes()
real_review = (HERE / "PRE_SEND_REVIEW_CL802.md").read_bytes()
check("real packet sha256", hashlib.sha256(real_packet).hexdigest(), PACKET_SHA)
check("real send script sha256", sha(HERE / "send_packet_cl802.py"), SCRIPT_SHA)

# P1/P2/P3 pass case: real packet and real review, check mode
d = case("R0_check_pass")
p = run([d / "send_packet_cl802.py", "check"], d)
check("R0 rc / CHECK_OK", (p.returncode, "CHECK_OK nothing sent" in p.stdout), (0, True))

# P1 fail: one byte of the packet changed
d = case("R1_packet_byte", packet=real_packet[:-1] + bytes([real_packet[-1] ^ 1]))
p = run([d / "send_packet_cl802.py", "check"], d)
check("R1 refused on digest", (p.returncode != 0, "packet digest differs" in p.stderr), (True, True))

# P2 fail cases: review missing / REVISE / two verdict lines
d = case("R2a_review_missing", review=False)
p = run([d / "send_packet_cl802.py", "check"], d)
check("R2a refused, review missing", (p.returncode != 0, "FileNotFoundError" in p.stderr), (True, True))
d = case("R2b_revise", review=real_review.replace(b"VERDICT: CLEAN", b"VERDICT: REVISE"))
p = run([d / "send_packet_cl802.py", "check"], d)
check("R2b refused, REVISE", (p.returncode != 0, "VERDICT: REVISE" in p.stderr), (True, True))
d = case("R2c_two_verdicts", review=real_review + b"\nVERDICT: CLEAN\n")
p = run([d / "send_packet_cl802.py", "check"], d)
check("R2c refused, two verdict lines", (p.returncode != 0, "pre-send review verdict is" in p.stderr), (True, True))

# P3 fail cases: an earlier output exists
for name, f in (("R3a_reserved_exists", "fable.reserved"), ("R3b_md_exists", "fable_response.md")):
    d = case(name, extra=(f,))
    p = run([d / "send_packet_cl802.py", "check"], d)
    check(f"{name} refused", (p.returncode != 0, "an output of an earlier send exists" in p.stderr), (True, True))

# P4 + unlisted P5/P6: mocked send
d = case("R4_mock_send")
p = run([REC / "mock_send_cl802.py", d / "send_packet_cl802.py"], d)
check("R4 mock send rc", p.returncode, 0)
outs = ["fable.reserved", "fable_response.json", "fable_response.md"]
check("R4 three outputs exist", [(d / f).exists() for f in outs], [True, True, True])
v = run([REC / "verify_saved_cl802.py", d], d)
check("R4 verify_saved passes", v.returncode, 0)
cap = json.loads((d / "captured_request.json").read_text(encoding="utf-8"))
body = cap["body"]
check("R4 url / method", (cap["url"], cap["method"]), ("https://api.anthropic.com/v1/messages", "POST"))
check("R4 body keys (no tools, no system, no thinking)", sorted(body), ["max_tokens", "messages", "model", "output_config"])
check("R4 model / max_tokens / effort", (body["model"], body["max_tokens"], body["output_config"]), ("claude-fable-5-2", 64000, {"effort": "high"}))
check("R4 one user message", [(m["role"], type(m["content"]).__name__) for m in body["messages"]], [("user", "str")])
check("R4 message bytes == reviewed packet bytes", hashlib.sha256(body["messages"][0]["content"].encode("utf-8")).hexdigest(), PACKET_SHA)
check("R4 headers", (cap["headers"].get("x-api-key"), cap["headers"].get("anthropic-version")), (FAKE_KEY, "2023-06-01"))
check("R4 key absent from stdout/stderr", FAKE_KEY in (p.stdout + p.stderr), False)
reserve = (len(real_packet) + 8192) * 8e-6 + 64000 * 40e-6
check("R4 fable.reserved content", (d / "fable.reserved").read_text(), str(reserve))

# P3 on a real send dir: second send refused, outputs unchanged
before = [sha(d / f) for f in outs]
p = run([REC / "mock_send_cl802.py", d / "send_packet_cl802.py"], d)
check("R4b second send refused", (p.returncode != 0, "an output of an earlier send exists" in p.stderr), (True, True))
check("R4b outputs unchanged", [sha(d / f) for f in outs], before)

# P4 fail: saved md one character changed
d5 = ROOT / "R5_md_altered"
d5.mkdir()
shutil.copyfile(d / "fable_response.json", d5 / "fable_response.json")
md = (d / "fable_response.md").read_bytes()
(d5 / "fable_response.md").write_bytes(md[:-1] + b"X")
v = run([REC / "verify_saved_cl802.py", d5], d5)
check("R5 verify_saved fails on altered md", v.returncode, 1)

check("real send script unchanged after rehearsal", sha(HERE / "send_packet_cl802.py"), SCRIPT_SHA)
check("no output in the real folder", [(HERE / f).exists() for f in outs], [False, False, False])
print(f"TALLY {sum(ok for _, ok in results)} pass / {len(results)} items; failures: {[n for n, ok in results if not ok]}")
