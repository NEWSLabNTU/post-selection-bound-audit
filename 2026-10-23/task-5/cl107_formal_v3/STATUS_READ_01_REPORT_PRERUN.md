# CL107 预跑状态读取 read_01 报告（2026-11-08）

**结论：作业已结束，终态 `inconclusive`。** 身份核对是 `identity_passed`：705,832 行逐行相同，0 处不一致，loader 读取顺序判定通过。workers 判定是 `inconclusive`，唯一原因是 workers 2 那次 PSS 采样只差一次没够数：计时区间内有 123 次完整采样，规则要求至少 124 次。

本次只用了一次只读 SSH，退出码 0，33 行输出，最后一行是 done，没有结束状态不明的情况。批准行为「批准 CL107：重排后预跑作业状态读取」，stdin 为 `05b3ba9f…`。没有写服务器，没有发信号，没有重试。

证据目录：`cl107_formal_v3/evidence/prerun_status/read_01/attempt_01`。服务器文件 14 个已全部读回，与服务器端 SHA 的不一致数为 0；作业日志原文另存在 `files/fbd11e4bff9ee6db_rows.jsonl` 里。

## 时间

| | 时刻 |
|---|---|
| 服务器（`identity_time`） | 2026-11-08 09:36:35 CST |
| 本机（attempt 开始到结束） | 09:39:15.95 至 09:39:17.25（+08:00） |
| 差值 | 服务器比本机慢约 160 s |
| 作业终态写出 | 服务器时间 01:40:00，作业运行了 1,046.1 s |

## 进程

PID 3125464 已不在：`ps -p` 返回码为 1，没有输出，所以无法再比较启动时刻。`job_started.json` 记录的仍是 start_ticks 20099282、lstart Sun Nov 8 01:22:33 2026。作业在退出前写了 `terminal.json`。账本守护进程 2830719 仍在运行。

## 身份核对（`identity.json`，`c118f8a7…`）

**结论：**
- state `identity_passed`，序列比较结果 `identity_passed`，`loader_order_problems` 为空；
- `compare_manifest_identity`：旧表 705,832 行、新表 705,832 行，不一致 0 行，`roots_not_unique` 为空，passed；
- 新 manifest SHA `3ffda6be…`，旧 manifest `a5a28b88…`；
- 旧→新 artifact 映射共 20 根，与等价表一致。

**构建过程：**
- `numpy_state_before_build`：`6bf926f1d14551e52669c47a84e3a81c08ae0e78c6d34a8af8ea99cded7548c9`，与 `seed_all` 刚结束时的 `numpy_state_sha256` 相同；
- shuffle 调用 20 次，`shuffle_problems` 为空，`membership_problems` 为空；
- `build_dataset` 用时 1.67 s。

**loader_record 全文：**
```json
{"batch_sampler": "torch.utils.data.sampler.BatchSampler", "batch_size": 128, "collate_fn": "entry_samples.IdentityTrackingDataset.collate",
 "dataset_mro": ["unitraj.datasets.autobot_dataset.AutoBotDataset", "unitraj.datasets.base_dataset.BaseDataset", "torch.utils.data.dataset.Dataset", "typing.Generic", "builtins.object"],
 "in_order": true, "note": "judged by loader_order_problems before identity_passed is written (r6, review v7 R3)", "num_workers": 4,
 "sampler": "torch.utils.data.sampler.SequentialSampler", "torch_version": "2.11.0+cu128",
 "tracking_mro": ["entry_samples.IdentityTrackingDataset", "builtins.object"], "train_shuffle": false, "worker_init_fn": null}
```

**来源字段：** job `e9dedfdf…`（与部署时一致），config `9b694320…`，code `52ff2d8c…`，run_id `93cb1d0971744869a24ca93d31f50263`。

**冻结 SHA（预跑时刻的值）：** frozen_h_manifest `b7f960c4…`，frozen_roots `02a572d0…`，formal_application `739f4681…`。

## 两次吞吐

| | workers 2 | workers 4 |
|---|---|---|
| samples/s | 159.75 | 277.85 |
| wall_s | 125.199 | 71.981 |
| 样本数 / 是否按请求顺序 | 20000 / 是 | 20000 / 是 |
| 单样本 p50 / p90 (s) | 0.00657 / 0.03089 | 0.00256 / 0.03953 |
| 计时开始时驻留比例 | 0.0 | 0.01579（97,986 / 6,204,497 页） |
| 驱逐 | 110.9 GB，407.1 s | 110.9 GB，400.0 s |
| M 的两倍（min(MemTotal, MemAvailable)） | 58,215,416 KiB | 58,102,468 KiB |
| 峰值 PSS | 1,393,605 KiB | 1,673,822 KiB |
| PSS `valid` | **false** | true |

**PSS 记录全文，workers 2：**
```json
{"alive_at_stop": true, "clock": "time.monotonic", "error": null, "expected_min_samples": 124, "first_begin_after_t0_s": -2.018798841163516e-05,
 "in_interval": 123, "incomplete": 0, "interval_s": 1.0, "interval_s_timed": 125.19888703300967,
 "invalid_reasons": ["123 complete samples inside the timed interval, at least 124 needed (0 late)"], "last_end_before_t1_s": 0.33178535199840553,
 "late": 0, "max_gap_s": 1.0311396869947203, "peak_pss_kib": 1393605, "peak_tree_size": 3, "samples": 123,
 "scope": "process tree of the job during the timed loop, at the samples only; not a continuous peak", "t0": 201440.404857605, "t1": 201565.603744638,
 "t_start_sampler": 201440.404609108, "valid": false}
```

**PSS 记录全文，workers 4：**
```json
{"alive_at_stop": true, "clock": "time.monotonic", "error": null, "expected_min_samples": 70, "first_begin_after_t0_s": -2.0798994228243828e-05,
 "in_interval": 70, "incomplete": 0, "interval_s": 1.0, "interval_s_timed": 71.98105500199017, "invalid_reasons": [],
 "last_end_before_t1_s": 0.9039523960091174, "late": 0, "max_gap_s": 1.0436391890107188, "peak_pss_kib": 1673822, "peak_tree_size": 5, "samples": 70,
 "scope": "process tree of the job during the timed loop, at the samples only; not a continuous peak", "t0": 201966.592200398, "t1": 202038.5732554,
 "t_start_sampler": 201966.592034636, "valid": true}
```

## workers 判定（`workers_verdict.json`，`9d980216…`，与 `terminal.json` 中 `detail.verdict` 完全相同）

| 字段 | 值 |
|---|---|
| state | `inconclusive` |
| reasons | `["workers 2: PSS sampling not valid (123 complete samples inside the timed interval, at least 124 needed (0 late))"]` |
| samples_per_s | 2: 159.745829008263；4: 277.85088728481446 |
| peak_pss_kib | 2: 1393605；4: 1673822 |
| m_twice_kib | 2: 58215416；4: 58102468 |
| resident_limit | 0.1 |
| order | `workers 2 first, then 4: cache and order effects are not separated (WK r2 saw them strong)` |
| 来源字段 | job `e9dedfdf…`，config `9b694320…`，identity `c118f8a7…`，code `52ff2d8c…`，run_id `93cb1d09…`（与 identity 的一致） |
| mapping | 20 根 |

判定在有效性这一步就停下了，所以没有进入速度和内存的比较。

## terminal.json（`3cab5f39…`）

- state 为 `inconclusive`，elapsed 1046.101 s，t_unix 1794073200.2488701（即服务器时间 01:40:00）；
- `detail.verdict` 就是上面那份判定的全文；
- note：`a prerun result; it starts nothing, reserves nothing and accepts no data`。

## 作业日志（`rows.jsonl`，`eeccee92…`，17 行；服务器时钟）

| 时刻 | 事件 |
|---|---|
| 01:22:34 | run_id、env、files、precondition（completed_verified，`28cf6e12…`）、process_lock |
| 01:22:39 | 子进程：frozen（无问题）、config（`9b694320…`） |
| 01:23:00 | dataset_built（`3ffda6be…`） |
| 01:23:04 | identity_child：`identity_passed` |
| 01:29:51 | 驱逐，然后读驻留比例（0.0） |
| 01:32:06 | loader_pass，workers 2 |
| 01:38:47 | 驱逐，然后读驻留比例（0.0158） |
| 01:39:59 | loader_pass，workers 4 |
| 01:40:00 | terminal：`inconclusive` |

作业自身的 stdout/stderr 只有 UniTraj 的加载日志和 `Seed set to 20261006`，没有 Traceback。

## 文件 SHA-256

| 文件 | SHA-256 |
|---|---|
| `terminal.json` | `3cab5f399a099ec93edb7604e1c193bb65e2db60fad2ab571e3e2f56146959b6` |
| `identity.json` | `c118f8a7f227ff50d77df0ef09add1564ad649a2b233919d1704cd1603499885` |
| `workers_verdict.json` | `9d9802161066fc8e6ae88e5975a453ad3e2d34ec7dcca0561ffdce0a92585be7` |
| `throughput_w2.json` | `b7d54947fb90059dbd8abebf3eb860b76925fe644871d42a9bada37c414a2afc` |
| `throughput_w4.json` | `f08dee2165b30e55f7de6cc33d3d186e99b1ed6e4aab47fad25d33bc0dc43fd3` |
| `config_v3.json` | `9b694320c18679ead8efd5100665a0bfde2dc7634e0d886bcbaab11e34925821` |
| `frozen_summary.json` | `2ef61456eb1dc8fe4a55095eaa958ab6c18ecb06c78cb9a7470ea76e03e40f53` |
| `rows.jsonl` | `eeccee92aaa0854f8e8042ee9b61653936f29625ae682ef32508dcf8da532afb` |
| `job.json` | `e9dedfdf132c3c1bf7c123d1cabcbed3041cfbdba776006b570e0879120bfa67` |
| `job_started.json` | `d0987ce12a6b2410812b96b52f38046b61fa10e04c4162c60eeb92640ccf63eb` |
| `stdout.txt` / `stderr.txt` | `4e5bb7d0…` / `fd5e50b9…` |
| `identity.stdout` / `identity.stderr` | `087a3764…` / `244129e0…` |
| attempt：`stdout.jsonl` | `063be74406301d03ca75b020dbaaba4d0591bba2a265ab9d6f0ea51516f308b2` |
| attempt：`attempt.json` | `a9e89770…` |
| attempt：`SSH_EXIT.json` | `fb5c0c57…` |
| attempt：`PAYLOAD.json` | `84427532…` |
| attempt：判定文件 | `72bd3896…` |
| attempt：`FILE_NAME_MAP.json` | `89a8a3b0…` |

## 说明（只陈述事实，不作裁定）

- **workers 2 为什么差一次：** 区间长 125.2 s，规则要求至少 floor(125.2) − 1 = 124 次。采样循环每采完一次再等 1 s，实际相邻间隔约 1.02–1.03 s（`max_gap_s` 为 1.031），所以只采到 123 次。复审 v7 R2 指出过这条计数规则会对长区间偏保守。其余条件都满足：首个采样在 t0 前 20 µs 开始，末个采样在 t1 前 0.33 s 结束，没有异常，没有不完整的采样，`late` 为 0。
- **按规则的后果：** 现有判定是 `inconclusive`，不是 `workers4_confirmed`，所以 `check_launch_vs_prerun.py` 会判失败；是否以及如何处理由用户裁定。规则规定不自动退回 workers 2。本作业已经结束，不会再自行启动；任何重跑都需要另批。
