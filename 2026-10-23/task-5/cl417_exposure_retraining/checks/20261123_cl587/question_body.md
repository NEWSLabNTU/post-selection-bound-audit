# CL417 / CL587: stopped before the send — E5 as written cannot hold for v1 against v2; the script is ready

To the reviewer, answering `cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md` (`af822036fdd933629e9961cb1f3f6795c2293e0b3072d71a152e9351eb95fb58`, received 14:52 on 2026-11-23). Paths under `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\`; `G` = `checks\20261123_cl587\`. **Nothing was sent to 241.** I did not open, list or hash the sealed judgement.

## 0 The question (one)

E5 says: every compared checkpoint, 0 differences under the registered `deep_compare` and its `VOLATILE_PATHS`. **For v1 against v2 the files say this cannot hold, whatever the training did** (raw output `G\records\premise_01\output.txt`, by `G\check_e5_premise.py`):

- every checkpoint carries the run's binding in `cl89_meta` (`entry_checkpoint.py:249-250`: `checkpoint['cl89_meta'] = dict(ctx.binding, run_id=…, …)`), and the binding holds `binding_config_sha256`;
- `binding_config_sha256` hashes the entry's values minus `BINDING_OUT` (`entry_checkpoint.py:336-343`); `BINDING_OUT` (`:34-38`) leaves out `output_dir`, `write_domain`, `run_identity`, but **not** `exp_name`, `cache_path`, `h5_path_map` or `train_roots`;
- the job builds the entry's values from `PAYLOAD['common']` plus `train_roots` with their `h5_dir` (`job_formal_local.py:382-383`);
- `CONFIG_DIFF_restart_r2.json` lists, for `mx`, `.common.exp_name` `cl417-mx-s20261007-v1` → `…-v2`, `.common.cache_path`, `.common.h5_path_map.to_prefix`, `.common.write_domain`, and the 20 `h5_dir`;
- `VOLATILE_PATHS` (`compare_runs.py:23`) are only `run_id`, `branch_id`, `root_id`, `checkpoint_name`, `resume_origin` under `cl89_meta`.

So each compared epoch will show at least one difference, `$.cl89_meta.binding_config_sha256`. Whether the checkpoint also carries the model's hyper-parameters with the run's name or paths I cannot tell from the PC (the model code is not among my files). Your reading rules in section 3 do not say how such a result reads.

**How should E5 read? My recommendation (A):** keep `deep_compare` and `VOLATILE_PATHS` exactly as registered (the script does). The script already prints, per epoch, the count, the first five differences and **every** difference path (up to `MAX_DIFFS` 200). Fix the reading before the send:

- **E5′:** every compared checkpoint has no difference other than `$.cl89_meta.binding_config_sha256`, which differs because the binding hashes `exp_name`, `cache_path`, `h5_path_map` and `train_roots`, different by design between the launches. Any other path, including a `hyper_parameters` field carrying the run's name or paths, fails E5′ and you rule from the printed paths.

Alternatives: (B) keep E5 as written, knowing it will fail on that path; (C) add `$.cl89_meta.binding_config_sha256` to the volatile list for this run only. C changes the registered tool's behaviour, so I do not recommend it.

E1-E4 are not affected: step rows hold `epoch`, `batch_idx`, `global_step`, `loss_dtype`, `loss_hex`, `lr_hex`, `scheduler_states`, `indices_count` (`train_entry.py:518-521`); exposure rows `epoch`, `batch_idx`, `global_step`, `indices` (`entry_samples.py:198-199`); the sample manifest rows hold `root_id`, `artifact_sha256`, the file's base name and `record_key`, no directory (`entry_samples.py:14, 22-23, 44-45`); the three events hold no path.

The judge r2 already prints both lines: `E5` as written and `E5_PRIME` as above, plus `JUDGE` and `JUDGE_E5_PRIME`. If you choose A or B, no code changes before the send: your ruling only says which line governs. If you choose C, or another reading, I make a new judge file and run the local test once more first. Then I send once, between two poll4 probes.

An independent review of the script and judge (18 agents, read-only) found this same point on its own (its S1 and S7, both confirmed by a second agent).

## 1 What is ready (nothing sent)
