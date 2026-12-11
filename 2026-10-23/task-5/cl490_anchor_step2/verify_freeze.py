"""Local verification of the published commit, freeze and actual reference bytes."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

here = Path(__file__).resolve().parent
root = here.parent
push = "push59_2026-11-22"
stage = root/"cl489_push59/staging"/push
name = "FREEZE_RECORD_PROJECTION_SIGN_v0_10.md"
repo = root/"cl141_timestamp_repo/repo"
sha = lambda data: hashlib.sha256(data).hexdigest()


def main():
    frozen = (stage/name).read_bytes()
    assert sha(frozen) == "3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf"
    report = (root/"cl489_push59/REPORT_CL489_PUSH59.md").read_text(encoding="utf-8")
    commit, = re.findall(r"完整哈希为 `([0-9a-f]{40})`",report)
    blob = subprocess.check_output(["git","-C",str(repo),"cat-file","blob",commit+":"+push+"/"+name])
    assert blob == frozen
    entries = re.findall(r"^\| `([^`]+)`[^|]*\| `([a-f0-9]{64})` \|",frozen.decode(),re.M)
    assert len(entries) == 7
    paths = {"cl474_core.py":"cl474_projection_sign_deletion_minade6/code/cl474_core.py",
             "cl240_core.py":"cl240_placebo_truth_and_round2/code/cl240_core.py"}
    hashes = {}
    for short,expected in entries:
        rel = paths.get(short,short)
        got = sha((root/rel).read_bytes())
        assert got == expected,(rel,got,expected)
        hashes[rel] = got
    ruling = "cl486_projection_sign_v0_4/RULINGS_2026-11-22_1231_projection_sign_prefreeze.md"
    published = {n:h for h,n in (s.split("  ",1) for s in (stage/"SHA256SUMS_push59.txt").read_text().splitlines())}
    assert published[ruling].startswith("37265e75") and sha((root/ruling).read_bytes()) == published[ruling]
    regpath, = [p for p in hashes if "ADDENDUM_" in p]
    refsha, = re.findall(r"equal `RESULTS_CL474.json` \(SHA-256 `([a-f0-9]{64})`",(root/regpath).read_text(encoding="utf-8"))
    assert sha((root/"cl474_projection_sign_deletion_minade6/RESULTS_CL474.json").read_bytes()) == refsha
    print(json.dumps(dict(commit=commit,git_blob_sha256=sha(blob),freeze_record_sha256=sha(frozen),
                          seven_bound_files=hashes,ruling_sha256=published[ruling],reference_sha256=refsha),indent=2))


if __name__ == "__main__":
    main()
