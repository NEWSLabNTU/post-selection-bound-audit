# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T005827-1795107507006815441",
  "started": "2026-11-20T00:59:48+08:00",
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
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
          "config.json": "c2d6a346e773f04e32229b9c7db5faf16c0357041d112fa8bd6925e29bf9594d"
        },
        "seal": "all files hashed"
      },
      "identity": {
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 35.935699822000004,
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
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 0.6595515999999861,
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
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 11.473353828000029,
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
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 2.2118537750000087,
      "status": "通过"
    },
    "e": {
      "evidence": {
        "counts": {
          "closes": 1,
          "gets": 0,
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "opened_at": "2026-11-20T00:59:26+08:00",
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
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 1.165937590999988,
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
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 0.44089788799999496,
      "status": "通过"
    },
    "g": {
      "evidence": [
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote",
          "filesystem": 71,
          "free_bytes": 94764830720,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/truth_run_01",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764826624,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764822528,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764818432,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764814336,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764814336,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764810240,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764806144,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764802048,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764797952,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764793856,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764793856,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764789760,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764785664,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764781568,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764777472,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764773376,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764769280,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764765184,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764761088,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764756992,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764752896,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764748800,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764744704,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764740608,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764736512,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764732416,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/scoring",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764724224,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/desc",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764580864,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/staging",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764564480,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/authorized-out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        },
        {
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764466176,
          "free_inodes": 1000000,
          "inode_note": "statvfs f_favail",
          "minimum_free_bytes": 0,
          "probe_same_filesystem": true,
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/out",
          "writable": true,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441"
        }
      ],
      "identity": {
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "mode": "preflight",
        "run_id": "20261120T005827-1795107507006815441"
      },
      "seconds": 2.8954992210000796,
      "status": "通过"
    },
    "h": {
      "status": "通过",
      "seconds": 52.803523068000004,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 42016768,
            "role": "baseline",
            "seconds": 2.682496719000028,
            "status": "completed",
            "written_bytes": 15554
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 42463232,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T01:00:09+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
              "freeze_signed_at": "test timestamp only",
              "gets": 6,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-20T01:00:05+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "c31996f841b9c5657235cf6826223153534a84817a7f8b7956c5c3b06f5b4e98",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
              "split": "synthetic",
              "start": "2026-11-20T01:00:02+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 7.553006430999972,
            "status": "completed",
            "written_bytes": 24450
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41861120,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T01:00:20+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
              "freeze_signed_at": "test timestamp only",
              "gets": 7,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-20T01:00:18+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
              "split": "synthetic",
              "start": "2026-11-20T01:00:14+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 6.7395001529999945,
            "status": "completed",
            "written_bytes": 23012
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 42328064,
            "receipt": {
              "authorities": [],
              "cache": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/amendment04/cl286_truth.py",
              "driver_sha256": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
              "end": "2026-11-20T01:00:32+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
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
              "source_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
              "split": "synthetic",
              "start": "2026-11-20T01:00:27+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 6.840531091000003,
            "status": "stopped",
            "written_bytes": 5882,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 41693184,
            "role": "CL168",
            "seconds": 4.243442778000031,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 129.59986342500008,
        "preflight_parent_peak_rss_bytes": 41316352,
        "estimated_peak_rss_bytes": 83779584,
        "estimated_output_bytes": 246714,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441/h_attempts/1795107592216762132-8d6958f7f9f74ecb92a161edfc662ff1/rehearsal"
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 704.355752665,
      "evidence": {
        "at": "2026-11-20T01:12:26+08:00",
        "desktop_checks_passed": true,
        "desktop_sha256": "87fb14a055fa83c368d3a4958c74d841a5654292c4ab5accf3fc7a38fb7a8842",
        "id": "20261120T005827-1795107507006815441",
        "last": 4,
        "nonce": "f36d30b045a4462496656b16fa969e99",
        "sha256": "5d563305d5356ec8813dad2f41272d35e388b443a70efa255338ccadeed078cd"
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "87fb14a055fa83c368d3a4958c74d841a5654292c4ab5accf3fc7a38fb7a8842",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-20T01:12:29+08:00",
  "truth_sentinel_calls": 0
}
