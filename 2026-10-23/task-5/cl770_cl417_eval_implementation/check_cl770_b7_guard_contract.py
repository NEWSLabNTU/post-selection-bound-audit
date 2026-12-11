"""Read-only negative fixtures for the registered CL770 runner contracts."""

import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TOOLS = ROOT / "cl131_post_seed2_tools/tools"
FORMAL_LEDGER = ROOT / "cl135_seed2_formal_labelfree/results/s7/ledger"
sys.path.insert(0, str(TOOLS))

from cl131.common import BlindRefused
from cl131.scoring import DictTruth, H5Truth, score_ledger


def expect_refusal(label, expected, operation):
    try:
        operation()
    except BlindRefused as error:
        observed = str(error)
        print(f"{label}: observed={observed!r}; expected contains={expected!r}", flush=True)
        if expected not in observed:
            raise
    else:
        raise AssertionError(f"{label}: guard unexpectedly allowed the call")


header = FORMAL_LEDGER / "HEADER.json"
assert hashlib.sha256(header.read_bytes()).hexdigest() == "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e"
unused = HERE / "guard_fixture_no_input_or_output"
assert not unused.exists()
truth = DictTruth("synthetic", {})
expect_refusal("B7 production-format ledger and synthetic source",
               "ledger split dev != truth gate split synthetic",
               lambda: score_ledger(str(FORMAL_LEDGER), str(unused), truth, str(unused), str(unused)))
for purpose in ("minimum_usability_gate", "scoring"):
    expect_refusal(f"{purpose} dev H5 constructor without unlock", "explicit",
                   lambda: H5Truth("dev", str(unused), str(unused), purpose, None))
assert not unused.exists()
print("RESULT: expected guard refusals reproduced, no H5 opened and no output root created")
