# CL999A 补充 01：把关结果与四项裁定（留出载入器、步骤次序、回执格式、P1）

Kind: supplement
Tier 1 - 判错的代价是连接代码在真实运行时用错载入方式或先开交接物后拒绝；恢复途径：本件只授权改连接代码与新写载入器并在开发集上核，可重做；不碰任何留出输入。
Action: run apply_dev_retry.py [C01]
写于 2026-12-07 00:14，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `REPORT_CL999A.md` [C02]。本件补充派发 CL999A [C03]，派发其余条款照旧。[N01]

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| 驱动摘要 | 本机重算 [C04] | ea55d505…，与报告一致 |
| 演练与旧入口相同 | 报告第 2 节 [C02] | 三个 system 文件逐数组相同；其余差异都在计划事先列出的字段里（执行方读数，241 上未核） |
| 验收 | 报告第 1 节 [C02] | P0、P2–P6 通过；P1 失败，原因是执行方自加的禁用片段误中 `prelabel.py` |
| 真实分支 | 报告第 3 节 [C02] | 没有留出载入器；真实模式下先开交接物后拒绝 |
| 回执 | 报告目录 | 报告旁没有 CLAIMS 回执，下次交付要过提交检查 [N01] |

## 1 裁定

1. **留出载入器：照规格写。** 规格写明留出集的特征由纯列函数实现，不给新日期编折 [C05]。所以新写 `load_heldout`：只调用已绑 `features_v1` 与 CL131 里的纯列函数，不读折文件、不编折；已绑模块不改。[N02]
   - 正对照：在开发集 2,915 个窗口上，新载入器给出的决策时特征与 F0 前 20 列，与已绑 `LabelFree` 的输出逐字节相同；依赖折的字段不出现。[N02]
   - 负对照：给它一个折文件或把某列换成别的列，必须被拒。[N02]
   - 规格要求 CL131 的封闭切分守卫只放行明确获批的 7b 入口，不靠改名或开发集解锁 [C06]：真实模式在配置阶段核已签批准记录与签署记录的摘要 [C07][C08]，不符即拒。[N02]
2. **步骤次序：真实模式在配置阶段拒绝。** 下一版在 `load_config` 里、打开任何输入之前，核完载入器、批准记录摘要、受保护回执与三份交接物的路径和摘要（只核摘要，不解析内容），任一缺失或不符即拒；交接物只在全部前提核过后才打开。[N02]
3. **受保护回执：用第二阶段的格式。** 安全键沿用 `protected_eligibility.py` 的输出格式 [C09]；回执字段由 CL999B 的生产脚本定，你这边按名读、缺字段即拒，不自定字段。两边对齐由我在两份交付都到后核。[N02]
4. **P1：用你的方案甲，另出第二版检查。** 代码目录下的文件按已绑摘要清单逐个精确比对；其余路径（含解释器环境）一律套禁用片段，禁用片段只用派发写的那些 [C03]。只在已存的读集轨迹上重跑，原第一版结果保留在报告里。环境里读到的四个 scenarionet 元数据文件，在第二版里会按片段核一遍。[N02]

## 2 要做的事

改出 `apply_heldout.py` 下一版（含 `load_heldout` 与配置阶段拒绝）、P1 第二版检查与验收计划增补（每条一行，含必须通过与应当被拒的情形；违规情形没被拒的那一行不接受），计划摘要在第一次运行前记下；在 241 新的一次性目录里重跑开发集演练与上面的正负对照；交驱动摘要、对照结果、走查表增补与报告，报告过提交检查。不碰任何留出输入，不连 243。[N03]

SUPERSEDED-OK REPORT_CL965_STAGE2.md 同目录的 CAP_CHECK 报告是同一阶段的补充交付，不取代第二阶段报告

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl131
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal
FORBID | 243 | *
FORBID | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl965_heldout7b_apply_entry\exec\apply_dev_retry.py | c66dd89c2e9a207be691789e35ac3a054e0f7b6a505c312189870fa148c0d009
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A.md | 1dd84eb0d1d4b4da92f09cd69e67e8a2a988ee93c85d67a02b27d63d2183bf8a
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999A_APPLY_GLUE.md | cb57b35877914cb76b92bf69330b59248bd790a3c0403da95605984ed18682dd
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout.py | ea55d505a8bd35b7aea3e89001548b50cb76a0b68987cc616719b385ba2e5ed6
C05 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 98 | contains "Implement the held-out transform from its pure column functions; no invented folds for new days."
C06 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 98 | contains "The CL131 closed-split guard requires an explicitly authorized 7b entry, never a renamed split or a dev unlock."
C07 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C08 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C09 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
N01 | nocode | gate table and scope of the supplement
N02 | nocode | my rulings on the four questions, with reasons in the sentences
N03 | nonacceptance | the failing cases belong to the executor's own acceptance plan; this supplement names no failing case itself
```
