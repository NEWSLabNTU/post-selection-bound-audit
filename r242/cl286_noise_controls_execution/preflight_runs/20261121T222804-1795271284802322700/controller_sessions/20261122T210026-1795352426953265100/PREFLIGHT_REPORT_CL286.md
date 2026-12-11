# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261121T222804-1795271284802322700",
  "started": "2026-11-21T22:28:08+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 11582.74730076082,
      "evidence": {
        "manifest": {
          "authority/CODE_FREEZE_CL286.md": "c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f",
          "authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
          "authority/RULINGS_2026-11-19_1658_addendum03_freeze.md": "e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc",
          "authority/SPEC_CL286_AMENDMENT_01_v1_0.md": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_constructed.py": "f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba",
          "cl286_controller.py": "b9c95f822a0aff00e7731a76083affd74e0c7f66ecbeaa43fafa8120b5e3cf2f",
          "cl286_preflight.py": "86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "b741787dcda70319239c00d2103a10e49d2def738079eee81e4e762964e1129d",
          "config.json": "140d468b76b0cb0462d35057f61bb10228c8d9b2b03622bbe3b88d81919008b8",
          "vendor/cl168_cross.py": "ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902",
          "vendor/wrap_cl168.py": "2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301"
        },
        "day_index_sha256": "021077b7a2780dfa3b0ea944ba346293ca42495619184fbba0d9e6538fdf3fd9",
        "development_h5_stat_only": {
          "bytes": 23043800111
        },
        "gates": "verified",
        "seal": "all files hashed"
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 68.10773877613246,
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
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 8891.637009903789,
      "evidence": {
        "formal": 8745,
        "noise": 58920,
        "n2": 17490,
        "cache": 2915
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 2770.533509749919,
      "evidence": {
        "20261006": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record.",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "entry": "cl131.scoring.score_window",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl182_seed1_scoring_store_b6/REPORT_CL182.md",
            "source_lines": "13,27,30,33-35",
            "source_sha256": "9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79"
          }
        },
        "20261007": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record.",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "entry": "cl131.scoring.score_window",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl151_seed2_dev_scoring/REPORT_CL151.md",
            "source_lines": "4,44,48-55",
            "source_sha256": "94d77ab9f065f38fdec9d0881fa837686654a753d7c290fb15b29efcd4061f36"
          }
        },
        "20261008": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record.",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "entry": "cl131.scoring.score_window",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl167_seed3_scoring_and_descriptives/REPORT_CL167.md",
            "source_lines": "25-27",
            "source_sha256": "206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35"
          }
        }
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.21547572128474712,
      "evidence": {
        "expected": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "observed": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
        "h5py": "3.16.0",
        "counts": {
          "opens": 1,
          "gets": 0,
          "closes": 1,
          "truth_gate": {
            "split": "synthetic"
          },
          "opened_at": "2026-11-22T04:56:45+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.35116450767964125,
      "evidence": {
        "cl152_sc": "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py",
        "cross_desc": "/home/thsxw/cl131/cl168_cross_seed/cl152_desc.py",
        "cross_stat": "/home/thsxw/cl131/cl168_cross_seed/stat_inference.py",
        "cross_scorer": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py",
        "reference": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 0.06810131762176752,
      "evidence": [
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_execution",
          "filesystem": 2065,
          "free_bytes": 4629980712960,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4629980712960,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4629980708864,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4629980708864,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4629980704768,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4629980704768,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4629980700672,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4629980700672,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4629980696576,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4629980696576,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4629980692480,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4629980692480,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4629980688384,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4629980688384,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4629980684288,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4629980684288,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4629980680192,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4629980680192,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4629980676096,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4629980676096,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4629980672000,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4629980672000,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4629980667904,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4629980667904,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4629980663808,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4629980663808,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4629980659712,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4629980655616,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4629980655616,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4629980651520,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4629980651520,
          "free_inodes": 234502498,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "通过",
      "seconds": 7881.219423876144,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/expected.txt::/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/score/actions.csv",
              "t1": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/expected.txt::/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 1794871296,
            "role": "baseline",
            "seconds": 636.5329923843965,
            "status": "completed",
            "written_bytes": 475238629
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 201945088,
            "receipt": {
              "authorities": [
                {
                  "name": "冻结登记",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
                  "sha256": "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79",
                  "signed_at": "2026-11-18T13:54:00+08:00"
                },
                {
                  "name": "补充说明 01",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md",
                  "sha256": "ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89",
                  "signed_at": "2026-11-18T15:43:00+08:00"
                },
                {
                  "name": "补充说明 02",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md",
                  "sha256": "9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820",
                  "signed_at": "2026-11-18T16:38:00+08:00"
                },
                {
                  "name": "补充说明 03",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md",
                  "sha256": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "规格 v0.3",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_v0_3.md",
                  "sha256": "4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7",
                  "signed_at": "源文件无独立签署时刻；2026-11-18 执行派发引用"
                },
                {
                  "name": "修订规格 v1.0",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_AMENDMENT_01_v1_0.md",
                  "sha256": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "修订 02 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_AMENDMENT_02_DISPATCH.md",
                  "sha256": "7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43",
                  "signed_at": "2026-11-19，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "修订 01 冻结",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/CODE_FREEZE_CL286_AMENDMENT_01.md",
                  "sha256": "066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d",
                  "signed_at": "2026-11-19T17:52:27.5256781+08:00"
                },
                {
                  "name": "原执行派发 A",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_A.md",
                  "sha256": "b98959d716d747a7afeb3e32010140bd99d8ed706005d8b1affdd17063264523",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原执行派发 B",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_B.md",
                  "sha256": "26a0a392ca1f3a37134c279e0d7c4b6286587da60a1d32f1a763632911e2ad89",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原始规格派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/DISPATCH_CODEX_WRITE_SPEC_CL286.md",
                  "sha256": "e5006265ad4748235b7920ccd2c33b284d3dc2f6a8cc4c4a0818fcc353f6b042",
                  "signed_at": "源文件所记时间；不补造签署时刻"
                },
                {
                  "name": "19:16 等待裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/RULINGS_2026-11-19_1916_cl168_permits_to_round28.md",
                  "sha256": "dac07002f42905083a6e8ad759aa77bc89c70336cb62d09457d43d21a3724082",
                  "signed_at": "2026-11-19T19:16:00+08:00"
                },
                {
                  "name": "CL168 2037 许可裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2037_cl168_permits.md",
                  "sha256": "8ed97f179d0f9b4b34a5a9f1c42e370703fdee7273abb81cfd988e24d5d9ff78",
                  "signed_at": "2026-11-19T20:37:00+08:00"
                },
                {
                  "name": "桌面 2039 门槛裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2039_desktop_free_space.md",
                  "sha256": "f59ea81d6127f3fecf3df6ba3cb0dc85480be378188196b42038a376e02e6fc6",
                  "signed_at": "2026-11-19T20:39:00+08:00"
                },
                {
                  "name": "修订 03 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/PROMPT_CL286_AMENDMENT_03_DISPATCH.md",
                  "sha256": "08ec78c3f6057547b47c8b26646af37ef93ccf0f969c356a48c3ec29ac7c1203",
                  "signed_at": "2026-11-19（UTC+08:00）；源文件未给时分"
                },
                {
                  "name": "修订 04 派发",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/PROMPT_CL286_AMENDMENT_04_DISPATCH.md",
                  "sha256": "25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798",
                  "signed_at": "2026-11-20 00:12 之后（UTC+08:00），源文件未给精确签署时刻"
                },
                {
                  "name": "CL376 传输核对记录",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md",
                  "sha256": "417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a",
                  "signed_at": "2026-11-20 00:07 之后（UTC+08:00），源文件未给精确签署时刻"
                }
              ],
              "cache": "/home/thsxw/cl131/formal_s20261007/cache_v2",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04/cl286_truth.py",
              "driver_sha256": "b741787dcda70319239c00d2103a10e49d2def738079eee81e4e762964e1129d",
              "end": "2026-11-22T06:21:09+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa",
              "freeze_path": "/home/thsxw/cl131/cl286_rehearsal241_03/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 2455,
              "h5_path": "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/home/thsxw/cl131/cl286_noise_controls_data/N1/20261006/0/INDEX.jsonl": "71f66b16d7f701d4907c64f2c78784ed0789783def549533d2a5e7aa02821048",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1/20261006/1/INDEX.jsonl": "ec9557a62be7d505c8c8c2bd792ab4d326ed19dd2e7eebef10707fb7079194ab",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1/20261006/2/INDEX.jsonl": "8697a8449b0578eced9ba771abfc365f089f0b46af6f2c1a30f1c03020f28300",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1/20261006/3/INDEX.jsonl": "b0f0840374ac77869bbb9404049498396aca501abbabe9adc243a87946b6a687",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1b/20261006/0/INDEX.jsonl": "5c6b864616119e9a0ec81037ce1c5b290fd46ed558bf8c6adcc5f9dfad363ed1",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1b/20261006/1/INDEX.jsonl": "7660bd019f031b04c7077d1492ad1a5a033644e85a54d7c018578ef18f01c102",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1b/20261006/2/INDEX.jsonl": "c5d4cbaaed9ec6d84cc26c1ed9305f09adbc7aff791637ea7db9c6df20a1dba3",
                "/home/thsxw/cl131/cl286_noise_controls_data/N1b/20261006/3/INDEX.jsonl": "65188a529c3260c87a06410640fe2c078c2f700821acdd0a2f1a4454340d63be",
                "/home/thsxw/cl131/formal_s20261006/ledger/HEADER.json": "7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491",
                "/home/thsxw/cl131/formal_s20261006/ledger/LEDGER.jsonl": "f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14"
              },
              "kind": "合成，不是结果",
              "last_window": "2021.10.13.19.37.51_veh-28|1634155020000371|ego",
              "observed_h5_sha256": "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa",
              "opened_at": "2026-11-22T05:07:25+08:00",
              "opens": 1,
              "planned_windows": 2455,
              "product_disposition": "A: synthetic scalar continuation payload and reference in the current preflight attempt",
              "products": {},
              "purpose": "scoring",
              "resume_result_sha256": "75f84975d36752627aa2efa68ff66d69c806f61a3f8a239a36c8150674da6032",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
              "split": "dev",
              "start": "2026-11-22T05:07:23+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "registration_sha256": "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd",
                "split": "dev",
                "unlocked": true
              },
              "unique_windows": 2455,
              "unlock": "/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json",
              "unlock_sha256": "a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0"
            },
            "role": "A1",
            "seconds": 4426.6808028956875,
            "status": "completed",
            "written_bytes": 9453032
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 1802125312,
            "receipt": {
              "authorities": [
                {
                  "name": "冻结登记",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
                  "sha256": "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79",
                  "signed_at": "2026-11-18T13:54:00+08:00"
                },
                {
                  "name": "补充说明 01",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md",
                  "sha256": "ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89",
                  "signed_at": "2026-11-18T15:43:00+08:00"
                },
                {
                  "name": "补充说明 02",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md",
                  "sha256": "9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820",
                  "signed_at": "2026-11-18T16:38:00+08:00"
                },
                {
                  "name": "补充说明 03",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md",
                  "sha256": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "规格 v0.3",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_v0_3.md",
                  "sha256": "4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7",
                  "signed_at": "源文件无独立签署时刻；2026-11-18 执行派发引用"
                },
                {
                  "name": "修订规格 v1.0",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_AMENDMENT_01_v1_0.md",
                  "sha256": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "修订 02 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_AMENDMENT_02_DISPATCH.md",
                  "sha256": "7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43",
                  "signed_at": "2026-11-19，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "修订 01 冻结",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/CODE_FREEZE_CL286_AMENDMENT_01.md",
                  "sha256": "066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d",
                  "signed_at": "2026-11-19T17:52:27.5256781+08:00"
                },
                {
                  "name": "原执行派发 A",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_A.md",
                  "sha256": "b98959d716d747a7afeb3e32010140bd99d8ed706005d8b1affdd17063264523",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原执行派发 B",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_B.md",
                  "sha256": "26a0a392ca1f3a37134c279e0d7c4b6286587da60a1d32f1a763632911e2ad89",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原始规格派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/DISPATCH_CODEX_WRITE_SPEC_CL286.md",
                  "sha256": "e5006265ad4748235b7920ccd2c33b284d3dc2f6a8cc4c4a0818fcc353f6b042",
                  "signed_at": "源文件所记时间；不补造签署时刻"
                },
                {
                  "name": "19:16 等待裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/RULINGS_2026-11-19_1916_cl168_permits_to_round28.md",
                  "sha256": "dac07002f42905083a6e8ad759aa77bc89c70336cb62d09457d43d21a3724082",
                  "signed_at": "2026-11-19T19:16:00+08:00"
                },
                {
                  "name": "CL168 2037 许可裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2037_cl168_permits.md",
                  "sha256": "8ed97f179d0f9b4b34a5a9f1c42e370703fdee7273abb81cfd988e24d5d9ff78",
                  "signed_at": "2026-11-19T20:37:00+08:00"
                },
                {
                  "name": "桌面 2039 门槛裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2039_desktop_free_space.md",
                  "sha256": "f59ea81d6127f3fecf3df6ba3cb0dc85480be378188196b42038a376e02e6fc6",
                  "signed_at": "2026-11-19T20:39:00+08:00"
                },
                {
                  "name": "修订 03 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/PROMPT_CL286_AMENDMENT_03_DISPATCH.md",
                  "sha256": "08ec78c3f6057547b47c8b26646af37ef93ccf0f969c356a48c3ec29ac7c1203",
                  "signed_at": "2026-11-19（UTC+08:00）；源文件未给时分"
                },
                {
                  "name": "修订 04 派发",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/PROMPT_CL286_AMENDMENT_04_DISPATCH.md",
                  "sha256": "25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798",
                  "signed_at": "2026-11-20 00:12 之后（UTC+08:00），源文件未给精确签署时刻"
                },
                {
                  "name": "CL376 传输核对记录",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md",
                  "sha256": "417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a",
                  "signed_at": "2026-11-20 00:07 之后（UTC+08:00），源文件未给精确签署时刻"
                }
              ],
              "cache": "/home/thsxw/cl131/formal_s20261007/cache_v2",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04/cl286_truth.py",
              "driver_sha256": "b741787dcda70319239c00d2103a10e49d2def738079eee81e4e762964e1129d",
              "end": "2026-11-22T06:40:13+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa",
              "freeze_path": "/home/thsxw/cl131/cl286_rehearsal241_03/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 2915,
              "h5_path": "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/ledger/HEADER.json": "72926e4c522efeb03c3ec5922657392e6461cfe9dd100054bb5cec5260af35dc",
                "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/ledger/LEDGER.jsonl": "407ccfc378eaaa4045d32fc44740190ffc5b25322fa74da56a2ccfc85c8889f1",
                "/home/thsxw/cl131/formal_s20261006/ledger/HEADER.json": "7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491",
                "/home/thsxw/cl131/formal_s20261006/ledger/LEDGER.jsonl": "f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14"
              },
              "kind": "合成，不是结果",
              "last_window": "2021.10.13.19.37.51_veh-28|1634155020000371|ego",
              "opened_at": "2026-11-22T06:21:12+08:00",
              "opens": 1,
              "planned_windows": 2915,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "2d3c5d90f75e3c1f0488f859b99e65f078ca1c6f6772136cfb79e81608ca8a3c",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "b6b5b8a7bbc6b6515e895e56c1780d2fb5d98d5e94613451d3cfb99cc2c6750b",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "299479919309e6e02b907eaff1ac73d788d5b797ffe1253d31b07fafe2da4a34"
              },
              "purpose": "scoring",
              "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
              "split": "dev",
              "start": "2026-11-22T06:21:11+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "registration_sha256": "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd",
                "split": "dev",
                "unlocked": true
              },
              "unique_windows": 2915,
              "unlock": "/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json",
              "unlock_sha256": "a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0"
            },
            "role": "B1",
            "seconds": 1142.571755927056,
            "status": "completed",
            "written_bytes": 475243793
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 201945088,
            "receipt": {
              "authorities": [
                {
                  "name": "冻结登记",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
                  "sha256": "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79",
                  "signed_at": "2026-11-18T13:54:00+08:00"
                },
                {
                  "name": "补充说明 01",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md",
                  "sha256": "ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89",
                  "signed_at": "2026-11-18T15:43:00+08:00"
                },
                {
                  "name": "补充说明 02",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md",
                  "sha256": "9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820",
                  "signed_at": "2026-11-18T16:38:00+08:00"
                },
                {
                  "name": "补充说明 03",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md",
                  "sha256": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "规格 v0.3",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_v0_3.md",
                  "sha256": "4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7",
                  "signed_at": "源文件无独立签署时刻；2026-11-18 执行派发引用"
                },
                {
                  "name": "修订规格 v1.0",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/SPEC_CL286_AMENDMENT_01_v1_0.md",
                  "sha256": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
                  "signed_at": "2026-11-19T16:59:00+08:00"
                },
                {
                  "name": "修订 02 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_AMENDMENT_02_DISPATCH.md",
                  "sha256": "7571cf9f9672af5e459c17f4ed511b1fcd9e4ffc3f81b66023e979f49b0f8c43",
                  "signed_at": "2026-11-19，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "修订 01 冻结",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/CODE_FREEZE_CL286_AMENDMENT_01.md",
                  "sha256": "066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d",
                  "signed_at": "2026-11-19T17:52:27.5256781+08:00"
                },
                {
                  "name": "原执行派发 A",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_A.md",
                  "sha256": "b98959d716d747a7afeb3e32010140bd99d8ed706005d8b1affdd17063264523",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原执行派发 B",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/PROMPT_CL286_DISPATCH_STAGE_B.md",
                  "sha256": "26a0a392ca1f3a37134c279e0d7c4b6286587da60a1d32f1a763632911e2ad89",
                  "signed_at": "2026-11-18，UTC+08:00；源文件未给时分"
                },
                {
                  "name": "原始规格派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/DISPATCH_CODEX_WRITE_SPEC_CL286.md",
                  "sha256": "e5006265ad4748235b7920ccd2c33b284d3dc2f6a8cc4c4a0818fcc353f6b042",
                  "signed_at": "源文件所记时间；不补造签署时刻"
                },
                {
                  "name": "19:16 等待裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/RULINGS_2026-11-19_1916_cl168_permits_to_round28.md",
                  "sha256": "dac07002f42905083a6e8ad759aa77bc89c70336cb62d09457d43d21a3724082",
                  "signed_at": "2026-11-19T19:16:00+08:00"
                },
                {
                  "name": "CL168 2037 许可裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2037_cl168_permits.md",
                  "sha256": "8ed97f179d0f9b4b34a5a9f1c42e370703fdee7273abb81cfd988e24d5d9ff78",
                  "signed_at": "2026-11-19T20:37:00+08:00"
                },
                {
                  "name": "桌面 2039 门槛裁定",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/RULINGS_2026-11-19_2039_desktop_free_space.md",
                  "sha256": "f59ea81d6127f3fecf3df6ba3cb0dc85480be378188196b42038a376e02e6fc6",
                  "signed_at": "2026-11-19T20:39:00+08:00"
                },
                {
                  "name": "修订 03 派发",
                  "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment03_authority/PROMPT_CL286_AMENDMENT_03_DISPATCH.md",
                  "sha256": "08ec78c3f6057547b47c8b26646af37ef93ccf0f969c356a48c3ec29ac7c1203",
                  "signed_at": "2026-11-19（UTC+08:00）；源文件未给时分"
                },
                {
                  "name": "修订 04 派发",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/PROMPT_CL286_AMENDMENT_04_DISPATCH.md",
                  "sha256": "25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798",
                  "signed_at": "2026-11-20 00:12 之后（UTC+08:00），源文件未给精确签署时刻"
                },
                {
                  "name": "CL376 传输核对记录",
                  "path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04_authority/CHECK_CL286_TRUTH_STAGE_TRANSPORT.md",
                  "sha256": "417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a",
                  "signed_at": "2026-11-20 00:07 之后（UTC+08:00），源文件未给精确签署时刻"
                }
              ],
              "cache": "/home/thsxw/cl131/formal_s20261007/cache_v2",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/home/thsxw/cl131/cl286_rehearsal241_03/amendment04/cl286_truth.py",
              "driver_sha256": "b741787dcda70319239c00d2103a10e49d2def738079eee81e4e762964e1129d",
              "end": "2026-11-22T07:07:17+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa",
              "freeze_path": "/home/thsxw/cl131/cl286_rehearsal241_03/CODE_FREEZE_CL286_AMENDMENT_04.md",
              "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 2915,
              "h5_path": "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/ledger/HEADER.json": "72926e4c522efeb03c3ec5922657392e6461cfe9dd100054bb5cec5260af35dc",
                "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/ledger/LEDGER.jsonl": "407ccfc378eaaa4045d32fc44740190ffc5b25322fa74da56a2ccfc85c8889f1",
                "/home/thsxw/cl131/formal_s20261006/ledger/HEADER.json": "7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491",
                "/home/thsxw/cl131/formal_s20261006/ledger/LEDGER.jsonl": "f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14"
              },
              "kind": "合成，不是结果",
              "last_window": "2021.10.13.19.37.51_veh-28|1634155020000371|ego",
              "opened_at": "2026-11-22T06:49:37+08:00",
              "opens": 1,
              "planned_windows": 2915,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/BANDS.json": "8db8837ad959e10de802008850dceaede5cc021d12e9883a175a06d5dd499482",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/RUN_CHECKS.json": "524137e5326cf37e2e729bea2d3950b5f3dfd34315f4c27bc5bfb2c3d41a64a0",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/T1_B1.csv": "d386d0559f05b37dd3c818bf42efa83e1511b9e5cccfe1878ee9f673f4a6df3e",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/T2_B2.csv": "84255776380f9d5fa397c5b9f6ac894dde806994d085bdd6f8cef04c9b3020ba",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/T3_B4.csv": "fa97af919af008953e37e4307a7dfd39d6c220af0997233c984bb4001b66a711",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/T4_B5.csv": "2bf08518e7564ce6bab5ff58d005fc6314812f1cb3aa89c1f93db62393fb90c8",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/T5_B9.csv": "51982a29dd7bf9bbc265b718e572ea16788ac2c086b612cfbedcea32f4231a0c",
                "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal/synthetic_outputs/N2/20261006/0/desc/window_quantities.csv": "299b39568bd7f5506c3584ccff526e83e45b5fbb2d58bf08428124232681560f"
              },
              "purpose": "scoring",
              "resume_result_sha256": "d3acc23e2b1c5826307c0675863be2ec177f89c269d0afce130ba51b8f0fc03b",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
              "split": "dev",
              "start": "2026-11-22T06:40:15+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "registration_sha256": "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd",
                "split": "dev",
                "unlocked": true
              },
              "unique_windows": 2915,
              "unlock": "/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json",
              "unlock_sha256": "a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0"
            },
            "role": "C1",
            "seconds": 1622.4287807838991,
            "status": "completed",
            "written_bytes": 1680265
          },
          "CL168": {
            "development_gets": 0,
            "development_h5_opens": 0,
            "kind": "合成，不是结果",
            "peak_rss_bytes": 201945088,
            "role": "CL168",
            "seconds": 48.54864326212555,
            "status": "completed",
            "written_bytes": 2432026
          }
        },
        "estimated_15_access_seconds": 30161.337488525547,
        "measured_extrapolation_lower_bound_seconds": 30161.337488525547,
        "preflight_parent_peak_rss_bytes": 201945088,
        "estimated_peak_rss_bytes": 2004070400,
        "estimated_output_bytes": 2904495600,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.",
        "rehearsal_directory": "/home/thsxw/cl131/cl286_rehearsal241_03/preflight_runs/20261121T222804-1795271284802322700/h_attempts/1795294606027428737-03f34d0deeca49e080ba42cc9b91e8ca/rehearsal"
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "i": {
      "status": "通过",
      "seconds": 49958.71837318316,
      "evidence": {
        "at": "2026-11-22T21:00:30+08:00",
        "desktop_checks_passed": true,
        "desktop_sha256": "b4441cf39be71f93530b91e062aa65bf50d2799db877caff97512da8834c9d9d",
        "id": "20261121T222804-1795271284802322700",
        "last": 0,
        "nonce": "d2c726d411db433087fef0a635bc5f15",
        "sha256": "17cdd0cb6a0513e22fea101d31ab3b22be3ce7cb77ab1d72ca07c4574aa91d95"
      },
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      }
    },
    "j": {
      "status": "通过",
      "identity": {
        "run_id": "20261121T222804-1795271284802322700",
        "freeze_sha256": "243f19458ead68657cb35d6c21db759fae4595e6995b5ef21561ff5d992105ac",
        "bindings_sha256": "834368d67f34b4a5b9d2ac5af73dbddca6633a57ce4937363f0ae2e5cb22c49a",
        "mode": "preflight"
      },
      "evidence": {
        "file": "desktop.json",
        "sha256": "b4441cf39be71f93530b91e062aa65bf50d2799db877caff97512da8834c9d9d",
        "mode": "controller read-only power query; no power changes",
        "desktop_capacity": "passed"
      }
    }
  },
  "passed": true,
  "ended": "2026-11-22T21:00:46+08:00",
  "truth_sentinel_calls": 0
}
