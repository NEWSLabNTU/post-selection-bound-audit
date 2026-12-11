"""Bind CL984 to the signed release and unchanged CL812 journal endpoint."""
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
SYSTEMS = (20261006, 20261007, 20261008)
LOG = T5 / "cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md"
WRAPPER = T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py"
RECON = T5 / ("cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/"
              "records/real_score_06_01/RECONCILED.json")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def numbered(raw):
    return [int(n) for n in re.findall(r"^## 第 (\d+) 条", raw.decode("utf-8-sig"), re.M)]


def authority():
    source = HERE.parent / "DISPATCH_CL984_BLINDFIT_REAL_RUN.md"
    raw = source.read_bytes()
    require(sha(raw) == "66b523d285f64acf540882938648ebebafcc18030188b02dcef7b213119f170d", "dispatch digest")
    receipt = (HERE.parent / "CLAIMS_DISPATCH_CL984_BLINDFIT_REAL_RUN_2.txt").read_text(encoding="utf-8")
    require(f"draft sha256 after fill: {sha(raw)}" in receipt and receipt.rstrip().endswith("RESULT: PASS"),
            "unmatched dispatch acceptance receipt")
    dispatch = raw.decode("utf-8")
    bounds = {}
    for match in re.finditer(r"^C\d+ \| (?:sha|exec) \| T5\\([^|]*?) \| ([a-f0-9]{64})$", dispatch, re.M):
        name, expected = match.groups()
        path = T5 / name.replace("\\", "/")
        require(sha(path.read_bytes()) == expected, f"bound prerequisite changed: {name}")
        bounds[path.name] = path

    signature = (HERE.parent / "OWNER_SIGNATURE_2026-12-06_1053.txt").read_bytes()
    require(sha(signature) == "a2b1b257bdae33577f56377a09b5f81eafb59d5606da4d5022fd0bf93972fde7",
            "signature archive digest")
    lines = signature.splitlines(keepends=True)
    require(lines[1].decode("utf-8").strip() == "我签字", "owner assent")
    signed = lines[2].decode("utf-8").strip()
    sheet = bounds["RELEASE_SHEET_BLINDFIT_REAL_FILLED_v2.md"].read_text(encoding="utf-8")
    template = next(line[2:] for line in sheet.splitlines() if line.startswith("> 负责人放行"))
    unsigned = re.sub(r" ?(?:\[C\d+\])+", "", template)
    stamp = re.search(r"负责人放行（([^）]+)）", signed)[1]
    require(unsigned.replace("〔签署时刻〕", stamp) == signed, "signed text differs from filled sheet")
    signature_file = HERE / "OWNER_SIGNATURE.txt"
    if signature_file.exists():
        require(signature_file.read_bytes() == lines[2], "saved signature changed")
    else:
        signature_file.write_bytes(lines[2])

    systems = {}
    for system in SYSTEMS:
        path = bounds[f"cl977_s{system}.json"]
        binding = json.loads(path.read_bytes())
        digest = sha(path.read_bytes())
        signed_sha = re.search(rf"{system} 为 ([a-f0-9]{{64}})", signed)[1]
        row = next(line for line in sheet.splitlines() if line.startswith(f"| {system} |"))
        require(digest == signed_sha == re.findall(r"[a-f0-9]{64}", row)[0], f"signed binding mismatch {system}")
        require(binding["system"] == system and binding["mode"] == "real" and binding["fixture"] is None,
                f"binding identity {system}")
        systems[system] = {"sha": digest, "binding": binding}

    recon = json.loads(RECON.read_bytes())
    baseline = recon["final_log_sha256"]
    require(recon["events"][-1]["event"] == "closed" and recon["events"][-1]["number"] == 69, "CL812 closure")
    require(baseline in dispatch, "missing journal endpoint binding")
    gate = (T5 / "cl468_cl449_v5_freeze/GATE_CL449_V5_CODE_FREEZE.md").read_text(encoding="utf-8").splitlines()[5]
    manifest, = re.findall(r"[a-f0-9]{64}", gate)
    w0 = (bounds["GATE_CL977_DELIVERY.md"].parent / "DISPATCH_CL977_BLINDFIT_W0_W2.md").read_text(encoding="utf-8")
    sums = re.search(r"^C08 \| sha \| .*SHA256SUMS_deploy_v5\.txt \| ([a-f0-9]{64})$", w0, re.M)[1]
    threshold_line = (T5 / "cl979_keyan3_check_w5_threshold/CHECK_CL979_W5_THRESHOLD.md").read_text(
        encoding="utf-8").splitlines()[8]
    threshold = int(re.search(r"剩余显存不少于 ([\d,]+) MiB", threshold_line)[1].replace(",", ""))
    require(f"{threshold:,} MiB" in signed, "threshold differs from signed text")
    spec = bounds["SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md"].read_text(encoding="utf-8").splitlines()
    count = int(re.search(r"([\d,]+) unique dev gets", spec[109])[1].replace(",", ""))
    registration = re.search(r"Stage 2 registration file SHA `([a-f0-9]{64})`", spec[111])[1]
    return {"systems": systems, "baseline": baseline, "sums": sums, "manifest": manifest,
            "threshold": threshold, "count": count, "registration": registration}


if __name__ == "__main__":
    auth = authority()
    journal = LOG.read_bytes()
    require(sha(journal) == auth["baseline"] and numbered(journal)[-1] == 69, "initial access journal changed")
    print(json.dumps({key: value for key, value in auth.items() if key != "systems"}))
