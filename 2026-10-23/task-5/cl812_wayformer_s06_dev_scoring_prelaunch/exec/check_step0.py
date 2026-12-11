import hashlib
import re
from pathlib import Path

task = Path(__file__).resolve().parents[1]
bindings = {
    "DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2": "e8fc72e4b099ce9385c5bb786658693c26940f0e3a15af70e3d3f4a412cedc79",
    "WALK_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2": "6e9507b8f66e4649d205575581ff7875839f30e441473c626dfca36c0de3deae",
    "EVIDENCE_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2": "1782fba961a2c7d530bd0e5d52b4321c001ed6083015d88fcbdd3e504738196f",
}
for name, expected in bindings.items():
    actual = hashlib.sha256((task / (name + ".md")).read_bytes()).hexdigest()
    receipt = (task / ("CLAIMS_" + name + ".txt")).read_text(encoding="utf-8-sig").splitlines()
    hashes = [s.split(": ")[1] for s in receipt if re.fullmatch(r"draft sha256 after fill: [0-9a-f]{64}", s)]
    print(name, "expected", expected, "observed", actual, "receipt", hashes, "expected final RESULT: PASS observed", receipt[-1], flush=True)
    if hashes != [expected] or actual != expected or receipt[-1] != "RESULT: PASS":
        raise SystemExit(1)
