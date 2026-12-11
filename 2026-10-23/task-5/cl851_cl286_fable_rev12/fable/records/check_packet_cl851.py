"""CL851 pre-send review probes. Reads only the packet r3 and appendix A (dispatch access list).
Prints digests, then for each helper the appendix code calls on a write/capacity/ack path, whether its
definition appears in the appendix. Read-only. Usage: python -I check_packet_cl851.py <cl851 dir>"""
import hashlib
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(sys.argv[1])
pk = (D / "PACKET_CL851_REV12_CAPACITY_r3.md").read_bytes()
ap = (D / "APPENDIX_A_CL851.md").read_bytes()
res = []


def check(label, obs, exp):
    res.append(obs == exp)
    print(f"{'OK  ' if obs == exp else 'DIFF'} {label} | observed {obs!r} | expected {exp!r}")


check("packet sha", hashlib.sha256(pk).hexdigest(), "88404070cef6f8d8f2a09458994c19281eb555069d8c8b3719f3b1549e32c75c")
check("appendix sha", hashlib.sha256(ap).hexdigest(), "9e78c936100dc4cd3c07f7e79d9208a07dccf97b0358acdf9cd13001fd477a6f")
a = ap.decode("utf-8")
p = pk.decode("utf-8")
called = ["write_json", "Access", "persist_raw_gains", "cross_transaction", "save_new", "no_role_attempt",
          "validate_ack", "recover_role_result", "verify_products", "optional_record", "load", "startup_lock",
          "reconcile_launch", "starter_present", "FileJournal", "AcknowledgementTimeout"]
for name in called:
    used = len(re.findall(r"\b" + name + r"\b", a))
    defined = bool(re.search(r"^\s*\d+\s+(def|class)\s+" + name + r"\b", a, re.M))
    print(f"PROBE {name}: uses {used}, definition in appendix {defined}")
check("cfg free_bytes value given (packet or appendix)", bool(re.search(r"free_bytes['\"]?\]?\s*[:=]\s*\d", a + p)), True)
check("main flow after line 1062 shown", bool(re.search(r"^\s*106[3-9]\s", a, re.M)), True)
check("two capacity lines both named in packet (run dir and DATA)", "DATA" in p, True)
check("size of B / payload scale given", bool(re.search(r"(MB|GB|KB|字节数|bytes)", p)), True)
print(f"SUMMARY checks {len(res)} ok {sum(res)}")
