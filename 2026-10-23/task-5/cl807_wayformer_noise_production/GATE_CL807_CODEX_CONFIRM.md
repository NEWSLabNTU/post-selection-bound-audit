# CL807 Codex 确认审查（REVISE）核对记录

Tier 2 - 核错的代价是派发 r4 带着说过头的对账门、漏核的适配器传参或不能失败的打分子项进入建码与演练；恢复途径是 r4 发送前可改，本记录不放行任何运行。
Action: none
写于 2026-11-30 20:36，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，提交检查 v5）。被核：确认审查 [C01]（34 行，全文已读），针对派发 r3 [C02]。

## 1 逐项核对（项目｜出处｜结果｜处置）

| 项目 | 出处 | 结果 | 处置 |
|---|---|---|---|
| 对账门的“必须失败”说过头 | 计数是逐抽指示量之和；窗 459、683 四种计数全为 0（我用脚本读逐窗表核过 [C03]） | 属实；同一槽内向量互换、两个零计数窗互换、遇逆序返回任意他序的排序器都不改计数 | 采纳。r4 降为对账；加直接窗号核对（生产 w 映射逐窗等于表中 `window_index`）；必须失败的反例改为会改变计数的情形 |
| R 版没核实际送入适配器的参数 | 规格 [C04][C05]；r3 第 2.1 节第 2 项只写四字段构造 | 属实，r3 把冻结要求收窄了，是我的错 | 采纳。两版每个正幅行核智能体张量、有效位、地图、地图掩码、目标索引 |
| 打分函数不做并列取最低、不做掩码 | `scoring.py` 收已选 Top-1 [C06]；掩码在读真值处 [C07]；并列取最低在适配器 [C08][C09] | 属实 | 采纳。把两项绑到生产代码真正做的位置 |
| 底本交替收益案例消费的是 `score_draws` | `cl286_constructed.py` [C10] | 属实；我在 r3 引成了打分函数的出处 | 采纳。r4 改引打分函数自己的 +3000/−1000 案例 [C11]，`score_draws` 类案例列入待过子项 |
| 选择函数夹具 L ≥ 32 | k=31、L=32 时 N1b 共 992 抽，第 992 抽不存在 [C15] | 属实 | 采纳，改为 L > 32 |
| R 门一遍覆盖两版要后段路径相同的证据 | 规格 [C12] | 属实；版本相关处理可能让 S 走不同的后段 | 采纳。给证据则一遍，否则另一版路径也跑 |
| 演练前第七闸未全过，阶段次序偏离须在演练前裁定 | 负责人 20:26 裁定 [C13] | Codex 写确认审查时不知道这份裁定。裁定原话只要求这些子项在冻结前、读真值前通过，没有给任何 GPU 工作设条件，所以已覆盖演练 | 不另请裁定；r4 第 2.3 节写明裁定覆盖演练与长跑，偏离写进本派发与长跑放行 |
| 跨种子核对从 GPU 前移到封存前 | 规格 [C14] | 属实，是次序变化 | 采纳为披露：某颗在三份账本齐前开始生产时，其放行记录写明；跨种子核对仍在封存前完成。是否这样开，长跑放行时再定 |
| 窗号 A、等价性 B | Codex 逐行核了 29,150 行 | 与我的核对一致 | 无需改 |

## 2 有价值与无价值

全部 MUST 都有价值，没有钻牛角尖的：三条是我的错（对账说过头、R 传参收窄、打分子项绑错位置），两条是低成本的补强（L > 32、R 共用证据）[N01]。演练次序那条已被负责人裁定覆盖。跨种子次序那条只需在放行记录里披露。

## 3 是否再开确认轮

不开。r4 的改动都是照 Codex 的意见收严，没有新的设计；若负责人要求，可再发一轮只核差异。

```claims
N01 | nocode | 对审查意见价值的归类，不是对代码的断言
C01 | sha | T5\cl807_wayformer_noise_production\CONFIRM_CL807_CODEX.md | c538499527f4a8bd7262e4ff058506b49dfdf57efea4e0f81f8be7d58c890ce8
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r3.md | 87de1aa31bedeb613231e66e15be6cb08bdd330f2e7fac1f5bbec4df7f8d7011
C03 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C04 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 68 | contains "模型消费的字段在 adapter 传参处检查"
C05 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 54 | contains "即将交给 adapter 的地图、mask、索引"
C06 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 71 | contains "trajectory, probability, top1 = prediction"
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 40 | contains "if not mask[:FRAMES].astype(bool).all():"
C08 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 120 | contains "top1 = np.argmax(probability, axis=1).astype(np.int16)"
C09 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 56 | contains "if not np.array_equal(np.argmax(probability, axis=1), top1):"
C10 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 97 | contains "J0, g = AN.score_draws(ES, arr, noise, gt, mask)"
C11 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 80 | contains "C.eq('D of R(1,0): 4000 - 1000', rows[3]['D_mm'], 3000.0)"
C12 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 76 | contains "须能从调用链排除后段按方法改变行位、批形、格式的分支"
C13 | sha | T5\cl807_wayformer_noise_production\RULING_CL807_STAGE_ORDER_20261130.md | 625037861e51da730d2958a33ba313732f164ce5eff098b39aa4f12d610fc499
C14 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 80 | contains "三颗的窗口、身份、抽角次序一致"
C15 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 54 | contains "return q < k * n"
```
