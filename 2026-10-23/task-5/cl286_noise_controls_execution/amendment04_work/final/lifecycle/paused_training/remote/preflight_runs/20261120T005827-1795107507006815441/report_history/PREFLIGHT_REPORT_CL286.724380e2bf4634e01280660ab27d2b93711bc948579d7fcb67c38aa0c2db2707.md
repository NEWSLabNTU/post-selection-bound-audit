# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T005827-1795107507006815441",
  "started": "2026-11-20T00:58:33+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 35.935699822000004,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "98b445c19d651547571b07d9fecc92f765113ba01b9cf7385a9d69ff71596d30",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "f44700b82cdb9090e39ede8e7be186996314fb0e1b8f2cd256925d809486dce4",
          "config.json": "c2d6a346e773f04e32229b9c7db5faf16c0357041d112fa8bd6925e29bf9594d"
        },
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "seal": "all files hashed"
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.6595515999999861,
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
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 11.473353828000029,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 2.2118537750000087,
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
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 1.165937590999988,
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
          "opened_at": "2026-11-20T00:59:26+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.44089788799999496,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 2.8954992210000796,
      "evidence": [
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/truth_run_01",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote",
          "filesystem": 71,
          "free_bytes": 94764830720,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764826624,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764822528,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764818432,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764814336,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94764814336,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764810240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764806144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764802048,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764797952,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94764793856,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764793856,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764789760,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764785664,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764781568,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94764777472,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764773376,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764769280,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764765184,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764761088,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94764756992,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764752896,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764748800,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764744704,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764740608,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94764736512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764732416,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764724224,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764580864,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764564480,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94764466176,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/final/lifecycle/paused_training/remote/preflight_runs/20261120T005827-1795107507006815441",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "等待训练结束",
      "error": "TrainingEpochPause: synthetic active training epoch exceeds 30 minutes",
      "identity": {
        "run_id": "20261120T005827-1795107507006815441",
        "freeze_sha256": "5053911c700d121b1edfa11c815bf7db4612370725d95744914be682b717dbcd",
        "bindings_sha256": "370cebc7252c7c6c5ecc1951657cb883ebdac2c717b2424cd07fcbc45198d875",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "未执行：先前步骤停止"
    },
    "j": {
      "status": "未执行：先前步骤停止"
    }
  },
  "passed": false,
  "paused_training": true,
  "ended": "2026-11-20T00:59:30+08:00",
  "truth_sentinel_calls": 0
}
