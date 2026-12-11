# CL829 r2 补充 04：两个次序问题的裁定，WOMD 参照改为 v2 运行

Tier 1 - 写错的代价是 MTR 的训练次序与参照模型对不上，或聚类输入未定；恢复途径是清单与聚类都还没产生，次序由回放得出、可重做。
Action: read-only
写于 2026-12-01 12:56，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：执行会话“MTR正式训练入口执行”（最近交付 `T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP1_TRAINING_ORDER.md` [C02]）。先读补充 03 [C03]，再读本补充。

## 0 审查方的错误

- **r2 第 7 条写成了只有一个次序 [C04]。** 我没读 UniTraj `get_data_list` 在根内按 `data_order_seed` 打乱的代码，所以没写出三颗种子的次序各不相同。你回放出三种排列，这一停成立。
- **补充 02 给错了 WOMD 配置的位置。** 它引的 v1 路径出自 CL213 的开训报告 [C05]。11-15 负责人裁定停下重开，`data_order_seed` 改为等于 `seed` [C06]，v1 两个目录已改名作废 [C07]。正式参照是 v2 的三个运行 [C08]。这一点我没顺着取代关系查下去。你提的备选“用开训报告的 20261008 加 CL211 清单”也因此不能用：那个值已被裁定作废 [C09]。

## 1 裁定（科学约束不变：成员按物理身份、计数相等、不读开发集/留出集/评估数据）

- **成员：** 每个数据集只有一份物理成员集合，三颗种子共用。
- **次序：** 每个数据集、每颗种子各存一份有序清单，等于参照模型同一颗种子的实际次序，经物理身份映射到 MTR 组名。
  - nuPlan 的参照是 Wayformer 同一颗种子。
  - WOMD 的参照是 AutoBot v2 同一颗种子，三颗都是 `data_order_seed = seed` [C10]。
  - 次序用参照入口自己绑定的代码和配置回放得出，做法与你在 142 上对 nuPlan 第一根的回放相同。
- **MTR 入口按清单原样喂数据，不再打乱。** 验收计划里加一行性质：入口实际产出的前若干批，其物理身份序列等于该种子清单的对应前缀。必须失败的用例：把清单里相邻两条对调。
- **聚类：** 两个数据集都用 20261006 那份有序清单作聚类输入，KMeans 种子仍为 20261201 [C11]。这是事前指定，不随结果改。
- **WOMD 的配置来源：**
  - 本机有 v2 准备配置的副本，摘要登记在 CL213 的摘要表 [C12][C13][C14]，前两颗还有实际配置的原字节副本 [C15][C16]。
  - 241 上 v2 运行目录下的配置只读，用来确认。找不到就记录下来，改用本机副本继续，不为此停下。
  - 开训报告里作废的 20261008 不用于前两颗 [C10]。

## 2 常设授权：提交检查对你自己草稿的标注类拒绝

- 对象是 commit_gate 对你本会话写的、尚未交付的草稿给出的标注类拒绝：
  - 缺 C 或 N 标注；
  - 期望词或代码断言没有标注；
  - 手写了时间。
- 这类拒绝属工程问题，不按纪律 A 第 6 类停下 [C17]。做法是：
  - 补标注；或者在不改实质内容和判据的前提下改写措辞；
  - 然后重新送检；
  - 拒绝回执原样留着，交付里列出改了哪几行。
- 声明与原文不符（MISMATCH）仍然停下。
- 自本补充收到起适用，不追溯。

```access
READ   | pc  | T5\cl213_womd_training
READ   | 241 | /home/thsxw/womd_training/cl213/restart_v2
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec
FORBID | 241 | /home/thsxw/womd_training/cl213/womd-s20261006-v1_VOID_data_order_seed
FORBID | 241 | /home/thsxw/womd_training/cl213/womd-s20261007-v1_VOID_data_order_seed
```

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP1_TRAINING_ORDER.md | 9707361350aaf2f9456a47f570cf4d343ef6dd06e98a3ccd901b62c0ed1161b2
C03 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md | d8e8a1eab5e83bdca27d45f40bda7ea44404a586b1cc06d3d1468727b91eeaa4
C04 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 47 | contains "冻结次序照 Wayformer 正式训练的实际次序"
C05 | line | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_02_CL829_R2_READ_SCOPE.md | 54 | contains "womd-s20261006-v1/configs"
C06 | line | T5\cl213_womd_training\RULINGS_2026-11-15_1826_data_order_seed.md | 5 | contains "同意停下重开"
C07 | line | T5\cl213_womd_training\REPORT_CL213_RESTART.md | 28 | contains "womd-s20261006-v1_VOID_data_order_seed"
C08 | line | T5\cl213_womd_training\REPORT_CL213_RESTART.md | 43 | contains "/home/thsxw/womd_training/cl213/restart_v2"
C09 | line | T5\cl213_womd_training\REPORT_CL213_RESTART.md | 39 | contains "20261008 → 20261008"
C10 | line | T5\cl213_womd_training\REPORT_CL213_RESTART.md | 37 | contains "20261008 → 20261006"
C11 | line | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 29 | contains "**20261201**"
C12 | sha | T5\cl213_womd_training\restart_v2\CONFIG_PREPARED_20261006.json | 65e32d7a32e2f81e0b3d1c2de6c708a511146380cc993ec22d2b90387e0190d8
C13 | sha | T5\cl213_womd_training\restart_v2\CONFIG_PREPARED_20261007.json | 152dfa580379ff0008c7beb5f68e0383ae6fe73f202c19f297679a413fb204b0
C14 | sha | T5\cl213_womd_training\restart_v2\CONFIG_PREPARED_20261008.json | 1937628e14c0ad6c110cbef3d74045d8e2b9281a8147266747515f3e09b5b8d2
C15 | sha | T5\cl213_womd_training\restart_v2\config_actual_20261006.json | 9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa
C16 | sha | T5\cl213_womd_training\restart_v2\config_actual_20261007.json | 78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4
C17 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 19 | contains "任何工具、守卫或检查拒绝执行"
```
