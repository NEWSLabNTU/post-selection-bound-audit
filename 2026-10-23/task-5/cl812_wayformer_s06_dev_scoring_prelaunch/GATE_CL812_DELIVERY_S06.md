# CL812 交付把关：两入口与合成整链演练（20261006）

Tier 3 - 把关错了的代价是真实 F3 或打分访问建在没核过的入口上，读真值后失败；恢复途径是本记录只接受演练阶段，真实访问另有放行，放行前按入口代码重写走查与证据清单并送 GPT 一侧终审。
Action: none
写于 2026-12-01 09:58，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，提交检查 v5）。对象：交付报告 r2 [C01]。

## 1 结论

演练阶段接受。

- 入口代码我逐行读了：CLI，以及访问、前置核对、F3 组装与打分适配四个模块 [C02][C03][C04][C05][C06]。
- 下面核对表里每一项都对过入口代码或回执。
- 真实访问不放行。还缺的东西列在第 3 节。

## 2 核对表

| 项 | 依据 | 结果 |
|---|---|---|
| 入口与四个模块的摘要等于候选清单 | 本机重算 [C02]–[C06] | 相符 |
| 生产模式绑定 20261006 正式账本与检查点 | 入口第 59–62 行 [C07]；正式账本头部 [C08] | 检查点 aee1b31c 与头部相同；正式账本 INDEX 0010142d 与 3552 号核对相同 |
| 演练控制项不能用于 dev | 入口第 66 行 [C09]；访问模块第 64 行 | 有 |
| 解锁绑定计划 v1.0、种子、非草稿 | 访问模块第 52–54 行 [C10] | 有；过门函数还要求登记文件在磁盘上且摘要相符 [C11] |
| 打开前写访问记录，打开后读任何窗之前核整文件摘要，不符即标为不可用 | 访问模块第 112、119–135 行 [C12] | 有 |
| 每窗只取一次，拒绝外链与虚拟数据集 | 访问模块第 93–106 行；适配模块第 54–57 行 [C13] | 有 |
| 名次与 B10 回执按 CL807 格式核 | 前置模块第 16–55 行 [C14]；CL807 的窗集摘要以 `window_ordinals` 的键序算出 [C15]，绑定字段见 [C16] | 一致；窗集取自缓存或账本，CL807 断言两者相同 |
| 入口二另核证书 INDEX、F3 通过回执、处置门 settled/include | 前置模块第 56–72 行 [C17] | 有；exclude 在打开前拒绝 |
| 两种残差超限只标记、行照写；真值异常窗记原因不给分 | 适配模块第 11–42、54–72、94–96 行 [C18] | 有；异常窗另写 `INVALID_WINDOWS.json`，回执状态改为待负责人处置 |
| 正式先落盘，再做半径、证书、证书侧 F3 | 入口第 113–148 行 [C19] | 有；证书和证书侧 F3 的失败各自写失败文件 |
| 第 5、9b、12 项与 818 窗拒绝的回执 | 上一轮我已读的三份回执 [C20][C21][C22] | 相符 |
| 验收计划在首次运行前冻结 | 报告陈述，摘要 d4a016e7 本机相符 [C23] | 未核冻结时间，依据是执行方记录 |

## 3 真实访问前还缺的（按依赖次序）

1. CL807 的名次检查与 B10 同步门真实回执。CL807 的全量 CPU 作业已因训练护栏停下，等负责人裁定恢复；access 阶段在 CPU 阶段之后，还没跑 [C27]。
2. 证书账本完成、装批比较、处置门回执。
3. 用完整真实配对跑一次整链演练（补充 01 第 2 节第 3 项）。
4. **生产登记文件放到 241。** 过门函数要在磁盘上核计划 v1.0 的摘要 [C11]，241 上还没有这份文件。可以现在准备，见补充 08。
5. **生产访问日志的做法。** 入口在请求指定的日志文件里按 `第 N 条` 编号 [C24]，共用日志在本机，入口在 241 上运行。做法写进补充 08，并在副本上试编号。
6. **真实 H5 的组映射。** 演练里的组名取自一份构建来历文件 [C25]。这份文件是否属于真实 H5 b31ee1e9 的构建，没有核。组映射缺窗会在打开之后报键错误，并耗掉这次访问 [C26]。补充 08 要求在不打开 H5 的前提下，从带摘要的构建记录核实。
7. 生产模式的 A1 回执，在真实正式账本上跑，不碰 H5。补充 08 一并做。
8. 第 1–3 项到齐后，我按入口代码重写 20261006 的走查与证据清单（r3），送 GPT 一侧终审，再写放行记录。

```claims
C01 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL_r2.md | c0d192bcd0f351962ecf9a96f97edba785c4652927312b4d82b9943f5c1a875b
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | b45668f89b03f05247ace38ce629f76d5f9a8e81f8a9a95f6195eba82d814df0
C04 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 8cd50b48c1cc56504064a7c61a89d91299b08ce9d1f5da9822a48f4fb8501f61
C05 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\f3_inputs.py | 7069c303dd60ce63e160236f1da569454d6620852450280fdbc9388a973cc0ae
C06 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\registered_scores.py | ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d
C07 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 61 | contains "'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'"
C08 | output | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | regex "checkpoint_sha256":"aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f" | exactly 1
C09 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 66 | contains "'rehearsal controls on dev'"
C10 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | 54 | contains "'unsigned unlock draft'"
C11 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 76 | contains "registration file missing or SHA differs"
C12 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | 135 | contains "whole H5 digest differs; access unusable"
C13 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\registered_scores.py | 56 | contains "label window requested more than once"
C14 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 52 | contains "'RANK action support differs'"
C15 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 92 | contains "self.wids = window_ordinals(self.cache['windows'])"
C16 | line | T5\cl807_wayformer_noise_production\code\run_cl807.py | 110 | contains "code_sha256=doc['code_manifest_sha256'], input_window_set_sha256=self.all_sha)"
C17 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 72 | contains "'packing excluded; owner ruling required'"
C18 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\registered_scores.py | 114 | contains "receipt.update(status='owner_disposition_required'"
C19 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 118 | contains "event(primary, 'formal_committed', receipt_sha256=formal_receipt, write_failures=failures)"
C20 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\PAIR_ACCEPTANCE_241.json | aad6c23bb141926a005f6166a82a698d9fecb822a816ded679b87b749d97b37c
C21 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S06_full_run_01_PROPERTY_9B.json | regex "equal_bytes": ?true | exactly 1
C22 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S06_paired_run_01_PARTIAL_TRANSFER_ACCEPTANCE.json | regex "gate": ?"preopen_refusal" | exactly 1
C23 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\ACCEPTANCE_PLAN_CL812_S04_S05_CANDIDATE_01.md | d4a016e7eedc8ff2697dfe9eb60a2de1e381aaae6a48e5418a387fad567703cb
C24 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | 77 | contains "## 第 {number} 条（CL812，{purpose}）"
C25 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\rehearse.py | 69 | contains "'group mapping provenance differs'"
C26 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\access_io.py | 96 | contains "key = self.group[wid]"
C27 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md | a520dfd5a1f564c1bbd06ea6c5d1ee5f0d6fb1c62aa49bf2acc6370fda1e1060
```
