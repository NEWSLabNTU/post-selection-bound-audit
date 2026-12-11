"""CL517 review: read-only arithmetic for bounded_evidence (cl286_controller.py:406-418) on the
production task root named in RELEASE_PROCEDURE_AMENDMENT_04.md:57. Nothing is created or opened.

Usage: python -I path_lengths.py
"""
from pathlib import PureWindowsPath

task = PureWindowsPath(r"D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution")
stamp = "20261122T220100" + "-" + "1" * 19          # strftime('%Y%m%dT%H%M%S') + '-' + str(time.time_ns())
suffix = "/connections/" + "0" * 24 + "_nvidia-smi/connection_failure.json"

fresh = task / "truth_run_01"
reconnect = fresh / "controller_sessions" / stamp
for name, evidence in (("truth launch", fresh), ("truth attach/continue", reconnect)):
    total = len(str(evidence)) + len(suffix)
    print("%-22s len(evidence)=%d len(suffix)=%d total=%d shortened=%s" % (
        name, len(str(evidence)), len(suffix), total, total > 240))
print("stamp length:", len(stamp))
