# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "fixture",
  "started": "2026-11-19T19:45:17+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 41.74339622499997,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "dd4632499776f6cc730cbeb6e372a712ef58f8be3838f5efb9206724842b3d44",
          "cl286_preflight.py": "a85a249d5cf634486e4fa4f88feae5a5d4557dbddb1c2f04134f39356b95d638",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "38872d3b07e4103cc6933d2f7d93ac5375336ce27ad8edd3ab628044facbd76a",
          "cl286_truth.py": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
          "config.json": "f5f76f73cc92fbdd830d09f451f6abfd43199df5aa829d84ebca08f923c9d254"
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
      "seconds": 1.2335570209999673,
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
      "seconds": 18.48672275900003,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      }
    },
    "d": {
      "status": "通过",
      "seconds": 1.5618284209999729,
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
      "seconds": 0.3448807500000157,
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
          "opened_at": "2026-11-19T19:46:23+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.13008845399997426,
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
      "seconds": 0.6788415780000037,
      "evidence": [
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/run",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95204544512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        }
      ]
    },
    "h": {
      "status": "通过",
      "seconds": 21.71195305499998,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/actions.csv",
              "t1": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 58515456,
            "role": "baseline",
            "seconds": 0.710134064999977,
            "status": "completed",
            "written_bytes": 15276
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58515456,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:46:31+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/signed.md",
              "freeze_sha256": "3a7ac296131d619b433b541b525d33f75cad2e9b28ae533516a755a7546b296d",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 6,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/HEADER.json": "355b43182ea8538690b7bff97e387f3cae094108ae354b2092d5209efadd5df0",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "118de3aaf55493136b39b127c2fa64e6067806f0028382997cb670108dc0b5c8"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-19T19:46:29+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "58f085810cf6d345b9fd421c394a1c65db1b583e9fa35d70142dc71e76d971ce",
              "split": "synthetic",
              "start": "2026-11-19T19:46:27+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 3.826670517000025,
            "status": "completed",
            "written_bytes": 7250
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58515456,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:46:36+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/signed.md",
              "freeze_sha256": "3a7ac296131d619b433b541b525d33f75cad2e9b28ae533516a755a7546b296d",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 7,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "355b43182ea8538690b7bff97e387f3cae094108ae354b2092d5209efadd5df0",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "3991adc24321fe43d2f57ccf8681514ab0b2d9619701efec7170bf96b8727e0c",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/HEADER.json": "355b43182ea8538690b7bff97e387f3cae094108ae354b2092d5209efadd5df0",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "118de3aaf55493136b39b127c2fa64e6067806f0028382997cb670108dc0b5c8"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-19T19:46:35+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/preflight_runs/fixture/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "58f085810cf6d345b9fd421c394a1c65db1b583e9fa35d70142dc71e76d971ce",
              "split": "synthetic",
              "start": "2026-11-19T19:46:34+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 2.558926783000004,
            "status": "completed",
            "written_bytes": 21081
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58515456,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:46:42+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/signed.md",
              "freeze_sha256": "3a7ac296131d619b433b541b525d33f75cad2e9b28ae533516a755a7546b296d",
              "freeze_signed_at": "synthetic / see signed record",
              "gets": 0,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/ledger/HEADER.json": "355b43182ea8538690b7bff97e387f3cae094108ae354b2092d5209efadd5df0",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/data/N2/20261006/0/ledger/LEDGER.jsonl": "3991adc24321fe43d2f57ccf8681514ab0b2d9619701efec7170bf96b8727e0c",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/HEADER.json": "355b43182ea8538690b7bff97e387f3cae094108ae354b2092d5209efadd5df0",
                "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/ledger/LEDGER.jsonl": "118de3aaf55493136b39b127c2fa64e6067806f0028382997cb670108dc0b5c8"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 7,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "58f085810cf6d345b9fd421c394a1c65db1b583e9fa35d70142dc71e76d971ce",
              "split": "synthetic",
              "start": "2026-11-19T19:46:40+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "cl286_noise_controls_execution/amendment02_work/pfdev/preflight_None/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 2.5111657159999936,
            "status": "stopped",
            "written_bytes": 4797,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 58515456,
            "role": "CL168",
            "seconds": 0.6833373840000263,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 46.00059084900022,
        "estimated_peak_rss_bytes": 58515456,
        "estimated_output_bytes": 177018,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only."
      }
    },
    "i": {
      "status": "通过",
      "seconds": 1.9510000015543483e-06,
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
  "ended": "2026-11-19T19:46:45+08:00",
  "truth_sentinel_calls": 0
}
