# CL107 预跑 s02 状态读取 read_01 报告（2026-11-08）

**结论：作业已结束，终态 `inconclusive`。**
- 身份核对与 s01 完全一致：`identity_passed`，705,832 行，0 处不一致，新 manifest 同为 `3ffda6be…`。
- workers 判定 `inconclusive`，唯一原因是 workers 4 那次的 PSS 记录有 1 次不完整采样（`incomplete == 1`）。
- workers 2 的 PSS 记录在新规则下有效。

本次使用一次只读 SSH，退出码 0，输出 33 行，最后一行为 done，没有结束状态不明的情况。批准行「批准 CL107：重排后预跑作业 s02 状态读取」，stdin `5ef16c68…`。没有写服务器、没有发信号、没有重试。

证据目录：`cl107_formal_v3/evidence/prerun_status_s02/read_01/attempt_01`。服务器文件 14 个全部读回，与服务器端 SHA 不一致数为 0。作业日志原文另存在 `files/1edc7638826e01f2_rows.jsonl`。

## 时间与进程

- **服务器时间：** 10:54:29 CST；本机时间：10:57:10.72–10:57:11.24（+08:00），服务器约慢 161 s。
- **作业：** PID 3391308 已不在（`ps` 返回码 1）。作业启动于 10:01:29，终态写于服务器时间 10:19:07，共运行 1,057.9 s。
- **账本守护进程：** 2830719 仍在运行。

## 身份核对（`identity.json`，`e579f47d…`）

- **状态：** `identity_passed`，比较结论 `identity_passed`，`loader_order_problems` 为空。
- **行数：** 新、旧各 705,832 行，0 行不一致。
- **新 manifest：** `3ffda6be5f2c0d6eb54de639699a3994a21ef712fd29127475be0d0d9ae48b7e`，与 s01 相同。
- **`numpy_state_before_build`：** `6bf926f1d14551e52669c47a84e3a81c08ae0e78c6d34a8af8ea99cded7548c9`，与 s01 相同。
- **其他与 s01 相同的文件：** `config_v3.json`（`9b694320…`）、`frozen_summary.json`（`2ef61456…`）、frozen manifest `b7f960c4…`、frozen roots `02a572d0…`。
- **`loader_record`：** 与 s01 相同。sampler 为 `SequentialSampler`，batch_sampler 为 `BatchSampler`，`in_order` 为 true，`train_shuffle` 为 false，`worker_init_fn` 为 null，torch 版本 2.11.0+cu128。
- **来源字段：** job `4273adf9…`（与部署时一致），code `2ace5fc2…`，run_id `bb44015b22d041d88fe2e4db6d6ba855`。
- **与 s01 的核对：** 新 manifest SHA 相同，状态都是 `identity_passed`，所以不触发「两次结果不同就停下」。

## 两次吞吐

| | workers 2 | workers 4 |
|---|---|---|
| samples/s | 161.074 | 281.742 |
| wall_s | 124.166 | 70.987 |
| 样本数 / 按请求顺序 | 20000 / 是 | 20000 / 是 |
| 计时开始时驻留比例 | 0.0 | 0.01529 |
| M×2（KiB） | 58,115,600 | 58,072,280 |
| 峰值 PSS（KiB） | 1,320,397 | 1,598,330 |
| PSS 区间内采样 / 不完整 / late | 122 / 0 / 0 | 69 / **1** / 0 |
| PSS valid | true | **false**（`["1 incomplete samples"]`） |

**PSS 记录全文，workers 2：**
```json
{"alive_at_stop": true, "clock": "time.monotonic", "error": null, "first_begin_after_t0_s": -2.0418985513970256e-05, "in_interval": 122, "incomplete": 0, "interval_s": 1.0, "interval_s_timed": 124.16615582400118, "invalid_reasons": [], "last_end_before_t1_s": 0.4608497929875739, "late": 0, "max_gap_s": 1.0366586539894342, "min_samples": 3, "peak_pss_kib": 1320397, "peak_tree_size": 3, "samples": 122, "scope": "process tree of the job during the timed loop, at the samples only; not a continuous peak", "t0": 232590.323537386, "t1": 232714.48969321, "t_start_sampler": 232590.323281985, "valid": true}
```

**PSS 记录全文，workers 4：**
```json
{"alive_at_stop": true, "clock": "time.monotonic", "error": null, "first_begin_after_t0_s": -2.0468985894694924e-05, "in_interval": 69, "incomplete": 1, "interval_s": 1.0, "interval_s_timed": 70.98689938397729, "invalid_reasons": ["1 incomplete samples"], "last_end_before_t1_s": 1.0576575269806199, "late": 0, "max_gap_s": 1.0459873139916454, "min_samples": 3, "peak_pss_kib": 1598330, "peak_tree_size": 5, "samples": 70, "scope": "process tree of the job during the timed loop, at the samples only; not a continuous peak", "t0": 233115.128889733, "t1": 233186.11578911697, "t_start_sampler": 233115.128733719, "valid": false}
```

## workers 判定（`workers_verdict.json`，`f6c521b4…`）

- **state：** `inconclusive`
- **reasons：** `["workers 4: PSS sampling not valid (1 incomplete samples)"]`
- **samples_per_s：** 2: 161.07448819104073；4: 281.742126696046
- **peak_pss_kib：** 2: 1320397；4: 1598330
- **m_twice_kib：** 2: 58115600；4: 58072280
- **来源字段：** job `4273adf9…`，config `9b694320…`，identity `e579f47d…`（等于所读 `identity.json` 的 SHA），code `2ace5fc2…`，run_id `bb44015b…`（与 identity 一致）。
- 判定在有效性门这一步就停下，没有进入速度和内存的比较。

## terminal.json（`26cdfc02…`）

state `inconclusive`，elapsed 1057.879 s；`detail.verdict` 就是上面的判定。

## 作业日志（`rows.jsonl`，`6a93abff…`，18 行，服务器时钟）

| 时刻 | 事件 |
|---|---|
| 10:01:29–30 | run_id、env、files、precondition（completed_verified，`28cf6e12…`）、process_lock、start_lock（`prerun.lock.s02`） |
| 10:01:35 | 子进程：frozen（无问题）、config |
| 10:02:08 | dataset_built（`3ffda6be…`） |
| 10:02:15 | identity_child：`identity_passed` |
| 10:09:02 | 驱逐（110.9 GB，406.9 s），驻留比例 0.0 |
| 10:11:15 | loader_pass，workers 2 |
| 10:17:55 | 驱逐（399.6 s），驻留比例 0.0153 |
| 10:19:07 | loader_pass，workers 4 |
| 10:19:07 | terminal：`inconclusive` |

stderr 只有 `Seed set to 20261006`，没有 Traceback。

## 说明（只陈述事实，不作裁定）

- **不完整采样的时刻和原因无法从记录中得知：** 记录只给出计数。按 `_PssSampler` 的规则，进程树里任一成员的 `smaps_rollup` 读不到（例如读的那一刻某个 loader worker 正在退出或启动），这次采样就记为不完整。上面「例如」所说的情形只是推测，没有证据。
- **workers 4 其余覆盖条件都满足：** 首个采样在 t0 前 20 µs 开始，末个采样在 t1 前 1.06 s 结束，最大间隔 1.046 s，late 为 0，没有异常。峰值取自完整采样，为 1,598,330 KiB，远低于 M（58,072,280 / 2 KiB）。
- **按规则的后果：** 判定是 `inconclusive`，不是 `workers4_confirmed`，所以 `check_launch_vs_prerun.py` 会判失败。规则规定不自动退回 2。s02 作业已结束，不会再启动；如何处理需要用户裁定。

## 文件 SHA-256

| 文件 | SHA-256 |
|---|---|
| `terminal.json` | `26cdfc02e635c5467c701b7b2c42edb1fcffd0d0960297855e8423c841e56327` |
| `identity.json` | `e579f47df7ac77937e43a817ac1ab54ee42f85f74ec05a079cf637632d5d36b7` |
| `workers_verdict.json` | `f6c521b4d11c28cfc342d4bbb2323ebc0ec23e5ea10c349adcfc8c72f10bb8b3` |
| `throughput_w2.json` | `863416e22e512534612e18380afadbd774b4594a3a0ed68b9296a587195db1ba` |
| `throughput_w4.json` | `099c4deb7f3e798916090fceab1e5076d7517ec18ab070b5faee4f160d74e2df` |
| `config_v3.json` | `9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821` |
| `frozen_summary.json` | `2ef61456eb1dc8fe4a55095eaa958ab6c18ecb06c78cb9a7470ea76e03e40f53` |
| `rows.jsonl` | `6a93abffc063fa8d540a2db468ea56eb937044cda3bd2759e40227e8baaa1999` |
| `job.json` | `4273adf904e241b1f67f028bb679509d193ba27d0655370340ec071dddaa503e` |
| `job_started.json` | `738d3275e04351a57e79c3557f6cc09bacd17820017dcf1389a87cc9e05a22f3` |
| attempt：`stdout.jsonl` | `fe37634821d4131059e482d36dcc075e8b705bccb5f6e756a66fab68d1c0be0f` |
| attempt：`attempt.json` | `0e7189f0…` |
| attempt：`SSH_EXIT.json` | `720d52d6…` |
| attempt：`PAYLOAD.json` | `496e3ada…` |
| attempt：判定文件 | `fef61e3a…` |
| attempt：`FILE_NAME_MAP.json` | `c36041ee…` |
