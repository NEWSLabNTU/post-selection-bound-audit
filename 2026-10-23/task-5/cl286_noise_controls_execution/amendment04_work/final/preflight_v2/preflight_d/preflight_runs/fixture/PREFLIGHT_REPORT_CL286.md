# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:29:50+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 15.034433760999946,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "f66021342f74f84134fedb4ffcebd34fd134f1dd31d49252d6dfc30769bec13e"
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
        "freeze_sha256": "3f53550afe3d7d6a127eb0e38d86af49bcdebe32c66ea2f3429ac8fd6cf77c71",
        "bindings_sha256": "29480183c3c52f9c3d5c742a48147b4e8432ded9b0bac071da193531f2318f5a",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.30978944700018474,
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
        "freeze_sha256": "3f53550afe3d7d6a127eb0e38d86af49bcdebe32c66ea2f3429ac8fd6cf77c71",
        "bindings_sha256": "29480183c3c52f9c3d5c742a48147b4e8432ded9b0bac071da193531f2318f5a",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 6.8589244509998935,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "3f53550afe3d7d6a127eb0e38d86af49bcdebe32c66ea2f3429ac8fd6cf77c71",
        "bindings_sha256": "29480183c3c52f9c3d5c742a48147b4e8432ded9b0bac071da193531f2318f5a",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "失败",
      "error": "ValueError: injected d",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "3f53550afe3d7d6a127eb0e38d86af49bcdebe32c66ea2f3429ac8fd6cf77c71",
        "bindings_sha256": "29480183c3c52f9c3d5c742a48147b4e8432ded9b0bac071da193531f2318f5a",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "未执行：先前步骤停止"
    },
    "f": {
      "status": "未执行：先前步骤停止"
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
  "ended": "2026-11-20T01:30:13+08:00",
  "truth_sentinel_calls": 0
}
