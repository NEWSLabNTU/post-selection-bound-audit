# 把关 CL986 交付：补充说明 05 读取后脚本定稿（接受）

Tier 1 - 写错的代价是在正式产物上算错补充说明 05 的描述量；恢复途径是改脚本重跑，正式产物与读数不受影响。
Action: read-only
写于 2026-12-06 12:40，统筹会话「科研（3）」，skills 发布 `T5\cl635_skills_release_active` [C01]。交付：`T5\cl986_keyan3_dispatch_womd_post_read_script\exec\REPORT_CL986.md` [C02]。

## 结论

接受。定稿脚本 `post_read.py` [C03] 照补充说明 05 冻结件 [C04] 第 2、3、5 节实现；第 4 节四项在演练 A 上实跑通过，四条应失败情形都失败。另有两处只涉打印的出入（见下），读数时以登记原文为准，不再改代码。正式四件 stat 显示都在。

## 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 脚本摘要 | 设备上重算 [C03] | 相符 |
| 首次运行前的验收计划 | `ACCEPTANCE.md` [C05]；SSH 6102 请求里含其摘要 | 先于首次运行记下 |
| 三颗原预测账本 HEADER 与 INDEX 的六个摘要 | `STEP1_RAW.txt` [C06]；正式配置 [C07] 中各出现一次 | 相符 |
| 正式四件只做 stat | `STEP1_RAW.txt` 的 formal_stat 四行 [C06] | 三颗 `ARM_GAINS.csv` 与 `joint/READINGS.json` 都在，只记了字节数 |
| x′ 与 x 的列、出手集合 | `scene_data`；补充说明 05 第 2 节第 1、2 项 | 相符 |
| D′ | `scene_data`：S0 行与所选行各取第一个最高概率模态，30 帧欧氏距离均值乘 1000；账本 traj 形状由预检定为 30 帧两坐标 [C08] | 相符，不用真值坐标 |
| 约束 | `main` 中 violations 一句，容差 1e-6 mm，只查 x′ | 相符 |
| 分点、G、σ、π、z、a | `grouping`、`summaries`、`main` | numpy 线性分点、严格大于；相符 |
| 合种子与带 | `banded` 调冻结 `draws.py`；先场景内平均再重抽 | 相符；锚点在演练上重现到 1e-9 mm 以内 [C09] |
| 小格规则 | `cell`：支持数不超过 4 只留个数与抑制标记 | 相符 |
| 读法与安慰剂 | `interpretation`、`placebo`：登记的种子流、200 次、无放回、假组在重抽中固定 | 相符，出入见 (b) |
| 第 5 节四格 | `scene_data` 两个指示量与 `main` 的四格 | 相符 |
| 不落盘 | 全文无写文件操作，只打印聚合 | 相符 |
| 演练四项与应失败 | `REHEARSAL_FINAL_RAW.txt` [C09] | 三颗违反数为 0、方向成立；安慰剂各 200 次；四条应失败都触发 |

## 两处出入（不改代码）

(a) G 为空而 σ 有定义时，登记要求报 V、V′ 为零 [C10]；脚本此时把 V 记为空，同时给“分组无区分力”且不出读法 [C11]。信息相同，报告时按登记写零。

(b) 对 x、带上端小于零的读法，登记原句没有开头的限定语 [C12]；脚本多了“在选择出手的场景内，” [C13]。报告时用登记原句。

交付报告说与原文的不同之处只有定稿时序，漏列了这两处。两处都只影响打印，不影响计算。

SUPERSEDED-OK ACCEPTANCE.md 是首次运行前固定的原始计划，用来证明计划先于运行；终版计划为 ACCEPTANCE_R3.md

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\REPORT_CL986.md | 94e351eb3185c57919385d61daa22c77b3618ffc02af73c7c698f26f687b5cf8
C03 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7
C04 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C05 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\ACCEPTANCE.md | a148d05032246b93112ec98bcee2e6f80fd6b28017e7934869540dace0ad1e3e
C06 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\STEP1_RAW.txt | 30e019d0c5b92a9b7136f5f5db03fc539fc8f2794c499a2275608064438205b0
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 123 | contains "arrays['traj'].shape != (n, 6, 30, 2)"
C09 | sha | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\REHEARSAL_FINAL_RAW.txt | c331a1f9d6a11b5df0567170635f4737115da70fc3a08f7670c11d8951137a1c
C10 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 33 | contains "G 为空且 σ 有定义时其贡献及 V、V′ 为零"
C11 | line | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 139 | contains "result['V']=None"
C12 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 57 | contains "上端小于零：“大位移组相对 N6 的净收益贡献低于该比例参照。”"
C13 | line | T5\cl986_keyan3_dispatch_womd_post_read_script\exec\post_read.py | 159 | contains "在选择出手的场景内，大位移组相对 N6 的净收益贡献低于该比例参照。"
```
