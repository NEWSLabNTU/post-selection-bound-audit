"""Validate exact inputs and copy only source into the new local repair root."""
import hashlib
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
OLD = ROOT.with_name("cl770_amendment01_impl")
GATE = T5 / "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def row(label, actual, expected):
    print(json.dumps(dict(label=label, observed=actual, expected=expected), ensure_ascii=False), flush=True)
    assert actual == expected, label


def main():
    checked = []
    for name, expected in (
        ("GATE_CL770_IMPLEMENTATION_r2.md", "7522ca1b3ed5efbb11a0982f35f32224805f8df3fe10dc9e222a6ed6acba0c14"),
        ("SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md", "b2ad6b8f300cca7d356558cc224b1e292878584388fb8a7a6dd1ffaedce2e55f"),
    ):
        path = GATE / name
        row(name, sha(path), expected)
        receipt = (GATE / ("CLAIMS_" + path.stem + ".txt")).read_text(encoding="utf-8-sig")
        row(name + ":receipt", receipt.rstrip().splitlines()[-1], "RESULT: PASS")
        row(name + ":filled", re.findall(r"^draft sha256 after fill: ([0-9a-f]{64})$", receipt, re.M), [expected])
    text = (GATE / "SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md").read_text(encoding="utf-8")
    for relative, expected in re.findall(r"^C\d+ \| sha \| ([^|]+) \| ([0-9a-f]{64})$", text, re.M):
        path = T5 / relative.strip()
        row(relative.strip(), sha(path), expected)
        checked.append(dict(path=relative.strip(), sha256=expected))
    lock = json.loads((OLD / "IMPLEMENTATION_LOCK_r2.json").read_bytes())
    for name, expected in lock["implementation_files"].items():
        row("baseline:" + name, sha(OLD / "amendment01" / name), expected)
    for source in lock["original_sources"]:
        row("upstream:" + source["path"], sha(T5 / source["path"]), source["sha256"])
    for folder in ("amendment01", "tests"):
        destination = ROOT / folder
        destination.mkdir()
        for source in sorted((OLD / folder).glob("*.py")):
            shutil.copyfile(source, destination / source.name)
    with (ROOT / "records/input_bindings.json").open("x", encoding="utf-8") as out:
        json.dump(dict(inputs=checked, baseline_lock_sha256=sha(OLD / "IMPLEMENTATION_LOCK_r2.json"),
                       copied_sources={str(p.relative_to(ROOT)): sha(p) for d in ("amendment01", "tests")
                                       for p in sorted((ROOT / d).glob("*.py"))}), out, sort_keys=True)
    print("STEP0_PASS", len(checked), len(lock["implementation_files"]), len(lock["original_sources"]), flush=True)


if __name__ == "__main__":
    main()
