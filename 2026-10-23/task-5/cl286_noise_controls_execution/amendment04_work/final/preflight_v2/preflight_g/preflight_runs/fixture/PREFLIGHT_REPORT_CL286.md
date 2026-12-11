# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:33:16+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 38.48115740100002,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "e9c3a2d084465a76507d63b669449177809aac87444e26cec334a13e06d39223"
        },
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "seal": "all files hashed"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.6106850050000503,
      "evidence": {
        "seeds": [
          "20261006",
          "20261007",
          "20261008"
        ],
        "pairs": [
          "p12",
          "p13",
          "p23"
        ],
        "passed": true
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 11.124200826000106,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 3.475869698000224,
      "evidence": {
        "20261006": {
          "windows": 6,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        },
        "20261007": {
          "windows": 6,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        },
        "20261008": {
          "windows": 6,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        }
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.03876347200002783,
      "evidence": {
        "expected": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "observed": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "h5py": "3.12.1",
        "counts": {
          "opens": 1,
          "gets": 0,
          "closes": 1,
          "truth_gate": {
            "split": "synthetic"
          },
          "opened_at": "2026-11-20T01:34:11+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.2556120730000657,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "失败",
      "error": "ValueError: injected g",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "4d61dcc62086a24e605e60e1fa54563322be3fd824a86ff0b6eda14d480e3491",
        "bindings_sha256": "a474a9b3ec57fcbc5404d32f48b4efe381fe56bf0fa2daa0d3396d3a7de80ce6",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "未执行：先前步骤停止"
    },
    "i": {
      "status": "未执行：先前步骤停止"
    },
    "j": {
      "status": "未执行：先前步骤停止"
    }
  },
  "passed": false,
  "paused_training": false,
  "ended": "2026-11-20T01:34:11+08:00",
  "truth_sentinel_calls": 0
}
