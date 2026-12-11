# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-19T19:56:36+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 46.82157322099988,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "aca4f45db70dbd3da6a0e9c2a728087e8161d4c5c2d1661bb8e78cf2d9326815",
          "cl286_preflight.py": "da3ecd11abeac4e241a5905bf19567662fc9fb3b90f82b5418b0e24b2d42da02",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "3a00a2882ffc67a1af9c0df3af91dda0172d5d32b3f50c6134ffb73f5de3b07f",
          "cl286_truth.py": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
          "config.json": "fd104ed613802a072505d1bcec8b054e9e5f21db6f64bb706ea0f40292cb3970"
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
      "seconds": 1.04715249700007,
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
      "seconds": 11.11736408999991,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      }
    },
    "d": {
      "status": "通过",
      "seconds": 2.0342829280000387,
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
      "seconds": 0.5513299280000865,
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
          "opened_at": "2026-11-19T19:57:40+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.40210116000002927,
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
      "seconds": 4.587853048999932,
      "evidence": [
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/run",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95153790976,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95153807360,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95153803264,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95153799168,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95153799168,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        }
      ]
    },
    "h": {
      "status": "通过",
      "seconds": 46.40006667600005,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "t1": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 58056704,
            "role": "baseline",
            "seconds": 2.9747339699999884,
            "status": "completed",
            "written_bytes": 15292
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58056704,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T19:58:01+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/signed.md",
              "freeze_sha256": "34ef7db17b0b346a12f7e2be5c2276e2cd499ee416bfe2f7df258a38078d7301",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 6,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-19T19:57:58+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "9e9625a23711ee190e0ccb33f637344f50cc2a215eadaa1ad25a1dafc73d578e",
              "split": "synthetic",
              "start": "2026-11-19T19:57:56+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 6.030342314999871,
            "status": "completed",
            "written_bytes": 7530
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58056704,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T19:58:11+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/signed.md",
              "freeze_sha256": "34ef7db17b0b346a12f7e2be5c2276e2cd499ee416bfe2f7df258a38078d7301",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 7,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-19T19:58:09+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "9e9625a23711ee190e0ccb33f637344f50cc2a215eadaa1ad25a1dafc73d578e",
              "split": "synthetic",
              "start": "2026-11-19T19:58:07+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 4.945299845999898,
            "status": "completed",
            "written_bytes": 21301
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58056704,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
              "end": "2026-11-19T19:58:21+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/signed.md",
              "freeze_sha256": "34ef7db17b0b346a12f7e2be5c2276e2cd499ee416bfe2f7df258a38078d7301",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 0,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 7,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "9e9625a23711ee190e0ccb33f637344f50cc2a215eadaa1ad25a1dafc73d578e",
              "split": "synthetic",
              "start": "2026-11-19T19:58:17+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "cl286_noise_controls_execution/amendment02_work/final/preflight/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 4.960890716999984,
            "status": "stopped",
            "written_bytes": 4957,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58056704,
            "role": "CL168",
            "seconds": 3.5262791420000212,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 98.68584517499903,
        "preflight_parent_peak_rss_bytes": 58056704,
        "estimated_peak_rss_bytes": 116113408,
        "estimated_output_bytes": 180138,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only."
      }
    },
    "i": {
      "status": "通过",
      "seconds": 1.0533000022405759e-05,
      "evidence": {
        "id": "fixture",
        "fixture_ack": true
      }
    },
    "j": {
      "status": "桌面记录",
      "evidence": "desktop.json; read-only power query, no change"
    }
  },
  "passed": true,
  "ended": "2026-11-19T19:58:32+08:00",
  "truth_sentinel_calls": 0
}
