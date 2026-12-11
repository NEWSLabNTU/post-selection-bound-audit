# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:15:28+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 44.795638228999906,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "e562df6dd0659dbcb0ed7732797c4c75e355582931774ae244ae3b92b28778da"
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
        "freeze_sha256": "ddb69d84eb1111be9edfde229ed6cd532722a105f822ad8423aa3dc268e4b97e",
        "bindings_sha256": "92f297276aad8a2ef48b4a89245bb80554bb4ab1b46bc49ac8a006988967fbd5",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "失败",
      "error": "ValueError: CL168 pre-write permission unresolved: missing authority",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ddb69d84eb1111be9edfde229ed6cd532722a105f822ad8423aa3dc268e4b97e",
        "bindings_sha256": "92f297276aad8a2ef48b4a89245bb80554bb4ab1b46bc49ac8a006988967fbd5",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "未执行：先前步骤停止"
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
  "ended": "2026-11-20T01:16:15+08:00",
  "truth_sentinel_calls": 0
}
