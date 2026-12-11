"""Inspect snapshot identities without importing a builder or opening authority text."""
import hashlib
import json
from pathlib import Path

base = Path(__file__).resolve().parent.parent
history = base / "amendment04_revision09_cl540_prelaunch"
old = base / "amendment04_revision09_candidate_r1"
new = base / "amendment04_revision11_candidate"
record = json.loads((history / "records/RELEASE09_DRAFT_BUILD.json").read_bytes())
snapshot = json.loads((history / "SOURCE_REVIEW_CANDIDATE_REV09_R1.json").read_bytes())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def members(root):
    code = root / "amendment04"
    files = [p for p in code.rglob("*") if p.is_file()
             and p.relative_to(code).parts[0] not in ("tests", "__pycache__")
             and p.name != "manifest.json" and p.suffix != ".pyc"]
    files.extend((root / "amendment04_authority").glob("*.md"))
    return {p.relative_to(root).as_posix(): sha(p) for p in files}

previous, actual = members(old), members(new)
expected = snapshot["deployed_sources"]
print(json.dumps(dict(generator=str(history / "assemble_release09_draft.py"),
    recorded_generator=record["script_sha256"], actual_generator=sha(history / "assemble_release09_draft.py"),
    old_matches_snapshot=previous==expected, expected_members=len(expected), observed_members=len(actual),
    missing={k:expected[k] for k in sorted(expected.keys()-actual.keys())},
    extra=sorted(actual.keys()-expected.keys()),
    changed={k:actual[k] for k in actual.keys() & expected.keys() if actual[k]!=expected[k]},
    authority_root_exists=(new / "amendment04_authority").exists(),
    candidate_root_listing=sorted(p.name for p in new.iterdir()),
    inspector_sha256=sha(Path(__file__))), indent=2))
