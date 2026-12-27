# 补充 CL1017-14：139 在 07 证书验收后、08 训完前的空档，与 133 分段跑 MTR 07 的 0.1 m 噪声 [C01]

Tier 1 - 判错的代价是 139 白空几小时，或两台机器重复算同一段、或漏段；恢复途径：按段收据合并，缺段可补，不读标签，不碰主线账本 [N01]。
Action: run [C02]

写于 2026-12-11 23:43，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 负责人 23:43 同意 [C03]

139 的 07 证书算完并验收之后，到 08 终态核过、139 要跑 08 正式账本之前，这段空档用来跑 07 的 0.1 m 噪声 [N01]。

## 2 做法

- **开始条件：** 07 证书在 139 上算完并读回验收 [C04]。验收先做；它是 08 账本的前置，不让给噪声 [N01]。
- **先测零幅：** 在 139 上用 133 那份零幅测量脚本 [C02]，取同样的 32 窗测一次。全部逐位相同才起噪声 [N01]。07 正式账本就是在 139 上算的，这一步只要几分钟。
- **分段：** 133 与 139 从同一份段计划领段，不重叠、不漏段 [N01]。
  - 段大小、入口、收据格式都照 133 [C05]；
  - 每段收据写明主机；
  - 合并时按收据核对：覆盖完整、不重叠。
- **停止：** 08 终态核过，就在 139 上放“停新段”的标记，正在跑的段跑完就停。之后 139 照 CL1017 先跑 08 正式账本，再跑证书 A 段 [C06][C07]。
- **盘：** 照补充 10 的规则 [C08]。
  - 段写完就挪到 NAS；
  - 起新段前核 139 的可用空间：不少于 08 正式账本加 A 段要用的量（按 07 在 139 上的实际大小 55,027,705,840 B 计 [C09]），再加一段的实测大小。
  - 不够就不起新段。

## 3 不变

不读标签，不打分，不跑大幅度曲线，不碰别人的进程；补充 07、08、10、13 的其余内容不变 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 0cb57f26977cf28952f254c92b1b83d2bfda484b979037ea06b038eab25aad7c
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_2343_139_NOISE.md | 5 | contains "可以，抓住机会"
C04 | line | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 26 | contains "07 证书在 139 上算完，回读 READBACK_PASS"
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 5656e0af18949b1495e6f09c34115371eb563885c9cff687e1741e23efd5a856
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 1739366002b1a738219ad06354b7cc1546d619aa25b4887cb0b0d5e9624e3359
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_13_MTR_B_CORUN.md | 76ad145658e854562f0c21e9cd9a14235c92e7962471f40f9acc0c3077f6ce04
C08 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_10_MTR_133_ROOT_SPACE.md | 31a60e9b9ece57dae5ac26683d674acb8a7974abfde3fd2443d12f20a157fbe4
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP10_ROOT_SPACE_RECORD_20261211.md | 21 | contains "55,027,705,840 B"
N01 | nocode | 统筹对 139 空档跑 MTR 07 噪声的安排
```
