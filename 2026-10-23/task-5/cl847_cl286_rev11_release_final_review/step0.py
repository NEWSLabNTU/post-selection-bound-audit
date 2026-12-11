from pathlib import Path
from hashlib import sha256
import re

here = Path(__file__).resolve().parent
root = here.parent
dispatch = here / "DISPATCH_CODEX_REV11_RELEASE_FINAL_REVIEW.md"
receipt = here / ("CLAIMS_" + dispatch.stem + ".txt")


def check(label, observed, expected):
    print(f"{label} observed={observed} expected={expected}", flush=True)
    if observed != expected:
        raise SystemExit(1)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    d = digest(dispatch)
    check(dispatch.name, d, "b91db5f58d2d20521060ee4fb92d6496421fcf1b6e6edac93ffd53903c8e8fd6")
    lines = receipt.read_text(encoding="utf-8-sig").splitlines()
    check(receipt.name, lines[-1], "RESULT: PASS")
    check("receipt digest", next(s.split(": ")[1] for s in lines if s.startswith("draft sha256 after fill: ")), d)
    content = dispatch.read_text(encoding="utf-8-sig")
    for key, path, expected in re.findall(r"^(C\d+) \| sha \| T5\\([^|]+?) \| ([a-f0-9]{64})", content, re.M):
        check(f"{key} {path}", digest(root / path), expected)
    rel = Path(r"cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_truth.py")
    check(f"N04 {rel}", digest(root / rel), re.search(r"N04 \| nocode \| .*?([a-f0-9]{64})", content).group(1))
    key, path, line, phrase = re.search(r'^(C02) \| line \| T5\\([^|]+?) \| (\d+) \| contains "([^"]+)"', content, re.M).groups()
    observed = (root / path).read_text(encoding="utf-8-sig").splitlines()[int(line) - 1]
    print(f"{key} {path}:{line} observed={observed}")
    check("contains " + phrase, phrase in observed, True)
