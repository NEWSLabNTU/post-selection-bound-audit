"""Prepare a shareable original-holder draft from named administrative evidence."""

from hashlib import sha256
import json
from pathlib import Path
import re
import sys


SEEDS = ("20261006", "20261007", "20261008")
ROOT = "cl436_womd_reader_implementation/s12/records"
FORMAL = ROOT + "/cl436_formal_presign"
TERMINAL = FORMAL + "/FORMAL_TERMINAL_241.json"
TERM_REPORT = FORMAL + "/REPORT_CL436_FORMAL_TERMINAL_241.md"
TERM_CLAIMS = FORMAL + "/CLAIMS_REPORT_CL436_FORMAL_TERMINAL_241.txt"
MANIFEST = FORMAL + "/issued_20261206/CODE_MANIFEST.json"
CONFIG = FORMAL + "/issued_20261206/config.json"
A19 = ROOT + "/admin_29b/29i/HANDOFF_A19_29I_TERMINAL_R2.md"
A19_CLAIMS = ROOT + "/admin_29b/29i/CLAIMS_HANDOFF_A19_29I_TERMINAL_R2.txt"
OWNER = "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json"
RUN = "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root"
HEX = re.compile(r"[0-9a-f]{64}")


def require(condition, label):
    if not condition:
        raise ValueError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def check_report(root, report, receipt, expected):
    text = (root / receipt).read_text(encoding="utf-8")
    require(text.splitlines()[-1] == "RESULT: PASS" and expected in text.splitlines()[1]
            and digest((root / report).read_bytes()) == expected, "accepted-administrative-report")
    return text


def main(root):
    here = Path(__file__).resolve().parent
    draft = json.loads((here / "AUTHORITY_AB_A24_30G_TEMPLATE.json").read_bytes())
    terminal_receipt = check_report(root, TERM_REPORT, TERM_CLAIMS,
                                    "7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a")
    check_report(root, A19, A19_CLAIMS,
                 "cfc4d2e44b8ab04460820086b81ae78285ac4b2c0ef6a07339e390325c110923")
    raw = (root / TERMINAL).read_bytes()
    require(any("FORMAL_TERMINAL_241.json" in line and digest(raw) in line
                for line in terminal_receipt.splitlines()), "terminal-record-binding")
    record = json.loads(raw)
    state = record["run_state"]
    require(record["terminal"] is True and record["reader_exit"] == 0
            and state["path"] == RUN + "/run/STATUS.json"
            and HEX.fullmatch(state["sha256"]) is not None, "original-status-identity")
    require(digest((root / OWNER).read_bytes()) == draft["owner_forecast_sha256"], "forecast-purpose")
    signed = digest((root / MANIFEST).read_bytes())
    cfg = json.loads((root / CONFIG).read_bytes())
    require(digest((root / CONFIG).read_bytes()) ==
            "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1", "issued-config")
    draft["release_ref"] = "A24-AB-30G-01"
    draft["control_roots"]["original-status"]["evidence_ref"] = TERMINAL + "#/run_state/sha256"
    draft["control_roots"]["original-draw-receipt"]["evidence_ref"] = (
        ROOT + "/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py#shared_matrix; "
        + "cl1329_keyan11/aux_29l_site/old_draw.py#build_matrix; "
        + ROOT + "/aux_29l_envelope/step_p/issue/step_q/run_ab_a24_29q.py#DRAW_SHA"
    )
    for seed in SEEDS:
        phase = record["phases"][seed]
        product = record["products"][f"seed/{seed}/SHA256SUMS.txt"]
        require(phase["state"]["state"] == "complete" and phase["exit"]["exit_code"] == 0
                and phase["manifest_match"]["manifest"]["sha256"] == signed
                and phase["state"]["products_sha256"] == product["sha256"], "seed-provenance")
        score = draft["scores"][seed]
        require(score["writer_manifest_sha256"] == signed, "writer-binding")
        score["evidence_ref"] = f"{TERMINAL}#/phases/{seed}/manifest_match; {A19}#L10"
        score["same_original_writer"] = True
        score["no_truth_payload"] = True
        forecast = draft["forecasts"][seed]
        for key in ("header_sha256", "index_sha256"):
            require(forecast[key] == cfg["ledgers"][seed][key], "forecast-registry")
        forecast["evidence_ref"] = CONFIG + "#/ledgers/" + seed + "; " + OWNER
        forecast["label_free"] = True
    require("shared/INDEX_RECEIPT.json" not in record["products"], "draw-record-has-pin")
    target = here / "AUTHORITY_AB_A24_ORIGIN_PARTIAL.json"
    with target.open("x", encoding="utf-8", newline="\n") as output:
        json.dump(draft, output, indent=2)
        output.write("\n")
    print("administrative status identity=verified; restricted pin=withheld")
    print("formal writer and frozen forecast provenance verified for the three registered seeds")
    print("draw rule sourced; axis custody and other physical prohibition findings remain unset")
    print("RESULT: PASS")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
