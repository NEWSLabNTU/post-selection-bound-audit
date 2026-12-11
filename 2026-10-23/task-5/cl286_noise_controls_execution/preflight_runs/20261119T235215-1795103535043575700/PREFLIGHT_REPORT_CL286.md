# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261119T235215-1795103535043575700",
  "started": "2026-11-19T23:52:28+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 5498.467187228613,
      "evidence": {
        "manifest": {
          "authority/CODE_FREEZE_CL286.md": "c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f",
          "authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md": "ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504",
          "authority/RULINGS_2026-11-19_1658_addendum03_freeze.md": "e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc",
          "authority/SPEC_CL286_AMENDMENT_01_v1_0.md": "c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85",
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_constructed.py": "f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba",
          "cl286_controller.py": "b781213433841639b21503758bbc823d2582ab3f8ae9d5a2025440dda868cb76",
          "cl286_preflight.py": "c5e6f927dc10bb81dfec89a744990ba25f0905e0c176f1a4b8731af9cb5472f1",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "316ac9c857e4379921db7750b04866b41ab6011f200365d224aa02a99a4f08aa",
          "cl286_truth.py": "195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9",
          "config.json": "8040ff6ac12334d9f65c9c982e1a26b1df6217d33c5bc89643179c89b37f72ba",
          "tests/acceptance.py": "62152de28de54036cff7014aefbd484321b024674a27f58986299d551bc597d8",
          "tests/collect.py": "886d0d65f2b4d4280def011df5dd615bc54e6e52b8966e6c96939dea659e04d7",
          "tests/fixture.py": "d0390c08b271428e4a14927370714134fc1ff883c05c20edf25bfa2cd983e618",
          "tests/fixture_entry.py": "8c90c1687a7ca5df03421b58cad755c12e462db5b9bfb49965652ef2191a5f04",
          "tests/m5_windows.py": "c7be373d109d5ce05efbc5c843e4c8d26b47dba3e69319c11ba03bbb686cf6fb",
          "tests/matrix.py": "b2726668100b0ee36a304530e9078148ac0ab0901fb209f4e7526edafb4d0a56",
          "tests/new_acceptance.py": "00ee56b74d61a307dfa8caabc07088fe521118cda2c3ac09e4c312468108c177",
          "tests/prepare_release.py": "f17c78a5b50ff770aa2b68f0bbc522bd577cd4059b12106206e0c9646a64d76d",
          "tests/probe_guards.py": "24bd2fd322b207bf6bb6fc723a008a2c28cb4781f67adad6dc77e29f423b07b6",
          "tests/release.py": "4769123f765cff51235d6223343bed6ce33fc22fc015915ed130b4601333aa13",
          "tests/release03.py": "b4e3c96dcc7dbea80a612316faa6546ef08948f1f2481ec53dd26e49d8cc9bb9",
          "tests/revision03.py": "009e5d2d53e542fe84cee5f67fe531fb882f0284611b453cc82680f1a581499a",
          "tests/scope_check.py": "163d3a519247b41741751d57feff94184a6fc088abbe07e9f721c622fec930fc",
          "tests/sitecustomize.py": "44138d574f635af72c4f9b9891d1d4a31d0fc0d97b382d8ddf7d7c3224423838",
          "tests/ssh_stub.py": "315dffa4adb908e2038727aaab4c10ce1aefc22773bc079956c1fcd6a7318c7f",
          "tests/test_support.py": "5471b006d0f94d12032b6b0893bf1fcfdf71eacbd4089294e3b7865cb9b32023",
          "tests/verify_stops.py": "401f57e05204658576822f14de20be2767990a14233a776f7b35768fa6d61565",
          "tests/windows_journal.py": "c0fb29a2d1b9e0bbe255ba5db246785ab79a65b31c98c95f637c4caa41aa4801",
          "vendor/cl168_cross.py": "ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902",
          "vendor/wrap_cl168.py": "2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301"
        },
        "day_index_sha256": "021077b7a2780dfa3b0ea944ba346293ca42495619184fbba0d9e6538fdf3fd9",
        "development_h5_stat_only": {
          "bytes": 23043800111
        },
        "gates": "verified",
        "seal": "all files hashed"
      }
    },
    "b": {
      "status": "通过",
      "seconds": 48.69867014605552,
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
      "seconds": 7062.544589797966,
      "evidence": {
        "formal": 8745,
        "noise": 58920,
        "n2": 17490,
        "cache": 2915
      }
    },
    "d": {
      "status": "通过",
      "seconds": 2382.3790662633255,
      "evidence": {
        "20261006": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "entry": "cl131.scoring.score_window",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl182_seed1_scoring_store_b6/REPORT_CL182.md",
            "source_lines": "13,27,30,33-35",
            "source_sha256": "9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79",
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record."
          }
        },
        "20261007": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "entry": "cl131.scoring.score_window",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl151_seed2_dev_scoring/REPORT_CL151.md",
            "source_lines": "4,44,48-55",
            "source_sha256": "94d77ab9f065f38fdec9d0881fa837686654a753d7c290fb15b29efcd4061f36",
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record."
          }
        },
        "20261008": {
          "windows": 2455,
          "max_abs_difference_mm": 0.0,
          "historical_scorer": {
            "entry": "cl131.scoring.score_window",
            "ego_scorer_sha256": "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
            "reference_predictors_sha256": "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb",
            "source": "cl167_seed3_scoring_and_descriptives/REPORT_CL167.md",
            "source_lines": "25-27",
            "source_sha256": "206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35",
            "distinction": "Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record."
          }
        }
      }
    },
    "e": {
      "status": "通过",
      "seconds": 0.16273572947829962,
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
          "opened_at": "2026-11-20T04:02:23+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.2819954948499799,
      "evidence": {
        "cl152_sc": "/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py",
        "cross_desc": "/home/thsxw/cl131/cl168_cross_seed/cl152_desc.py",
        "cross_stat": "/home/thsxw/cl131/cl168_cross_seed/stat_inference.py",
        "cross_scorer": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py",
        "reference": "/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/reference_predictors.py"
      }
    },
    "g": {
      "status": "通过",
      "seconds": 0.14382666908204556,
      "evidence": [
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_execution",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261006/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261007/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/0",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/scoring",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/desc",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/staging",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/authorized-out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        },
        {
          "target": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1/out",
          "existing": "/home/thsxw/cl131/cl286_noise_controls_data/N2/20261008/1",
          "filesystem": 2065,
          "free_bytes": 5609332330496,
          "free_inodes": 237268837,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 1000000000000,
          "write_probe_directory": "/home/thsxw/cl131/cl286_noise_controls_execution/preflight_runs/20261119T235215-1795103535043575700",
          "inode_note": "statvfs f_favail"
        }
      ]
    },
    "h": {
      "status": "失败",
      "error": "ValueError: third-seed training epoch 82 exceeds 30 minutes or invalid clock: 2475.6040353812277s"
    },
    "i": {
      "status": "未执行：先前步骤停止"
    },
    "j": {
      "status": "未执行：先前步骤停止"
    }
  },
  "passed": false,
  "ended": "2026-11-20T04:02:24+08:00",
  "truth_sentinel_calls": 0
}
