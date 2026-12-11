# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261120T181959-1795169999241916000",
  "started": "2026-11-20T18:20:05+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 8465.548938626423,
      "evidence": {
        "manifest": {
          "authority/CODE_FREEZE_CL286.md": "c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f",
          "authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
          "authority/RULINGS_2026-11-19_1658_addendum03_freeze.md": "e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc",
          "authority/SPEC_CL286_AMENDMENT_01_v1_0.md": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_constructed.py": "f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba",
          "cl286_controller.py": "b9c95f822a0aff00e7731a76083affd74e0c7f66ecbeaa43fafa8120b5e3cf2f",
          "cl286_preflight.py": "c32427575cedf1a6be174ee457479f5f723099e7dfa8e0cce1fbd5494b642c3a",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f",
          "cl286_truth.py": "f5e29a1ae7ce974e0b83410e01cccfae64d52405ecdbfaed9f4fd2ea862a07cf",
          "config.json": "5c90faf36201ed401b3cfb6af3ae23f741d3be30ba0f2f1140a7163b0653b34c",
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
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 30.868851022794843,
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
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "c": {
      "status": "通过",
      "seconds": 87372.1542407861,
      "evidence": {
        "formal": 8745,
        "noise": 58920,
        "n2": 17490,
        "cache": 2915
      },
      "identity": {
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "d": {
      "status": "通过",
      "seconds": 4316.275149206631,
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
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.1707468470558524,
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
          "opened_at": "2026-11-21T22:09:52+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      },
      "identity": {
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.1190122002735734,
      "evidence": {
        "cl152_sc": "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py",
        "cross_desc": "/home/thsxw/cl131/cl168_cross_seed/cl152_desc.py",
        "cross_stat": "/home/thsxw/cl131/cl168_cross_seed/stat_inference.py",
        "cross_scorer": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py",
        "reference": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/reference_predictors.py"
      },
      "identity": {
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 0.1476309821009636,
      "evidence": [
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_execution",
          "filesystem": 2065,
          "free_bytes": 4697511723008,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4697511723008,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4697511718912,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4697511718912,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4697511714816,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 4697511714816,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4697511710720,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4697511710720,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4697511706624,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4697511706624,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 4697511702528,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4697511702528,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4697511698432,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4697511698432,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4697511694336,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 4697511694336,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4697511690240,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4697511690240,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4697511686144,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4697511686144,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 4697511682048,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4697511682048,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4697511677952,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4697511677952,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4697511673856,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 4697511673856,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4697511669760,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4697511665664,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4697511665664,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4697511661568,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 4697511661568,
          "free_inodes": 234938561,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_rehearsal241_02/preflight_runs/20261120T181959-1795169999241916000",
          "inode_note": "statvfs f_favail"
        }
      ],
      "identity": {
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
        "mode": "preflight"
      }
    },
    "h": {
      "status": "失败",
      "error": "ValueError: synthetic baseline failed: ValueError: reference_predictors: resolved import differs from /home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/reference_predictors.py",
      "identity": {
        "run_id": "20261120T181959-1795169999241916000",
        "freeze_sha256": "0f5f292ae007c7267a73491f3c013072ba07e89dc644a331b84d8463485c3c00",
        "bindings_sha256": "9abd812e354bf5191cb24b8d268d7de6427b76cd03b69ec589cbbbd9bf3153fd",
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
  "paused_training": false,
  "ended": "2026-11-21T22:09:54+08:00",
  "truth_sentinel_calls": 0
}
