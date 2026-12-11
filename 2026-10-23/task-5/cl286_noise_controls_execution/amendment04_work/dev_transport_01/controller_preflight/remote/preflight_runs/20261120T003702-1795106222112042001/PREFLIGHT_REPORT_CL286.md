# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T003702-1795106222112042001",
  "started": "2026-11-20T00:37:07+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 9.692032069,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "6a00a8e2dfe12bb35df784ae4a7c74faf02186e87a00c7d335878a1659ad7351",
          "cl286_preflight.py": "2a43e131f4612b2ed126634c5af026bacca5d88a6ed1a02644b1443d83160727",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "4ba817dd787080af08938aacca7a4af3b58b6c59b9699bf5c92922b0648ce7f3",
          "config.json": "a866b37f0b902d74561b3879d204842ce58e99c235b48d6e3565e57869b8f31e"
        },
        "day_index_sha256": "1a6fc2d10d6a22fee69df7132b9b9b7a3c93e2bb32645528d2959a6949a8a6fd",
        "development_h5_stat_only": {
          "bytes": 50
        },
        "gates": "verified",
        "seal": "all files hashed"
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 0.2962041899999974,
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
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 6.013830812999998,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 1.3075900840000045,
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
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.8661531229999966,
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
          "opened_at": "2026-11-20T00:37:25+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.15865272799999985,
      "evidence": {
        "cl152_sc": "/mnt/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/scoring.py",
        "cross_desc": "/mnt/d/Codex/2026-10-23/task-5/cl152_seed2_oracle_descriptives/cl152_desc.py",
        "cross_stat": "/mnt/d/Codex/2026-10-23/task-5/cl162_policy_pipeline_code/code/inputs/stat_inference.py",
        "cross_scorer": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/ego_scorer.py",
        "reference": "/mnt/d/Codex/2026-10-23/task-5/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 0.9784439140000032,
      "evidence": [
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/truth_run_01",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote",
          "filesystem": 71,
          "free_bytes": 94839017472,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94838919168,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 94838915072,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0,
          "write_probe_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "通过",
      "seconds": 20.352242571999994,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/expected.txt::/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 53264384,
            "role": "baseline",
            "seconds": 1.9926490439999966,
            "status": "completed",
            "written_bytes": 15566
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 53264384,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/amendment04/cl286_truth.py",
              "driver_sha256": "4ba817dd787080af08938aacca7a4af3b58b6c59b9699bf5c92922b0648ce7f3",
              "end": "2026-11-20T00:37:35+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
              "freeze_signed_at": "test timestamp only",
              "gets": 6,
              "h5_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-20T00:37:34+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "c31996f841b9c5657235cf6826223153534a84817a7f8b7956c5c3b06f5b4e98",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
              "split": "synthetic",
              "start": "2026-11-20T00:37:32+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 3.205552976000007,
            "status": "completed",
            "written_bytes": 23762
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 53264384,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/amendment04/cl286_truth.py",
              "driver_sha256": "4ba817dd787080af08938aacca7a4af3b58b6c59b9699bf5c92922b0648ce7f3",
              "end": "2026-11-20T00:37:37+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
              "freeze_signed_at": "test timestamp only",
              "gets": 7,
              "h5_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-20T00:37:37+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
              "split": "synthetic",
              "start": "2026-11-20T00:37:36+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 1.1219812710000028,
            "status": "completed",
            "written_bytes": 22660
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 53264384,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/amendment04/cl286_truth.py",
              "driver_sha256": "4ba817dd787080af08938aacca7a4af3b58b6c59b9699bf5c92922b0648ce7f3",
              "end": "2026-11-20T00:37:42+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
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
              "source_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
              "split": "synthetic",
              "start": "2026-11-20T00:37:39+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 2.3641952959999983,
            "status": "stopped",
            "written_bytes": 5494,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 53264384,
            "role": "CL168",
            "seconds": 1.8907969930000021,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 41.87850028800004,
        "preflight_parent_peak_rss_bytes": 53460992,
        "estimated_peak_rss_bytes": 106725376,
        "estimated_output_bytes": 240210,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/dev_transport_01/controller_preflight/remote/preflight_runs/20261120T003702-1795106222112042001/h_attempts/1795106247043610706-4ec3b4a2efa94e7e94c647b3adecd00a/rehearsal"
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 1.174847124000003,
      "evidence": {
        "at": "2026-11-20T00:37:47+08:00",
        "desktop_checks_passed": true,
        "desktop_sha256": "3b5a6f9ae2faf735935272b527facc3723d2ef8dbd426587a7c1ec46736a45f6",
        "id": "20261120T003702-1795106222112042001",
        "last": 4,
        "nonce": "b99ecef5d18e42978ea5c61cfb2a4e38",
        "sha256": "5d563305d5356ec8813dad2f41272d35e388b443a70efa255338ccadeed078cd"
      },
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "20261120T003702-1795106222112042001",
        "freeze_sha256": "be43cf3550563aea735f31723b4f0db726c55f994a4e7b16da01b0ff785cc9d8",
        "bindings_sha256": "1af324b265230c8e11c877d1f6b21360b3a21a880e3617d44c54526d9cad4054",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "3b5a6f9ae2faf735935272b527facc3723d2ef8dbd426587a7c1ec46736a45f6",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-20T00:37:48+08:00",
  "truth_sentinel_calls": 0
}
