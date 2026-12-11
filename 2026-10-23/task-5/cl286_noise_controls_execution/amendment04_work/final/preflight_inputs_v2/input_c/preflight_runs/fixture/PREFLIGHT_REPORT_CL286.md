# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:17:25+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 34.32142122699997,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "1ad374e7a2685186c3795d775c8b6f565cc8d1d1a38d7f218e18eb2f2d5f1330"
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
        "freeze_sha256": "cdf73f028235ebd939aa34424ab8872da76fc3de985a3ecae855db31a8c5d178",
        "bindings_sha256": "b17257eb2ffc23a730857fcc5bb4dac9fe03723be72d782bf363ac8fecef85bf",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.6719673959999,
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
        "freeze_sha256": "cdf73f028235ebd939aa34424ab8872da76fc3de985a3ecae855db31a8c5d178",
        "bindings_sha256": "b17257eb2ffc23a730857fcc5bb4dac9fe03723be72d782bf363ac8fecef85bf",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "失败",
      "error": "ValueError: w0: prediction dtype",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "cdf73f028235ebd939aa34424ab8872da76fc3de985a3ecae855db31a8c5d178",
        "bindings_sha256": "b17257eb2ffc23a730857fcc5bb4dac9fe03723be72d782bf363ac8fecef85bf",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "未执行：先前步骤停止"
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
  "ended": "2026-11-20T01:18:02+08:00",
  "truth_sentinel_calls": 0
}
