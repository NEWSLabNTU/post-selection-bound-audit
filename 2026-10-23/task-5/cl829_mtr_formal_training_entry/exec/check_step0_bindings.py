"""Read-only verification of the received dispatch, receipt and SHA bindings."""

import argparse
import hashlib
import re
from pathlib import Path, PureWindowsPath


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dispatch", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("expected_dispatch_sha256")
    args = parser.parse_args()

    task = args.dispatch.resolve().parent
    workspace = task.parent
    observed = sha256(args.dispatch)
    print(f"Dispatch SHA-256: observed={observed} expected={args.expected_dispatch_sha256}")
    if observed != args.expected_dispatch_sha256.lower():
        return 1

    receipt = args.receipt.read_text(encoding="utf-8-sig").splitlines()
    receipt_sha = [line.partition(": ")[2] for line in receipt
                   if line.startswith("draft sha256 after fill: ")]
    print(f"Receipt dispatch SHA-256: observed={receipt_sha} expected={[observed]}")
    print(f"Receipt final line: observed={receipt[-1:]!r} expected={['RESULT: PASS']!r}")
    if args.receipt.resolve().parent != task or receipt_sha != [observed]:
        return 1
    if receipt[-1:] != ["RESULT: PASS"]:
        return 1

    dispatch = args.dispatch.read_text(encoding="utf-8-sig")
    claims = dispatch.split("```claims\n", 1)[1].split("\n```", 1)[0]
    bindings = re.findall(
        r"^(C\d+) \| (?:sha|exec) \| (T5\\[^|]+?) \| ([\da-f]{64})$",
        claims, re.MULTILINE,
    )
    expected_count = len(re.findall(r"^C\d+ \| (?:sha|exec) \|", claims, re.MULTILINE))
    print(f"Digest-bound claims parsed: observed={len(bindings)} expected={expected_count}")
    failures = int(not bindings or len(bindings) != expected_count)
    for identifier, citation, expected in bindings:
        relative = PureWindowsPath(citation).parts[1:]
        path = workspace.joinpath(*relative).resolve()
        if not path.is_relative_to(workspace):
            print(f"{identifier} {citation}: observed=OUTSIDE_WORKSPACE expected={expected}")
            failures += 1
            continue
        try:
            observed = sha256(path)
        except FileNotFoundError:
            observed = "MISSING"
        result = "MATCH" if observed == expected else "MISMATCH"
        print(f"{identifier} {citation}: observed={observed} expected={expected} {result}")
        failures += observed != expected

    print(f"Digest binding failures: observed={failures} expected=0")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
