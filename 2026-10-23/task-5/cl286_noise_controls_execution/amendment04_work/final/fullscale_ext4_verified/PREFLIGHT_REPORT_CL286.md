# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T011044-1795108244358628294",
  "started": "2026-11-20T01:10:51+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 48.60074042600013,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "b06c99fa275e65a5b1e92d4efd4b93a72daacf73848429e017be69016ea06aed"
        },
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "seal": "all files hashed"
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 1.4101293319999968,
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
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 136.4334619629999,
      "evidence": {
        "formal": 8745,
        "noise": 58920,
        "n2": 17490,
        "cache": 2915
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 127.88848996000002,
      "evidence": {
        "20261006": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        },
        "20261007": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        },
        "20261008": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": "查不到"
        }
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 1.522198107000122,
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
          "opened_at": "2026-11-20T01:16:08+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.47024821000013617,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 0.011681376000069577,
      "evidence": [
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/truth_run_01",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261007/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/0",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1/scoring",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1/desc",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1/staging",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1/authorized-out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1/out",
          "existing": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261008/1",
          "filesystem": 2096,
          "free_bytes": 974537236480,
          "free_inodes": 66779005,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "通过",
      "seconds": 277.49202592000006,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/expected.txt::/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/expected.txt::/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 117395456,
            "role": "baseline",
            "seconds": 41.29458326300005,
            "status": "completed",
            "written_bytes": 5938612
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 107335680,
            "receipt": {
              "authorities": [],
              "cache": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:19:37+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
              "freeze_signed_at": "test timestamp only",
              "gets": 2455,
              "h5_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1/20261006/0/INDEX.jsonl": "eadd15524730bc03ee077fd648441285c84ef74ac30f2c9f0df70c596b02836c",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1/20261006/1/INDEX.jsonl": "04613f6b57333c527a8d4f763e6da382543ccad5db521a9e12fdc7dff1e50e52",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1/20261006/2/INDEX.jsonl": "0e2a5ded6d46095a96c9e15fae20b4d091568d791b3b677bd100541e818f0c6c",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1/20261006/3/INDEX.jsonl": "f6c692fae5bd3da3f3d64f81be5d3e75c71e8c678c77533ad3a64c694276112d",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1b/20261006/0/INDEX.jsonl": "c011829953c09f469875a620eb80d6fb058f93ecdab5cb9b2bb6b61a9179c121",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1b/20261006/1/INDEX.jsonl": "6fb447412028af559ea61e2c7b8273a110606ef3aaeec14205fbbbe8bee9e1b2",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1b/20261006/2/INDEX.jsonl": "1e3812bc80df85bcca91f2a1824bd2bd99fe4dd029d9130749e4746ebccc46de",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N1b/20261006/3/INDEX.jsonl": "e76dd88a3def6e0d80ea543768c4bc11730aa9c879f6d18354af83e63efe0b89",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/LEDGER.jsonl": "b3f8596956a4ffe05a3473ad4f12bff69c62c0c74551e4d9c80d5ee82e5e5d3c"
              },
              "kind": "合成，不是结果",
              "last_window": "w2454",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-20T01:16:58+08:00",
              "opens": 1,
              "planned_windows": 2455,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "734881350da98afa6403b3a86d1e6234b8b0fef6a53e8655bfc18e3622b5110c",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
              "split": "synthetic",
              "start": "2026-11-20T01:16:56+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 2455,
              "unlock": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 166.96437383199986,
            "status": "completed",
            "written_bytes": 6279162
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 124170240,
            "receipt": {
              "authorities": [],
              "cache": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:20:27+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
              "freeze_signed_at": "test timestamp only",
              "gets": 2915,
              "h5_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "41a2a10819f995df27afe4d1b8b12e0fd73ea5b7a39e05d7d054ad2314d57dcf",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/LEDGER.jsonl": "b3f8596956a4ffe05a3473ad4f12bff69c62c0c74551e4d9c80d5ee82e5e5d3c"
              },
              "kind": "合成，不是结果",
              "last_window": "w2914",
              "opened_at": "2026-11-20T01:19:46+08:00",
              "opens": 1,
              "planned_windows": 2915,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "5c468e44c81ef605621156c74a955010453975a137c11b32381a89fc977811bb",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "8813cee768279fefa29f21350d753d14bc55d80046a916a86c57f0c757eb8256",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "1eff580e28ac0ff6abc010efc9b4eb7e25757faf967ef849e40362c865f22e67"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
              "split": "synthetic",
              "start": "2026-11-20T01:19:45+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 2915,
              "unlock": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 42.2129548559999,
            "status": "completed",
            "written_bytes": 5940420
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 82141184,
            "receipt": {
              "authorities": [],
              "cache": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:20:39+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=2455, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "41a2a10819f995df27afe4d1b8b12e0fd73ea5b7a39e05d7d054ad2314d57dcf",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/ledger/LEDGER.jsonl": "b3f8596956a4ffe05a3473ad4f12bff69c62c0c74551e4d9c80d5ee82e5e5d3c"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 2915,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "d3acc23e2b1c5826307c0675863be2ec177f89c269d0afce130ba51b8f0fc03b",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
              "split": "synthetic",
              "start": "2026-11-20T01:20:31+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 8.960053130999995,
            "status": "stopped",
            "written_bytes": 5261,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 82141184,
            "role": "CL168",
            "seconds": 3.7724870990000454,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 830.5660920119992,
        "preflight_parent_peak_rss_bytes": 82141184,
        "estimated_peak_rss_bytes": 206311424,
        "estimated_output_bytes": 54511572,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/tmp/cl286_amendment04_tests/fullscale_20261120T010348/fullscale_disconnect/remote/preflight_runs/20261120T011044-1795108244358628294/h_attempts/1795108568861343933-84ffc79d123848c99d5a1b842467a561/rehearsal"
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 2.9347970809999424,
      "evidence": {
        "at": "2026-11-20T01:20:46+08:00",
        "desktop_checks_passed": true,
        "desktop_sha256": "daebd96c4c2bdcf3e7ddbbc81287d644f5ca609b327955dcb9b6e3de6158259f",
        "id": "20261120T011044-1795108244358628294",
        "last": 4,
        "nonce": "fc48c8a000184f139249c37a09651fd6",
        "sha256": "5d563305d5356ec8813dad2f41272d35e388b443a70efa255338ccadeed078cd"
      },
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "20261120T011044-1795108244358628294",
        "freeze_sha256": "18e3d09eaef23a27786f1c3e4db40e9d7952bd442d55ce7587f8d4d57c4a1e89",
        "bindings_sha256": "aeea7ef182093e0da6c4d0ea49694b3f7710932600c9de000951b11ac733b073",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "daebd96c4c2bdcf3e7ddbbc81287d644f5ca609b327955dcb9b6e3de6158259f",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-20T01:20:49+08:00",
  "truth_sentinel_calls": 0
}
