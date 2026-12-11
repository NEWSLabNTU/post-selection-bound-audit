# EVIDENCE_CL966_D2_SEGMENT_B_20261205：D2 B 段运行时才产生、之后要用的证据清单

Tier 3 - 写错的代价是读取之后 7b 凭据第 2 项缺一份只有那次运行才能产生的记录；恢复途径没有，只能再读一次。
Action: none
写于 2026-12-05 16:58，会话「留出线7b」。逐项来自 7b 凭据第 2 项 [C01]、登记 9.7 [C02]、F1 规格 [C03]、原派发第 2、4 节与补充 01 第 2 节 [C04][C05]，以及 WALK 的各步 [C06]。[N01]

| 谁要 | 证据 | 由谁写（流程中的位置与条件） | 只在什么时候拿得到 | 由谁比对、何时 | 状态 |
|---|---|---|---|---|---|
| 7b 凭据第 2 项：D2 的执行记录 | 开发集真值访问日志在启动前追加的一条，含表头摘要、解锁摘要、用途 D2、输出目录 | 执行方在发起命令之前手工追加，前后各记日志摘要与末条编号（补充 02）| 启动之前 | 「留出线7b」把关时 | 启动时补记（补充 02 规定）|
| 同上 | 运行记录：起止时刻、命令行、模块摘要、输入摘要、开表时刻与四个数组的摘要 | `d2_dayseries.py` 第 57、70–74、106–107 行写入内存，在每个结束出口写 `run_record.json` [C07][C08] | 进程活着时；每个出口都写 | 把关时与 CL231 配置所记数组摘要比对 | 运行保留 |
| 同上 | 动作身份检查表 | 第 100 行，开表之前写 [C09] | 开表之前 | 把关时 | 运行保留 |
| P7 | 内部检查表（16 行）| 第 156 行，比较器之前写 [C10] | 标签在内存时 | 把关时 | 运行保留 |
| P1（原派发第 2 节正对照）| 比较表：16 个点值与 CL231 `report_P7.json` 之差 | 第 162 行，写表之前写 [C11] | 标签在内存时 | 把关时 | 运行保留 |
| F1 第 2–6 节 | 日级表（三系统 × 40 车日 × 四列）及其摘要 | 第 167–177 行，仅在内部检查与比较都通过时写 [C12] | 标签在内存时 | F1 脚本读；把关时核摘要 | 运行保留 |
| F1 第 3–6 节 | 三种重抽的 SE、两个方差比、2E 范围、NA 及原因 | `d2_f1.py` 写 `s2/`，只读日级表 | 任何时候（可续跑）| 把关时按 P2–P5 | 运行保留 |
| 返回码与起止文件 | `start`、`s1.rc`、`s2.rc`、`rc`、`end` | `run_d2.sh` 第 35–44 行 [C13] | 运行时 | 把关时 | 运行保留 |

## 有意不保留的

- 逐窗口的组成量（U、theta2 项、F、F_excess）不落盘。F1 只用日级表 [C14]；逐窗口的开发集收益落盘会扩大真值的存放面，后面没有登记的分析要用它。若以后要，只能再读一次表。这是我的决定，不是负责人的裁定。[N02]
- 标签数组只在内存里，不复制、不写出。[N01]

## 结论

没有“拿不到”的行。启动前要补的是访问日志一条，由补充 02 规定执行方在发起命令前追加。[N01]

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 181 | contains "D2 的方法已冻结，执行及审定须在训练后、7b 及 confirmation 开放前完成"
C03 | sha | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0
C04 | sha | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 5058c8f3048dd75e3a2c8f106f54a37fa9109e9ca39bcb34181d4d8895451202
C05 | sha | T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_01_CL966_STEP2_SEGMENT_A.md | 040c223be3ca14f5f3be4be05e07e9f5ffdd21249577f0e66de7a8c7d041ed9b
C06 | sha | T5\cl966_heldout7b_d2_dev_dependence\WALK_CL966_D2_SEGMENT_B_20261205.md | 7a198f23b39f15f30c706002cd3ffce18376664086d4abd34f38fa33ae8b1048
C07 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 61 | contains "wjson(os.path.join(a.out, 'run_record.json'), rec)"
C08 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 106 | contains "rec['label_open'] = {'time': now()"
C09 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 100 | contains "wjson(os.path.join(a.out, 'actions_check.json'), achk)"
C10 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 156 | contains "wjson(os.path.join(a.out, 'internal_check.json'), ichk)"
C11 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 162 | contains "wjson(os.path.join(a.out, 'compare.json'), rows)"
C12 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 167 | contains "tp = os.path.join(a.out, 'day_table.csv')"
C13 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 44 | contains "s1=$rc1 s2=$rc2"
C14 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 23 | contains "每个 vehicle-day 携带同一个四维日级收益向量"
N01 | nocode | 证据清单的读法、出处与结论；不是对代码行为的新断言
N02 | nocode | 本会话的保留决定，未经负责人裁定
```
