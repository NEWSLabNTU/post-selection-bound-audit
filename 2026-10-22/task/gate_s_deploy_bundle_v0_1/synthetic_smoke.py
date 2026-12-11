import json
import os
from pathlib import Path

from gate_s_runtime import GateSConfig, run_recording
from adapter.index_loader import iter_scenarionet_recording_roots


code_root = Path(__file__).resolve().parent
runtime_root = Path(os.environ["GATE_S_RUNTIME_ROOT"]).resolve()
writer_root = runtime_root / "synthetic_writer"
cfg = GateSConfig.load(code_root / "GATE_S_CONFIG_LOGICAL_OBSERVED_CANDIDATE.json")
out = run_recording(
    writer_root,
    cfg,
    "synthetic-smoke",
    [("scenario-000", {"id": "scenario-000", "values": [1, 2, 3]})],
    [{"event": "synthetic_smoke", "gpu": False}],
)
loaded = list(iter_scenarionet_recording_roots(writer_root))
result = {
    "status": "PASS",
    "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
    "published": str(out),
    "verified_recording_count": len(loaded),
}
(runtime_root / "synthetic_smoke_result.json").write_text(
    json.dumps(result, sort_keys=True) + "\n", encoding="utf-8"
)
print(json.dumps(result, sort_keys=True))
