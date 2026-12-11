# CL829 r2 补充 03：本任务的完整访问清单（机器核对），补上 WOMD 归因要读的 raw_identity

Tier 1 - 写错的代价是执行方再次因读写范围停下；恢复途径是本清单经脚本核对过，新增的都是只读的身份元数据。
Action: run [cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py]
写于 2026-12-01 12:39，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：执行会话“MTR正式训练入口执行”。本补充与 r2、补充 01、补充 02 一起读；清单与它们有出入时，以本清单为准 [N01]。

## 0 为什么有这份清单

- 今天这条线已经三次因为我的派发停下：写入范围矛盾、第 0001 批没点名、另三处输入没给。原因是我只核对自己写出的句子，派发漏了什么我的检查看不见。
- 现在每份派发都附一个访问清单，由脚本核对 [C02]：
  - 要求读或核对的文件，是否落在禁止范围里；
  - 被绑定脚本命名的路径，是否都在读或写的授权内；
  - 被绑定脚本是否会写到只读的地方。
- 这次核对查出了一处我又漏掉的：归因脚本还要读 WOMD 转换目录下各分片的 `raw_identity.jsonl` [C03]，r2 与补充 02 都没有给。下面第 241 段补上。它只含场景身份，不含标签。

## 1 访问清单

```access
READ   | pc  | T5\cl722_mtr_trial_dispatch
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl823_118_mtr_short_test
READ   | pc  | T5\cl649_three_model_tech_survey\repos\UniTraj
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /tmp3/thsxw_wf/repack/lzf
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/frozen
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ   | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128/src
WRITE  | 142 | /tmp3/thsxw_mtr_formal
READ   | 241 | /home/thsxw/cl722_supp06_20261129
WRITE  | 241 | /home/thsxw/cl722_supp06_20261129/training_identity_disclosure
READ   | 241 | /mnt/evo/thsxw/womd_train/cl211_logs
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2/*/raw_identity.jsonl
READ   | 241 | /home/thsxw/cl417_evo_relocated/womd_train/cache_v2
READ   | 241 | /home/thsxw/womd_training/cl213
WRITE  | 241 | /home/thsxw/mtr_formal_241
RUN    | 241 | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py
NOWRITE| 241 | /home/thsxw/cl722_supp06_20261129
NOWRITE| 241 | /home/thsxw/cl417_evo_relocated/womd_train/cache_v2
NOWRITE| 241 | /mnt/evo/thsxw/womd_train
READ   | 241 | /mnt/evo/thsxw/womd_train
READ   | 243 | /mnt/disk1/thsxw/cl722_supp06_20261129
READ   | 243 | /mnt/disk1/thsxw/cl722_supp04_20261129
READ   | 243 | /mnt/disk1/thsxw/cl447_wayformer_h5/h5
WRITE  | 243 | /mnt/disk1/thsxw/mtr_formal_243
READ   | 118 | /home/thsxw/labdrive_home/mtr_womd_lzf_v1
READ   | 118 | /home/thsxw/labdrive_home/cl820_sample1024
WRITE  | 118 | /home/thsxw/mtr_formal_118
WRITE  | 118 | /home/thsxw/labdrive_home/mtr_formal
FORBID | 118 | /home/thsxw/labdrive_home/cl815_readtest
FORBID | 118 | /home/thsxw/labdrive_home/Drive
```

## 2 怎么读这份清单

- **NOWRITE：** 表示我追过归因脚本的写入，它只写在新建的 `training_identity_disclosure/` 下 [C04][C05]，不写清单里这几个只读位置。
- **241 的 `/mnt/evo/thsxw/womd_train`：** 只读的部分只有两处：CL211 的日志，以及各分片的 `raw_identity.jsonl`。归因脚本按自己的设计读这两处 [C03][C06]。转换后的场景文件本身不读：脚本只取 `raw_identity.jsonl` 每行 `converted_file` 的文件名 [C08]。
- **来源：** 各条目出自 r2 第 131–133、136 行与补充 02 第 1 节；r2 里只给了名字、没给路径的位置（CL807、CL788 的目录，CL823 的服务器目录，nuPlan MTR 输入目录）不进清单，按 r2 原文处理，要用时第 1 步查明后报。
- **数据禁区照旧：** 开发集、留出集、确认集与评估的数据和标签一律不读（r2 第 2 节第 9 条）。清单里没有列出的路径，按补充 02 第 2 节处理：环境、代码、证书可以读；数据要停下问。
- **第 0 步：** 你可以用同一个脚本核这份清单 [C02]：`python3 access_block_check.py --t5 <T5 根> <本文件>`，结果应为 0 个拒绝 [N02]。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl834_reviewer_dispatch_conflict_check\access_block_check.py | 1f462762edd5f415b6c3a7467d92210c6da63c08ef5acf6f0aa733f39bd992eb
C03 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 67 | contains "raw_identity = LAB / 'converted_v2' / shard / 'raw_identity.jsonl'"
C04 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 132 | contains "out = ROOT / 'training_identity_disclosure'"
C05 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 141 | contains "with (out / 'summary.json').open('x'"
C06 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 102 | contains "for line in bound(LOG / 'full_sample_identity_manifest.jsonl', LEGACY_SHA).splitlines():"
C08 | line | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | 71 | contains "path = Path(row['converted_file'])"
C07 | exec | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
N01 | nocode | 文件之间的优先规则
N02 | nocode | 第 0 步可用的核对方法
```
