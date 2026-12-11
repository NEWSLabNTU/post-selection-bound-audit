"""Bind CL799's local premises and check the frozen ledger action inventory."""

import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
BRIEF = ROOT.parent / "DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md"
RECEIPT = ROOT.parent / "CLAIMS_DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.txt"
PREVIOUS = T5 / "cl770_cl417_eval_implementation/cl770_resume_01"
PACKAGE = T5 / "cl131_post_seed2_tools/tools/cl131"
COUNT = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/3242_10.4.42.243/stdout.txt"
DESIGN = T5 / "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
BRIEF_SHA = "3a564d3803b1d0afbb85440ed72fea9fcdc606cc2d0b2118554922d2d887dce2"
BUNDLE_SHA = "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"
PINS = {
    BRIEF: BRIEF_SHA,
    RECEIPT: "093a170127898ed9490e34bab99328e3d8486f4b2df0c1a3eedf0c1b136de00f",
    T5 / "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md":
        "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    ROOT.parent / "DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md":
        "832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727",
    PREVIOUS / "REPORT_CL770_B_AND_C.md": "977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180",
    PREVIOUS / "read_243_training_count_r4.sh": "497be0df5a29cb9c803705342715f4c33819706a600168bd4ec6d979ff5ad006",
    COUNT: "3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466",
    PREVIOUS / "launch_241_a2_a3_once.sh": "e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c",
    PREVIOUS / "read_241_a4_sequence.sh": "d93d6d45e35c8743c069aaa8d363d518a785151fdcb7f297563050b96fd1dd8a",
    PACKAGE / "cache_build.py": "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3",
    PACKAGE / "ledger.py": "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",
    DESIGN: "bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e",
}
LINE_PINS = (
    (PREVIOUS / "read_241_a4_sequence.sh", 23, "db89a81c"),
    (PREVIOUS / "read_241_a4_sequence.sh", 26, "27d145bb"),
    (PREVIOUS / "REPORT_CL770_B_AND_C.md", 29, "3,632,776"),
    (PACKAGE / "cache_build.py", 6, "must equal the H5 tensors bit for bit"),
    (DESIGN, 252, ":4096:8"),
)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_pins():
    for path, expected in PINS.items():
        require(path.resolve(strict=True) == path and path.is_file(), f"noncanonical input {path}")
        observed = sha(path)
        print(f"SHA {path.relative_to(T5).as_posix()} observed={observed} expected={expected}", flush=True)
        require(observed == expected, f"SHA differs: {path}")
    receipt = RECEIPT.read_text(encoding="utf-8").splitlines()
    require(receipt[-1] == "RESULT: PASS" and receipt.count(f"draft sha256 after fill: {BRIEF_SHA}") == 1,
            "dispatch receipt binding")
    print("RECEIPT observed=RESULT: PASS expected=RESULT: PASS", flush=True)
    for path, number, expected in LINE_PINS:
        observed = path.read_text(encoding="utf-8").splitlines()[number - 1]
        print(f"LINE {path.relative_to(T5).as_posix()}:{number} observed={observed!r} expected_contains={expected!r}",
              flush=True)
        require(expected in observed, f"bound line differs: {path}:{number}")
    require("N_w > 14 时 14 个删除加替换，否则无删除与替换" in BRIEF.read_text(encoding="utf-8"),
            "P4 clause differs")


def previous_count():
    rows = COUNT.read_text(encoding="utf-8").splitlines()
    data = [json.loads(line[len("C_COVERAGE "):]) for line in rows if line.startswith("C_COVERAGE ")]
    require(len(data) == 2 and {row["block"] for row in data} == {"X", "Y"} and
            rows[-1].startswith("RESULT COUNT_ONLY_PASS "), "count receipt structure")
    for row in data:
        totals = {key: row[key] for key in ("eligible_vehicle_days", "eligible_recordings", "eligible_windows")}
        print(f"REFERENCE_ONLY #{3242} {row['block']} {json.dumps(totals, sort_keys=True)}", flush=True)


def check_action_inventory():
    sys.path.insert(0, str(PACKAGE.parent))
    from cl131 import common, ledger, semantics

    require(all(Path(module.__file__).resolve().parent == PACKAGE for module in (common, ledger, semantics)),
            "CL131 import root differs")
    bundle = common.tools_sha256()
    print(f"PACKAGE observed={bundle} expected={BUNDLE_SHA}", flush=True)
    require(bundle == BUNDLE_SHA, "frozen CL131 package differs")
    for module in (common, ledger, semantics):
        path = Path(module.__file__).resolve()
        print(f"LOADED {path.relative_to(T5).as_posix()} {sha(path)}", flush=True)
    k = common.K
    require(k == 14, "CL131 K differs")
    matches = True
    for n in (0, 3, 14, 15):
        occupied = min(n, k)
        length = max(n - k, 0)
        meta = dict(slot_ids=["sdc"] + [f"o{o}" for o in range(occupied)] + [None] * (k - occupied),
                    cand_ids=[f"i{i}" for i in range(length)])
        actions = ledger.actions_for(meta)
        counts = Counter(kind for kind, _, _ in actions)
        observed = {"S0": counts[common.A_S0], "deletion": counts[common.A_DEL], "replacement": counts[common.A_REP]}
        expected = {"S0": 1, "deletion": k if n > k else 0, "replacement": k * length}
        print(f"P4 N={n} L={length} observed={json.dumps(observed)} expected={json.dumps(expected)} "
              f"match={observed == expected}", flush=True)
        matches &= observed == expected
    return matches


if __name__ == "__main__":
    import numpy as np

    taipei = timezone(timedelta(hours=8))
    print(f"TAIPEI {datetime.now(taipei).isoformat(timespec='seconds')} python={sys.version.split()[0]} numpy={np.__version__}",
          flush=True)
    check_pins()
    previous_count()
    if not check_action_inventory():
        print("STOP P4: the pinned ledger enumerates occupied-slot deletions with L=0. No training inputs opened.",
              flush=True)
        sys.exit(2)
    print("P4 PREFLIGHT ONLY PASS", flush=True)
