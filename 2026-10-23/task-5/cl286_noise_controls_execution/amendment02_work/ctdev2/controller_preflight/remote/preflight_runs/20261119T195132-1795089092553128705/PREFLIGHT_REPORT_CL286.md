# CL286 preflight — synthetic, not results

{
  "kind": "PRECHECK — SYNTHETIC, NOT STUDY RESULTS",
  "id": "20261119T195132-1795089092553128705",
  "started": "2026-11-19T19:51:35+08:00",
  "development_h5_opens": 0,
  "development_gets": 0,
  "checks": {
    "a": {
      "status": "通过",
      "seconds": 17.293888589000062,
      "evidence": {
        "manifest": {
          "cl286_analysis.py": "c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e",
          "cl286_controller.py": "e7a7c87abfbf387b31f42bf344f1b99fd1ff6d5a6b000731719e693315da3b27",
          "cl286_preflight.py": "1a210361cd68611901a8a5d3c1a113eca03678dd599ff8191f4f52092379bc53",
          "cl286_roles.py": "98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d",
          "cl286_runtime.py": "3a00a2882ffc67a1af9c0df3af91dda0172d5d32b3f50c6134ffb73f5de3b07f",
          "cl286_truth.py": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
          "config.json": "398e532d453477e009b0cbd4a6d054861e1b8eb94bcd8daa34e19667fcf523b8"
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
      "seconds": 0.38170406400001866,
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
      "seconds": 6.814672157000018,
      "evidence": {
        "formal": 21,
        "noise": 144,
        "n2": 42,
        "cache": 7
      }
    },
    "d": {
      "status": "通过",
      "seconds": 0.6695566210000834,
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
      "seconds": 0.1986754380000093,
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
          "opened_at": "2026-11-19T19:52:01+08:00",
          "observed_h5_sha256": "4f3b54034b53040070083fb48846a395a739474f1e04bcb57d8dd26bba324ddd",
          "unique_windows": 0
        },
        "scope": "operator-created synthetic file; no research data"
      }
    },
    "f": {
      "status": "通过",
      "seconds": 0.09169997399999374,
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
      "seconds": 0.9701891079999996,
      "evidence": [
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/truth_run_01",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote",
          "filesystem": 71,
          "free_bytes": 95178563584,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95178559488,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95178555392,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95178551296,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95178543104,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0",
          "filesystem": 71,
          "free_bytes": 95178539008,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95178534912,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95178526720,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95178522624,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95178518528,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/1",
          "filesystem": 71,
          "free_bytes": 95178514432,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95178506240,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95178502144,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95178498048,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95178493952,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/0",
          "filesystem": 71,
          "free_bytes": 95178485760,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95178481664,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95178477568,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95178473472,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95178469376,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261007/1",
          "filesystem": 71,
          "free_bytes": 95178461184,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95178457088,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95178452992,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95178448896,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95178444800,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/0",
          "filesystem": 71,
          "free_bytes": 95178440704,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1/scoring",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95178432512,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1/desc",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95178428416,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1/staging",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95178424320,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1/authorized-out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95178420224,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        },
        {
          "target": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1/out",
          "existing": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261008/1",
          "filesystem": 71,
          "free_bytes": 95178416128,
          "free_inodes": 1000000,
          "writable": true,
          "probe_same_filesystem": true,
          "minimum_free_bytes": 0
        }
      ]
    },
    "h": {
      "status": "通过",
      "seconds": 16.846732091000035,
      "evidence": {
        "roles": {
          "baseline": {
            "kind": "合成，不是结果",
            "originals": {
              "actions": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/score/actions.csv",
              "actions_spec": "list::cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/score/actions.csv",
              "t1": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/T1_B1.csv",
              "windows": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/score/windows.csv",
              "windows_spec": "list::cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/expected.txt::cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_original/score/windows.csv"
            },
            "peak_rss_bytes": 52973568,
            "role": "baseline",
            "seconds": 1.5545800000001009,
            "status": "completed",
            "written_bytes": 15356
          },
          "A1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52973568,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:52:08+08:00",
              "epsilon": null,
              "epsilon_index": null,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "1c1cc52054d3c8b4348dac8a85adb78e0943b3ed6b069ea460d31846dbeb3243",
              "freeze_signed_at": "test timestamp only",
              "gets": 6,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w5",
              "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "opened_at": "2026-11-19T19:52:07+08:00",
              "opens": 1,
              "planned_windows": 6,
              "product_disposition": "A: no files; aggregates only in final report",
              "products": {},
              "purpose": "scoring",
              "role": "A1",
              "seed": "20261006",
              "source_sha256": "9e2bfdc7067d1dec531bee4e4fa0981e1a1f25a9a1ef6d1aeae64289762dfdd4",
              "split": "synthetic",
              "start": "2026-11-19T19:52:06+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 6,
              "unlock": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "A1",
            "seconds": 1.9855924500000128,
            "status": "completed",
            "written_bytes": 7774
          },
          "B1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52973568,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 1,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:52:11+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "1c1cc52054d3c8b4348dac8a85adb78e0943b3ed6b069ea460d31846dbeb3243",
              "freeze_signed_at": "test timestamp only",
              "gets": 7,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "last_window": "w6",
              "opened_at": "2026-11-19T19:52:10+08:00",
              "opens": 1,
              "planned_windows": 7,
              "product_disposition": "complete, subject to later reconciliation",
              "products": {
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_outputs/N2/20261006/0/scoring/SUMMARY.json": "f6d0a44278adeef2ce2d12da6dc9eca7841d7ef8731d5b24f2eaf2552b315f23",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_outputs/N2/20261006/0/scoring/actions.csv": "0e30ff1c9b636a0013b0690ce30eda85b18036d2705c856b206789a963fe2f02",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/preflight_runs/20261119T195132-1795089092553128705/rehearsal/synthetic_outputs/N2/20261006/0/scoring/windows.csv": "582b16e1009703c1bde0d6026f3a6dc1dab9ad3e3c40d79ed2b9d58d5c1a7405"
              },
              "purpose": "scoring",
              "role": "B1",
              "seed": "20261006",
              "source_sha256": "9e2bfdc7067d1dec531bee4e4fa0981e1a1f25a9a1ef6d1aeae64289762dfdd4",
              "split": "synthetic",
              "start": "2026-11-19T19:52:09+08:00",
              "status": "completed",
              "truth_gate": {
                "purpose": "scoring",
                "split": "synthetic",
                "unlocked": false
              },
              "unique_windows": 7,
              "unlock": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "B1",
            "seconds": 1.893949924000026,
            "status": "completed",
            "written_bytes": 21689
          },
          "C1": {
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52973568,
            "receipt": {
              "authorities": [],
              "cache": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/cache",
              "clock": "241 server local clock, explicit UTC offset",
              "closes": 0,
              "development_gets": 0,
              "development_h5_opens": 0,
              "driver_path": "/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/amendment02/cl286_truth.py",
              "driver_sha256": "480acaf251e2f879947bc6f3a1fcaef905b3c673189381d797ba3828d008ac70",
              "end": "2026-11-19T19:52:14+08:00",
              "epsilon": 0.01,
              "epsilon_index": 0,
              "error": "ValueError: CL152 pre-write stop: boundary=6, switching=0",
              "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f",
              "freeze_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/CODE_FREEZE_CL286_AMENDMENT_02.md",
              "freeze_sha256": "1c1cc52054d3c8b4348dac8a85adb78e0943b3ed6b069ea460d31846dbeb3243",
              "freeze_signed_at": "test timestamp only",
              "gets": 0,
              "h5_path": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/common/MEMORY_ONLY",
              "identity_scope": "synthetic stand-in; no measured development H5 identity",
              "inputs": {
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48",
                "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"
              },
              "kind": "合成，不是结果",
              "opens": 0,
              "planned_windows": 7,
              "product_disposition": "partial, retained unofficial; do not use",
              "products": {},
              "purpose": "scoring",
              "role": "C1",
              "seed": "20261006",
              "source_sha256": "9e2bfdc7067d1dec531bee4e4fa0981e1a1f25a9a1ef6d1aeae64289762dfdd4",
              "split": "synthetic",
              "start": "2026-11-19T19:52:13+08:00",
              "status": "stopped",
              "unique_windows": 0,
              "unlock": "cl286_noise_controls_execution/amendment02_work/ctdev2/controller_preflight/remote/orig/20261006/unlock.json",
              "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"
            },
            "role": "C1",
            "seconds": 1.3802531779999754,
            "status": "stopped",
            "written_bytes": 5153,
            "allowed_synthetic_prewrite_stop": true
          },
          "CL168": {
            "error": "ValueError: CL168 pre-write stop: st count 0",
            "kind": "合成，不是结果",
            "peak_rss_bytes": 52973568,
            "role": "CL168",
            "seconds": 2.338011442000038,
            "status": "stopped",
            "written_bytes": 0,
            "allowed_synthetic_prewrite_stop": true
          }
        },
        "estimated_15_access_seconds": null,
        "measured_extrapolation_lower_bound_seconds": 39.630064614000275,
        "estimated_peak_rss_bytes": 52973568,
        "estimated_output_bytes": 184374,
        "estimate_limit": "Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.",
        "development_h5_opens": 0,
        "development_gets": 0,
        "teacher": "cyclic next seed formal S0 Top-1 trajectory; mask all ones",
        "baseline_difference": "Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only."
      }
    },
    "i": {
      "status": "通过",
      "seconds": 0.022738386000014543,
      "evidence": {
        "id": "20261119T195132-1795089092553128705",
        "nonce": "6db01d359f7340c7ac8c529fb0781325",
        "last": 4,
        "sha256": "5d563305d5356ec8813dad2f41272d35e388b443a70efa255338ccadeed078cd",
        "at": "2026-11-19T19:52:19+08:00"
      }
    },
    "j": {
      "status": "桌面记录",
      "evidence": "desktop.json; read-only power query, no change"
    }
  },
  "passed": true,
  "ended": "2026-11-19T19:52:19+08:00",
  "truth_sentinel_calls": 0
}
