# 裁定记录 CL879：逐动作末帧误差不写盘，改为读取时在内存里算、留聚合量

级别 1 - 本件改正 CL878 r2 的一项并交代要保持的性质；判断写错的代价是候选多重建一次。条文修订、演练 A、正式访问各自另行签字与放行，本件不放行其中任何一项。
Action: none
写于 2026-12-04 15:53，统筹会话「科研（2）」。收件：会话「AutoBot WOMD读真值审查」（最近交付 CL878_ENDPOINT_STORAGE_DISPOSITION.md [C01]）。research-core 现行版，提交检查 v5。[N01]

发送条件：负责人把本件转给你，即表示他同意第 2 节的内容。[N01]

输入：你的写盘边界核对记录 [C01]、CL878 r2 [C02]、dev34 候选。写入：由你转给执行方的修订与新候选。下游：读取前的条文修订、A 的放行材料。花费：无服务器、无标签。[N01]

## 1 审查方的错

CL878 r2 第 3 节第 1 条写“披露与现有逐动作 ADE 列同等对待”，这句是统筹写错的 [C02]。末帧误差是到单个真实点的欧氏距离 [C03]；同一场景三个不共线的预测末点加上各自的距离可以定出真实末点。逐动作 ADE 是三十帧的平均，没有这条恢复路径。规格禁止写入可还原的标签数组 [C04]。你按第 6 节停下是对的。[N01]

## 2 改正后的内容（负责人转发即同意）

1. 撤回 CL878 r2 第 1 节第 1 项与第 3 节第 1 条：逐动作末帧误差不写盘，在任何主机上都不落文件、不进日志、不进临时文件。[C02][C04]
2. W4 与 W2 的三秒 Top-1 FDE 配对均值照 CL878 r2 第 3 节第 2 条不变。[C02]
3. 新增三个聚合量：每颗种子读取时在内存里按 FDE 口径算出原生 E、合法替换 H、合法删除 Hdel。[N01]
   - 性质：赢家在 FDE 口径下重新选，不沿用 Top-1 ADE 口径的赢家；合法动作集合、L 的定义域、弃权与零机会场景的处理、场景集合与权重，各与现有三行相同 [C05]。
   - 输出形式：与现有三行相同的聚合形式，不带状态、门槛与读法；小格规则照旧。若沿用现有聚合形式需要新增聚合逻辑而不是复用，则报点值、单位与支持数，并在交付里说明。[C05]
   - 必须失败的情形：H 的 FDE 版本用了 ADE 口径选出的赢家；删除版用了 L 为零的场景。[N01]
4. 不变性照 CL878 r2 第 3 节第 3 条，新增字段数相应改为五个聚合字段、零个新列。[C02]

代价已知并接受：读取之后不能按 FDE 口径再划分子组或重选动作。[C01]

## 3 关于两条臂的逐场景收益

你的回答已够用：N6 与选择策略的逐场景 ADE 总收益与增量留在 241，翻模态分组可由原账本界定后汇总 [C01]。不为此改代码。[N01]

## 4 次序不变

五个聚合字段并进存在检查与 D 的同一轮读取前修订；经负责人转另一家族终审；候选重建一次；合成核对放进 241 的演练 A；随后交 A 的放行材料。CL877 的两条退回门槛继续适用。[N01]

## 5 遇到下列情形停下来问

内存里算 FDE 口径的赢家会使任一中间量经进程间通信、交换或崩溃转储落盘；任一现有登记输出的数值会变。说明是哪一条条文受影响。[C04][N01]

```access
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md
READ   | pc | T5\cl878_keyan2_ruling_womd_endpoint_outputs\RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md | 40e6956966760030e8fa2e67a81bd224e9fc0574f0ce6bd402f53cfbd9d501c1
C02 | sha | T5\cl878_keyan2_ruling_womd_endpoint_outputs\RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
C03 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\scorer\ego_scorer.py | 103 | contains "np.linalg.norm"
C04 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 439 | contains "reconstructable label arrays"
C05 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 172 | contains "max(0, highest legal replacement gain); abstain included"
N01 | nocode | 负责人裁定的记录、统筹的改正与要保持的性质；除 C03 一处外不是对代码行为的断言
```
