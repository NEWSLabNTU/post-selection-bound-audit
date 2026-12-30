"""Read named local artifacts, emit a fixed allowlist of administrative booleans."""

import base64
import csv
from hashlib import sha256
import hmac
import io
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
BASE = "cl436_womd_reader_implementation/s12/records/cl436_formal_presign"
SEEDS = ("20261006", "20261007", "20261008")
STAGE_SHA = "1fb4bae94ef4f90bbe344d5d5fb6472f2310031f4eb52a418fb5c46f39e4cc25"
MODULES_SHA = "c5a8e1abd1aeb52eca3620988791fe10c0398fdcc7d20b7d8da54b549aabc203"
STATUS_PATH = "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/run/STATUS.json"
HEX = re.compile("[0-9a-f]{64}")
VISIBLE = ("original_manifest_matches", "axis_source_matches_original",
           "ordinary_stage_matches", "install_payload_matches",
           "historical_status_reference_present", "three_seed_writer_bindings_match",
           "current_authority_holds_preserved")


def sha(raw):
    return sha256(raw).hexdigest()


def json_file(path):
    return json.loads(path.read_bytes())


def install_member(script, token):
    match = re.search("^.*<<'" + token + "'\n([A-Za-z0-9+/=\n]+)\n" + token + "$", script, re.M)
    if match is None:
        return b""
    return base64.b64decode("".join(match[1].splitlines()), validate=True)


def review(root):
    original = HERE.parent.parent / "step_30d"
    manifest_raw = (original / "MODULES_AB_A24_30D.tsv").read_bytes()
    rows = list(csv.DictReader(io.StringIO(manifest_raw.decode()), delimiter="\t"))
    current = {r["module"]: (root / r["T5_relative_source"]).read_bytes() for r in rows}
    valid_manifest = (sha(manifest_raw) == MODULES_SHA and len(rows) == len(current) == 18
                      and all(hmac.compare_digest(sha(current[r["module"]]), r["sha256"]) for r in rows))
    axis = next(r for r in rows if r["module"] == "axis_nd")
    valid_axis = valid_manifest and hmac.compare_digest(sha(current["axis_nd"]), axis["sha256"])
    expected = {
        "run_ab_a24_live.py": (HERE / "run_ab_a24_live.py").read_bytes(),
        "launch_ab_a24_30g.sh": (HERE / "launch_ab_a24_30g.sh").read_bytes(),
        "ab_a24_selective_30d.py": (original / "ab_a24_selective_30d.py").read_bytes(),
        "MODULES_AB_A24_30D.tsv": manifest_raw,
        "config.json": (root / BASE / "issued_20261206/config.json").read_bytes(),
        **{"software/" + r["T5_relative_source"]: current[r["module"]] for r in rows},
    }
    stage = (HERE / "A24_AB_30G_STAGE.zip").read_bytes()
    with ZipFile(io.BytesIO(stage)) as package:
        valid_stage = (sha(stage) == STAGE_SHA and len(package.namelist()) == len(expected) == 23
                       and set(package.namelist()) == set(expected)
                       and all(package.read(k) == v for k, v in expected.items()))
    script = (HERE / "install_ab_a24_30g_241.sh").read_text(encoding="ascii")
    valid_install = (install_member(script, "A24_ORDINARY_ZIP") == stage
                     and install_member(script, "A24_ADMIN_CODE") == (HERE / "hold_ab_a24_241.py").read_bytes()
                     and install_member(script, "A24_ROOTS_CODE") == (HERE / "roots_ab_a24_241.py").read_bytes())

    terminal = json_file(root / BASE / "FORMAL_TERMINAL_241.json")
    run_state = terminal["run_state"]
    valid_status = (run_state["path"] == STATUS_PATH and HEX.fullmatch(run_state["sha256"]) is not None
                    and terminal["terminal"] is True and terminal["reader_exit"] == 0)
    code_manifest = sha((root / BASE / "issued_20261206/CODE_MANIFEST.json").read_bytes())
    writer = True
    for seed in SEEDS:
        phase = terminal["phases"][seed]
        inventory = terminal["products"][f"seed/{seed}/SHA256SUMS.txt"]
        writer = (writer and phase["state"]["state"] == "complete"
                  and phase["exit"]["exit_code"] == 0
                  and phase["manifest_match"]["manifest"]["sha256"] == code_manifest
                  and phase["state"]["products_sha256"] == inventory["sha256"])
    authority = json_file(HERE / "AUTHORITY_AB_A24_ORIGIN_PARTIAL.json")
    held = (authority["release_ref"] == "A24-AB-30G-01"
            and all(v["sha256"] is None for v in authority["control_roots"].values())
            and authority["control_roots"]["original-common-axis"]["evidence_ref"] is None
            and all(authority["scores"][seed]["physical_read_prohibited"] is None for seed in SEEDS))
    return dict(zip(VISIBLE, (valid_manifest, valid_axis, valid_stage, valid_install,
                              valid_status, writer, held)))


def main(root):
    try:
        result = review(root)
        if tuple(result) != VISIBLE or any(type(value) is not bool for value in result.values()):
            raise ValueError("visible schema")
    except Exception:
        print("RESULT: FAIL")
        return 1
    print(json.dumps(result, separators=(",", ":")))
    passed = all(result.values())
    print("RESULT: PASS" if passed else "RESULT: FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]).resolve(strict=True)))
