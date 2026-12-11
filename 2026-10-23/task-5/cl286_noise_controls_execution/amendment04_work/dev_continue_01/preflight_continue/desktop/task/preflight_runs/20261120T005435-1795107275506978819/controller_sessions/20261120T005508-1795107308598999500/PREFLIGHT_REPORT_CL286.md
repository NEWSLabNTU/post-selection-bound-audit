# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T005435-1795107275506978819",
  "started": "2026-11-20T00:55:16+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "evidence": {
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "2303ca6eba07d55a98b12cf5d1cb24ebb233ed30cf38a35a98e73105c012bfa5",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
          "config.json": "45946c2d0d1db208090a85d96028959105b3a0cbe8984086d92eec7babc726ac"
        },
        "seal": "all files hashed"
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 19.884390663999994,
      "status": "通过"
    },
    "b": {
      "evidence": {
        "pairs": [
          "p12",
          "p13",
          "p23"
        ],
        "passed": true,
        "seeds": [
          "20261006",
          "20261007",
          "20261008"
        ]
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 0.26608450899999525,
      "status": "通过"
    },
    "c": {
      "evidence": {
        "cache": 7,
        "formal": 21,
        "n2": 42,
        "noise": 144
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 4.061157103999989,
      "status": "通过"
    },
    "d": {
      "evidence": {
        "20261006": {
          "historical_scorer": "查不到",
          "max_abs_difference_mm": 0.0,
          "windows": 6
        },
        "20261007": {
          "historical_scorer": "查不到",
          "max_abs_difference_mm": 0.0,
          "windows": 6
        },
        "20261008": {
          "historical_scorer": "查不到",
          "max_abs_difference_mm": 0.0,
          "windows": 6
        }
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 1.0195475409999801,
      "status": "通过"
    },
    "e": {
      "evidence": {
        "counts": {
          "closes": 1,
          "gets": 0,
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "opened_at": "2026-11-20T00:55:07+08:00",
          "opens": 1,
          "truth_gate": {
            "split": "synthetic"
          },
          "unique_windows": 0
        },
        "expected": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "h5py": "3.12.1",
        "observed": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 0.5074363359999836,
      "status": "通过"
    },
    "f": {
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 0.13752303100000063,
      "status": "通过"
    },
    "g": {
      "evidence": [
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote",
          "filesystem": 71,
          "free_bytes": 94775316480,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/truth_run_01",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261007/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94775308288,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261008/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819"
        }
      ],
      "identity": {
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "mode": "preflight",
        "run_id": "20261120T005435-1795107275506978819"
      },
      "seconds": 0.6911971700000095,
      "status": "通过"
    },
    "h": {
      "status": "通过",
      "seconds": 22.696171056000026,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 41869312,
            "role": "baseline",
            "seconds": 2.9784985929999834,
            "status": "completed",
            "written_bytes": 15560
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41521152,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T00:55:29+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
              "freeze_signed_at": "test timestamp only",
              "gets": 6,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-20T00:55:27+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "c31996f841b9c5657235cf6826223153534a84817a7f8b7956c5c3b06f5b4e98",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
              "split": "synthetic",
              "start": "2026-11-20T00:55:25+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 3.9620952280000097,
            "status": "completed",
            "written_bytes": 24540
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41811968,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T00:55:32+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
              "freeze_signed_at": "test timestamp only",
              "gets": 7,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-20T00:55:32+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
              "split": "synthetic",
              "start": "2026-11-20T00:55:31+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 1.5850439859999597,
            "status": "completed",
            "written_bytes": 23084
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41988096,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T00:55:36+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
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
              "source_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
              "split": "synthetic",
              "start": "2026-11-20T00:55:35+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 2.1822846419999564,
            "status": "stopped",
            "written_bytes": 5936,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41766912,
            "role": "CL168",
            "seconds": 1.4386048729999743,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 43.12188668999937,
        "preflight_parent_peak_rss_bytes": 41287680,
        "estimated_peak_rss_bytes": 83275776,
        "estimated_output_bytes": 247740,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_continue_01/preflight_continue/remote/preflight_runs/20261120T005435-1795107275506978819/h_attempts/1795107318696374279-2473b0ba97614588a629f9e7f7210e67/rehearsal"
      },
      "identity": {
        "run_id": "20261120T005435-1795107275506978819",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 2.390821480999989,
      "evidence": {
        "at": "2026-11-20T00:55:42+08:00",
        "desktop_checks_passed": true,
        "desktop_sha256": "f538320b1ee09627c735155c521c0548cfce14fcda659a00b4d2f413ba6b1033",
        "id": "20261120T005435-1795107275506978819",
        "last": 4,
        "nonce": "f1c303d5cd3e489a8bdaa38a72d95269",
        "sha256": "5d563305d5356ec8813dad2f41272d35e388b443a70efa255338ccadeed078cd"
      },
      "identity": {
        "run_id": "20261120T005435-1795107275506978819",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "20261120T005435-1795107275506978819",
        "freeze_sha256": "036304e1aecc5424d2fb6a345ed13bff920debb06a6e5b3906d96f9945b26bff",
        "bindings_sha256": "38ff051da0864e87528d35cde6b5f2776ee2dab91d5a98b7426273056c8064d9",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "f538320b1ee09627c735155c521c0548cfce14fcda659a00b4d2f413ba6b1033",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-20T00:55:43+08:00",
  "truth_sentinel_calls": 0
}
