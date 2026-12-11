# 补充 02（CL965 第二阶段）：A1 三段录制在上限前的锚点数；必要时补一段超过 20 的 dev 录制做同序对账

Tier 1 - 只读加一次可重做的 dev 对账；写错的代价是“每段最多 20 个”的取点公式没有被正对照覆盖；恢复途径是重跑。本件不放行任何真值读取、留出访问或删除。[N01]
Action: run
写于 2026-12-06 00:23，会话「留出线7b」。收件方：交付了 `T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md` 的执行会话 [C01]。第二阶段已验收 [C02]，统筹复核同意，同时提出本件这一项 [C03]。[N01]

## 0 为什么

Task B 的配置规定每段录制最多取 20 个锚点，超过 20 时按公式等距抽 20 个 [C04]。A1 的 3 段录制在 dev 清单里分别是 15、20、20 行 [C05]：15 行那段肯定没触发上限；两段 20 行的录制在上限前有多少个锚点，现有记录里查不到 [N01]。如果都没超过 20，抽点公式就还没被正对照验证过。[N01]

## 1 要做的

1. 只读：用第二阶段同一个入口，报出这 3 段录制在上限前的合格锚点数，只报计数，按录制序号报，不打印录制名。[N02]
2. 若 3 段在上限前都不超过 20：从 dev 清单里另选一段 20 行的录制，用同一入口在 243 上枚举。先报它上限前的计数；若超过 20，再与 `dev2915.cbound.json` 的对应行做同序对账（期望值由脚本从该文件读）。若不超过 20，换下一段 20 行的录制，最多试 5 段，按录制序号从小到大；5 段都不超过 20，就停下报告。[N02]
3. 需要的数据库成员：按补充 05 的做法，只从压缩包解开这一段在 dev 清单里列出的成员，解到 `/mnt/disk1/thsxw/unitraj_av2_v1/cl965_stage2/` 之下 [C06]，不解别的成员、不删除。[N02]

## 2 验收性质

- P1 抽点公式被覆盖：对账用的那段录制，上限前的计数严格大于 20，抽出的 20 个键与 dev 清单逐个同序。应失败的情形：拿一段上限前恰好 20 的录制当作覆盖了公式 [C07]。[N03]

## 3 约束

不读真值、不碰留出集、不打开切分清单；输出只有计数、序号与对账结果，经录制名过滤；任何服务器上都不删除；SSH 经包装器 [C08]，只连 243。交付放 `exec2\`，报告带声明块并过提交检查，交付后停下。[N04]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同第二阶段派发
```access
READ   | pc  | T5\cl965_heldout7b_apply_entry\*
READ   | pc  | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl965_heldout7b_apply_entry\exec2\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl965_stage2
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C02 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C03 | sha | T5\cl971_keyan3_check_cl965_stage2\CHECK_CL971_CL965_STAGE2.md | 2364517f2a5dcb3e90a8c5b99f8b2f95988dda90f48beb28ee69db8ba5fbc276
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5954_10.4.42.243\stdout.txt | 31 | contains "floor((2*i+1)*n/(2*20)), i=0..19, when n>20"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP05.md | 36 | contains "录制序号 33（train_vegas_3，1 个文件，15 行）"
C06 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\s05_extract.py | bccb7117cb1b5b5fdb2f3434f30645b7cec2368a7eb987fc862336159a4c0213
C07 | plan | CL965S2B.P1
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的安排与理由
N02 | nocode | 要做的步骤，由执行方写脚本
N03 | nocode | 验收性质
N04 | nocode | 约束与交付
```
