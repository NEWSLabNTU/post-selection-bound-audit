# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:23:01+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 35.78556161300003,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "17b95c0dcc656a69da306c8664f7ebb88c0d94928698c30b68a8f2b1d021a290"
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
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.792795033999937,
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
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 6.877756857999884,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 1.7347289540000475,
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
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.05081864399994629,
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
          "opened_at": "2026-11-20T01:23:48+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "失败",
      "error": "ValueError: cl131.scoring: resolved import differs from /mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py.wrong",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "e4de5de1ef21c8f9650903b5013e06bdf49c8a15050da14559b8a34de529c646",
        "bindings_sha256": "04aa2a0364b74a106ddda6581a5466192cb15dd1f319da1b8a4dd1b7acc36fea",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "未执行：先前步骤停止"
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
  "ended": "2026-11-20T01:23:48+08:00",
  "truth_sentinel_calls": 0
}
