"""Local synthetic SDK seam ONLY; uses the real recording dispatcher/RPC path."""
import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
os.environ.update({"CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"})
import production_entry as converter
from recording_dispatcher import RecordingDispatcher


def materialize(row, dbroot, maproot):
    ts = row["actual_anchor_timestamp_us"]
    return f"scene-{ts}.pkl", {"metadata": {"scenario_id": row["start_token"],
        "order_marker": ts, "number_summary": {"object_types": {"VEHICLE", "PEDESTRIAN"}}},
        "synthetic_sdk_payload": "x" * 5000}


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--request", type=Path, required=True)
    a = p.parse_args()
    request = json.loads(a.request.read_text())
    converter.build_converted_anchor = materialize
    try:
        print(json.dumps(RecordingDispatcher().dispatch(**request), sort_keys=True))
    except BaseException as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc), "native_failure": getattr(exc, "report", None)}, sort_keys=True))
        raise SystemExit(1)
