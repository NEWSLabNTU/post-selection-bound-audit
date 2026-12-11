"""Static CL819 input check. Reads only the paths bound by the dispatch."""
from hashlib import sha256
from pathlib import Path
import json
import re

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
TASK = ROOT / "cl286_noise_controls_execution"
OLD = TASK / "amendment03"
NEW = TASK / "amendment04_revision09_candidate_r1" / "amendment04"
DISPATCH = OUT / "DISPATCH_CODEX_FINAL_DIFF_REVIEW_REV09_r2.md"
FILES = [f"cl286_{x}.py" for x in ("analysis", "constructed", "controller", "preflight", "roles", "runtime", "truth")] + ["config.json", "vendor/cl168_cross.py", "vendor/wrap_cl168.py"]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check(key, expected, observed):
    print(f"{key} | expected={expected} | observed={observed}", flush=True)
    if expected != observed:
        raise SystemExit("STOP: " + key)


def main():
    dispatch_hash = digest(DISPATCH)
    check("user dispatch", "57fbfecbfc33ca82ae60968a8f53a19451786209e1f4007913162ca2df4ea3a7", dispatch_hash)
    receipt = (OUT / ("CLAIMS_" + DISPATCH.stem + ".txt")).read_text(encoding="utf-8-sig").splitlines()
    check("receipt final", "RESULT: PASS", receipt[-1])
    check("receipt identity", "draft sha256 after fill: " + dispatch_hash, receipt[1])
    for row in DISPATCH.read_text(encoding="utf-8-sig").splitlines():
        if not re.match(r"^C\d+ \| ", row):
            continue
        key, kind, name, value = row.split(" | ", 3)
        path = ROOT / name[3:]
        if kind == "sha":
            check(f"{key} {name}", value, digest(path))
        else:
            number, phrase = value.split(' | contains ', 1)
            line = path.read_text(encoding="utf-8-sig").splitlines()[int(number) - 1]
            print(key, "observed line", line)
            check(key + " contains " + phrase, True, json.loads(phrase) in line)
    manifest = json.loads((OLD / "manifest.json").read_text(encoding="utf-8-sig"))
    draft = (TASK / "RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md").read_text(encoding="utf-8-sig")
    for name in FILES:
        check("baseline " + name, manifest[name], digest(OLD / name))
        sha = re.search(r"\x60amendment04/" + re.escape(name) + r"\x60\s*\|\s*\x60([a-f0-9]{64})\x60", draft)
        actual = digest(NEW / name)
        if sha:
            check("candidate " + name, sha[1], actual)
        if name in (FILES[0], FILES[1], *FILES[-2:]):
            check("unchanged " + name, manifest[name], actual)
    for name in ("release_revision01.py", "verify_release_revision01.py"):
        match = re.search(re.escape("\\" + name) + r"; SHA-256 ([a-f0-9]{64})", draft)
        check("candidate tests/" + name, match[1], digest(NEW / "tests" / name))
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
