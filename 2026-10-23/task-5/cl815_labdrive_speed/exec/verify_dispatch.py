from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path


EXEC = Path(__file__).resolve().parent
T5 = EXEC.parent.parent
DISPATCH_SHA = "9bccda88208246ac1639d95388741b15598ce88b4e55ff71d531383a6cb6cabe"
DISPATCH = EXEC.parent / "DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md"
RECEIPT = EXEC.parent / "CLAIMS_DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.txt"


def check(name, observed, expected):
    print(f"{name} expected={expected!r} observed={observed!r} match={observed == expected}", flush=True)
    if observed != expected:
        raise RuntimeError(name)


print("OBSERVED_AT", datetime.now(timezone(timedelta(hours=8))).isoformat())
check(str(DISPATCH), sha256(DISPATCH.read_bytes()).hexdigest(), DISPATCH_SHA)
receipt_lines = RECEIPT.read_text(encoding="utf-8-sig").strip().splitlines()
check(str(RECEIPT) + " terminal", receipt_lines[-1], "RESULT: PASS")
check("receipt binds dispatch SHA-256", receipt_lines[1], "draft sha256 after fill: " + DISPATCH_SHA)

for identifier, relative, digest in (
    ("C01", "cl776_server118_survey/exec/DELIVERY_CL776_SERVER118_SURVEY_20261130.md", "be340c9e7ed8356b187f6fd5b510900726b6e833ab4d37424d156b04955a3a3e"),
    ("C02", "cl810_gate_cl776/GATE_CL776_DELIVERY_AND_118_RECOMMENDATION_r2.md", "9fe949b297636cc0c99b7182ec2c6e4cb4e87939963f68eedcdf2d2c3427ece2"),
    ("C06", "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md", "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"),
    ("SSH PIN", "cl776_server118_survey/exec/records/known_hosts_118_ed25519", "af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"),
):
    check(f"{identifier} {relative}", sha256((T5 / relative).read_bytes()).hexdigest(), digest)

cl722 = T5 / "cl722_mtr_trial_dispatch/GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md"
cl722_lines = cl722.read_text(encoding="utf-8-sig").splitlines()
for identifier, index, expected in (("C03", 47, "Each 乙 training needs about 41 MB/s"), ("C04", 10, "431,518 B with the manifest")):
    observed = cl722_lines[index - 1]
    print(f"{identifier} {cl722}:{index} expected substring={expected!r} observed line={observed!r}")
    check(f"{identifier} contains", expected in observed, True)

print("C05: live mount checks deferred to step 1. NAS fingerprint is transcribed from the dispatch.")
print("N01: scope/format disposition, no executable premise.")
print("CL776's refusal on aeon's historical private mount addresses a different mountpoint and account.")
print("RESULT: PASS")
