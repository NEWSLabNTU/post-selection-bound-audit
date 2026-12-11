# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261119T200001-1795089601043452272",
  "started": "2026-11-19T20:00:07+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 24.607135192999976,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "21bffb2eb35984640aab81aa40ea7bbbf06de63544afdad54cc19c5eabba313e",
          "cl286_preflight.py": "5ce3b01fec1f45567f748f1bbeefeac6fc9b5b229066975708210fd83d6d1568",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "3a00a2882ffc67a1af9c0df3af91dda0172d5d32b3f50c6134ffb73f5de3b07f",
          "cl286_truth.py": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
          "config.json": "88cfd1a57944a7edb524e4ea849e83df0f7a9a8cb5e8f5f923a10cf1a54e6f3f"
        },
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "seal": "all files hashed"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.5316257119998227,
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
      }
    },
    "c": {
      "status": "通过",
      "seconds": 7.033374957999968,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      }
    },
    "d": {
      "status": "通过",
      "seconds": 0.8828883640001095,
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
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.3012920959999974,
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
          "opened_at": "2026-11-19T20:00:43+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.11131989599994085,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 1.6961283380001078,
      "evidence": [
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/truth_run_01",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote",
          "filesystem": 71,
          "free_bytes": 95143641088,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95143784448,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95143796736,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95143796736,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95143796736,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95143796736,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95143792640,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95143788544,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95143784448,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95143784448,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95143784448,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95143784448,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95143780352,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95143780352,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95143780352,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95143780352,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95143763968,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95143763968,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95143763968,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95143911424,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95143968768,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95144017920,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95144050688,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95144095744,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95144144896,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95144173568,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272",
          "inode_note": "statvfs f_favail"
        }
      ]
    },
    "h": {
      "status": "通过",
      "seconds": 36.66477445999999,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/score/actions.csv",
              "t1": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 52916224,
            "role": "baseline",
            "seconds": 3.693569097999898,
            "status": "completed",
            "written_bytes": 15376
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52916224,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T20:01:00+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "d3d87a0f64fe3af2af1254766758ed08543e14f77a9ca122c64aafe9509bb35c",
              "freeze_signed_at": "test timestamp only",
              "gets": 6,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-19T20:00:57+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "e836198dc533d123a73ca2562b139ce7cad2e21a1d8a73bff632c27ab0b65344",
              "split": "synthetic",
              "start": "2026-11-19T20:00:55+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 5.330934418999959,
            "status": "completed",
            "written_bytes": 8074
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52916224,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T20:01:07+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "d3d87a0f64fe3af2af1254766758ed08543e14f77a9ca122c64aafe9509bb35c",
              "freeze_signed_at": "test timestamp only",
              "gets": 7,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-19T20:01:06+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/preflight_runs/20261119T200001-1795089601043452272/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "e836198dc533d123a73ca2562b139ce7cad2e21a1d8a73bff632c27ab0b65344",
              "split": "synthetic",
              "start": "2026-11-19T20:01:03+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 3.741847567999912,
            "status": "completed",
            "written_bytes": 21929
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52916224,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T20:01:14+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "d3d87a0f64fe3af2af1254766758ed08543e14f77a9ca122c64aafe9509bb35c",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 7,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "e836198dc533d123a73ca2562b139ce7cad2e21a1d8a73bff632c27ab0b65344",
              "split": "synthetic",
              "start": "2026-11-19T20:01:10+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/controller/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 4.5549350080000295,
            "status": "stopped",
            "written_bytes": 5333,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52916224,
            "role": "CL168",
            "seconds": 2.8898880780000127,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 83.1128271809996,
        "preflight_parent_peak_rss_bytes": 52916224,
        "estimated_peak_rss_bytes": 105832448,
        "estimated_output_bytes": 187794,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only."
      }
    },
    "i": {
      "status": "失败",
      "error": "ValueError: desktop capacity/power evidence acknowledgement missing"
    },
    "j": {
      "status": "未执行：先前步骤停止"
    }
  },
  "passed": false,
  "ended": "2026-11-19T20:01:21+08:00",
  "truth_sentinel_calls": 0
}
