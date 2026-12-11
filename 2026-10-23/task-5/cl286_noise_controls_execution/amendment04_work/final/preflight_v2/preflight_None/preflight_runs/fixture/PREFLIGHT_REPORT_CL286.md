# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-20T01:25:56+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 26.411538027000006,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
          "config.json": "5dc8a27d35c65abcf1ce3672834ebaf2a817a8f535e46269ff0530973f8cfb8d"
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
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.3436732500003927,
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
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 4.795986595000159,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 1.151186162999693,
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
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.3769872740003848,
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
          "opened_at": "2026-11-20T01:26:30+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.16799333999961163,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 2.2861887889998798,
      "evidence": [
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/run",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None",
          "filesystem": 71,
          "free_bytes": 94553468928,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94553468928,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94553358336,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94553358336,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94553358336,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94553354240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94553350144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "通过",
      "seconds": 29.75134019500001,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 58929152,
            "role": "baseline",
            "seconds": 1.9313023579998116,
            "status": "completed",
            "written_bytes": 15360
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58929152,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:26:44+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/signed.md",
              "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 6,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-20T01:26:41+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "c31996f841b9c5657235cf6826223153534a84817a7f8b7956c5c3b06f5b4e98",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
              "split": "synthetic",
              "start": "2026-11-20T01:26:40+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 4.466355773000032,
            "status": "completed",
            "written_bytes": 24170
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58929152,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:26:50+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/signed.md",
              "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 7,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-20T01:26:48+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
              "split": "synthetic",
              "start": "2026-11-20T01:26:47+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 3.3028551460001836,
            "status": "completed",
            "written_bytes": 22210
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58929152,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04/cl286_truth.py",
              "driver_sha256": "b6cf5abbbb15d9a7218f082d1776ad822d68f84288c24e086d869dd465aa8cec",
              "end": "2026-11-20T01:26:57+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/signed.md",
              "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 0,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 7,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "d3acc23e2b1c5826307c0675863be2ec177f89c269d0afce130ba51b8f0fc03b",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
              "split": "synthetic",
              "start": "2026-11-20T01:26:54+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 3.9425350480000816,
            "status": "stopped",
            "written_bytes": 5662,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58929152,
            "role": "CL168",
            "seconds": 1.818948698999975,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 67.78510067700154,
        "preflight_parent_peak_rss_bytes": 58929152,
        "estimated_peak_rss_bytes": 117858304,
        "estimated_output_bytes": 239742,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/preflight_v2/preflight_None/preflight_runs/fixture/rehearsal"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 1.5392000022984575e-05,
      "evidence": {
        "id": "fixture",
        "fixture_ack": true,
        "desktop_checks_passed": true,
        "desktop_sha256": "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
      },
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "fixture",
        "freeze_sha256": "ed2b95233a0c31f1085f84d7f9fdfa1e5044029346d8996a2821b801485cf13c",
        "bindings_sha256": "6fbbad143a18c0400a66da2e6fa931da776e28c11199679fd80fa7eb3ef22b59",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-20T01:27:03+08:00",
  "truth_sentinel_calls": 0
}
