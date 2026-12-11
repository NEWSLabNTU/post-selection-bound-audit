# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:31:40+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 13.97180857100011,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "ed47d0ef2449e8c3bc022cd1895c4c2431de69b482e5846ffd0351a6183e0728"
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
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.712411498000165,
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
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 4.301869452000119,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 1.0877860850000616,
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
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.021745561999978236,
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
          "opened_at": "2026-11-20T01:32:01+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "失败",
      "error": "ValueError: injected f",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "f60a8cf40211f541e54f5d5ef57b1e19c44320bc86650cec3b7040987008697c",
        "bindings_sha256": "71739bbb61987a2ecba28b85cb0df3fa493ff6ab85531b9116aa3e19320f3eb6",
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
  "ended": "2026-11-20T01:32:01+08:00",
  "truth_sentinel_calls": 0
}
