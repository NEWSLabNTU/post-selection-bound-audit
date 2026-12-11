import hashlib
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
CL = HERE.parent
T5 = CL.parent
DISPATCH = CL / "DISPATCH_CL823_118_MTR_STEP_TIME_r2.md"
EXPECTED = "e1ea3d59307518fc900de4c4c9b137e1cb3ace37ec2a7be0e77ffe20059a88cd"


def equal(label, actual, expected):
    print(f"{label} observed={actual!r} expected={expected!r} match={actual == expected}", flush=True)
    if actual != expected:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    equal("r2 dispatch digest", sha(DISPATCH), EXPECTED)
    receipt = (CL / f"CLAIMS_{DISPATCH.stem}.txt").read_text(encoding="utf-8").splitlines()
    equal("dispatch receipt digest", receipt[1], "draft sha256 after fill: " + EXPECTED)
    equal("dispatch receipt verdict", receipt[-1], "RESULT: PASS")
    text = DISPATCH.read_text(encoding="utf-8")
    claims = re.search(r"```claims\n(.*?)```", text, re.S).group(1)
    for row in claims.splitlines():
        if not row.startswith("C"):
            continue
        number, kind, path, *values = row.split(" | ")
        path = T5 / path
        if kind in ("sha", "exec"):
            equal(f"{number} {path}", sha(path), values[0])
        elif kind == "line":
            expected_text = re.fullmatch(r'contains "(.*)"', values[1]).group(1)
            actual = path.read_text(encoding="utf-8").splitlines()[int(values[0]) - 1]
            equal(f"{number} {path}:{values[0]} contains {expected_text!r}; actual {actual.strip()!r}",
                  expected_text in actual, True)
        else:
            raise ValueError(f"Unknown premise type {kind}")
    print("STEP0_LOCAL_BINDINGS=PASS")


if __name__ == "__main__":
    main()
