import tempfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "adapter_candidate_rev3"))

from adapter.bounded_writer import BudgetCoordinator, FrozenLimits, HardLimitStop, _tree_allocated_bytes


def main():
    limits = FrozenLimits(
        fixed_data_budget_bytes=100_000,
        reserve_free_bytes=1,
        filesystem_allocation_quantum=4096,
        manifest_hard_limit_bytes=1024,
        writer_allocation_hard_limit_bytes=5_000,
    )
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        root = Path(td) / "writer"
        c = BudgetCoordinator(root, limits)
        tx = c.begin_recording("r", 100_000)
        before = _tree_allocated_bytes(root)
        error = None
        try:
            tx.write_bytes("payload.bin", b"x" * 6000, component="payload", hard_limit_bytes=7000)
        except HardLimitStop as exc:
            error = str(exc)
        after = _tree_allocated_bytes(root)
        artifact = tx.staging_dir / "payload.bin"
        print({
            "cap": limits.writer_allocation_hard_limit_bytes,
            "before": before,
            "after": after,
            "artifact_exists_after_stop": artifact.exists(),
            "artifact_size": artifact.stat().st_size if artifact.exists() else None,
            "error": error,
        })


if __name__ == "__main__":
    main()
