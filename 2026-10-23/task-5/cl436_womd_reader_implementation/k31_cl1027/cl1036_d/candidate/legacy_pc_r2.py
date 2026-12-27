"""Test harness only: run the unchanged dev35 seed path on its generated stand-in."""
import os
import posixpath
import sys
from types import SimpleNamespace
import traceback
import numpy as np
import reader


def run(root, candidate):
    # Windows lacks Linux resource, /proc, prctl, statvfs and POSIX shell paths.
    # This test object is installed only inside the isolated synthetic test child.
    if os.name == "nt":
        sys.modules["resource"] = SimpleNamespace()
    from womdr import seed_main, provider, writers, receipts, environment, hooks
    from standin import cohort, dev_spine
    from unittest.mock import patch

    def assert_synthetic(cfg, path):
        assert cfg["task_root"] == str(root) and str(path).startswith(str(root))
        assert cfg["standin_truth"][0].startswith(str(root))

    def debug_stop(writer, stage, exc):
        traceback.print_exception(type(exc), exc, exc.__traceback__)
        return writers.stop_record(writer, stage, exc)

    def synthetic_path(path):
        return posixpath.normpath(path.replace(chr(92), "/"))

    def shell(parent, *args, **kwargs):
        return original_shell(synthetic_path(parent), *args, **kwargs)

    original_shell = cohort.sandbox_source
    compat = SimpleNamespace(path=SimpleNamespace(normpath=synthetic_path, dirname=posixpath.dirname,
                                                isfile=os.path.isfile))
    label = "compat" if candidate else "baseline"
    run_dir = root / label
    (run_dir / "run").mkdir(parents=True)
    cfg_path = root / "synthetic_config.json"
    if not candidate:
        layout = cohort.default_layout(np.random.default_rng(11), 48)
        with patch.object(cohort, "sandbox_source", shell):
            cfg = cohort.make_cohort(str(root / "input"), layout, options={"task_root": str(root),
                                                                          "valid_native_failures": 0})
        cfg.update(dev_spine.bound_cfg(str(reader.DEV)), stages=["arms"])
        reader.publish(cfg_path, cfg)
    cfg = reader.json.loads(cfg_path.read_bytes())
    # Use identical deterministic instrumentation on both unmodified entry calls.
    seed_main.time = SimpleNamespace(time=lambda: 0.)
    reader.common.now = writers.now = provider.now = lambda: "synthetic-clock"
    seed_main.stop_record = debug_stop
    environment.establish = assert_synthetic
    receipts.os = compat
    stages = hooks.default_hooks(cfg)
    seed = reader.common.SEEDS[0]
    if candidate:
        st = reader.run_seed(run_dir, "AutoBot", seed, cfg, stages, None)
    else:
        st = seed_main.run_seed(seed, cfg, "standin", str(run_dir), hooks=stages)
    print(label, st, flush=True)
    assert st["state"] == "complete"
    assert st["boundary"]["real_constructed"] == st["boundary"]["real_lookups"] == 0
