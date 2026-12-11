"""Second evidence attempt after attempt 1 was blocked before WSL startup."""
from pathlib import Path

import run_first_real_a_chain_coverage_v2_evidence as base


base.EVIDENCE = (
    base.ROOT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
    / "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031"
    / "A_FIRST_REAL_BATCH_COVERAGE_V2_ATTEMPT2"
)


if __name__ == "__main__":
    raise SystemExit(base.main())
