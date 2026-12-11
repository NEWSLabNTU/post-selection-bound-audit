# 派发 push_ho7b_01：补充分析计划 v1 与四份记录的时间戳推送（在套用正式运行之前）

Tier 3 - 推送不可收回；写错的代价是推上去的字节与本地文件不同，或推送晚于套用正式运行的启动；恢复途径：推错由后一次推送点名更正，不改历史。
Action: push push_ho7b_01.py [C01]
写于 2026-12-08 14:45，会话「留出线7b」。收件方：执行了 CL998 推送、交付 `T5\cl998_push_7b_approval\REPORT_CL998_PUSH.md` 的执行会话 [C02]。[N01]

**负责人把本派发发出，即构成他对这次推送的批准，包括清单所列 6 个文件的确切字节。** [N01]

## 0 推什么、为什么现在推

- 准备好的文件夹 `T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\`：6 个文件加清单 [C03]。[N01]
  - 补充分析计划 v1 [C04]（已按统筹三轮意见原地修订：三项都报登记的两条名义带，写明比值型与均值型的构造与不可用处置，供体比值按车日等权；供体比值的绑定条文定为 WOMD 补充说明 04 第 12a 项）：负责人要求它带时间戳、在接标签之前写定 [C05]；我又把它提前到套用正式运行之前，免得写在看过合并位之后。[N01]
  - 7b 已签记录第 12 项的勘误 [C06]、实际输入清单记录 [C07]、CL999D 锚点时间戳披露 [C08]：这三份原定随下次推送加时间戳。[N01]
  - 交接物复制与封存目录状态改变时间的披露 [C09]。[N01]
  - README（英文，说明推的是什么）。[N01]
- 这些文件里没有数据、预测、标签、真值、录制名或锚点时间戳。[N01]
- 推送脚本 `T5\cl999_push_ho7b_01\push_ho7b_01.py` [C01]：脚本体取自 CL998 的推送脚本 [C10]，只改常量与报告文件名，逐行差异另附 [C11]。CL998 用同一脚本体在同一仓库上推送成功并经新克隆复核 [C12]；CL995 那次的 WALK 与证据清单对这一脚本体的控制流照样适用 [C15][C16]。[N01]
- 祖先提交定为本地仓库当前的 HEAD 2b65bf76（12-08 Wayformer WOMD 那次推送）[C13]。[N01]

## 1 做什么

1. **第 0 步：**核本派发旁 CLAIMS 回执末行为 PASS、记录的摘要等于你收到的字节；核脚本与清单的摘要（C01、C03）。任一不符就停。[N01]
2. 在 `T5\cl999_push_ho7b_01\` 下运行 `python push_ho7b_01.py --check-only`（本机若 `python3` 只是商店快捷方式，用 `python`）。全部预检通过才往下。[N01]
3. 运行 `python push_ho7b_01.py`。脚本只加文件，不强推、不改写历史；任何一步失败它就停下并写报告。[N01]
4. 交付脚本旁的 `REPORT_PUSH_HO7B_01.md`：提交号、提交时刻、推送退出码、新克隆复核结果。[N01]

## 2 约束

- 不改暂存文件夹、清单或脚本；脚本停下就停下报告，不修、不换凭据或参数重试。[N01]
- 不连服务器。不打开名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的路径。[N01]
- 看不懂就经负责人问，不要猜。[N01]

## 3 之后

推送成功之后，补充分析计划交统筹「科研（6）」把关；套用正式运行派发 CL999F 在统筹放行后才发出 [C14]。这两步归我，不在本派发之内。[N01]

```access
READ   | pc  | T5\cl999_push_ho7b_01
READ   | pc  | T5\cl998_push_7b_approval
WRITE  | pc  | T5\cl999_push_ho7b_01
WRITE  | pc  | T5\cl141_timestamp_repo\repo
```

```claims
C01 | exec | T5\cl999_push_ho7b_01\push_ho7b_01.py | 1389f6730b77f46f4c6ed57e2a98452f397b8da7929791f0568710bf15ddac11
C02 | line | T5\cl998_push_7b_approval\REPORT_CL998_PUSH.md | 10 | contains "DONE: pushed and verified from a fresh clone"
C03 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\SHA256SUMS_push_ho7b_01.txt | 7c21508b2307c5ba742ffdbb020cdd1896965ca9343559c52e257920bf7d4fca
C04 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\plan\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d
C05 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 4 | contains "先写一份带时间戳的补充分析计划"
C06 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\records\ERRATUM_7B_STATEMENT_ITEM12_15_NOT_20.md | 996951b7c9afe876fe49e16a5637a19bab16ca0d33157d5f78aecde4bd2d12f0
C07 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\records\RECORD_7B_ACTUAL_INPUT_MANIFEST.md | ca0b3ea3e377b14a10e6cac0de552d6fa63e5768472dc0cbb5731ee27f3fa288
C08 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\records\DISCLOSURE_CL999D_ANCHOR_TIMESTAMPS.md | c33153e2a3f3af16c9a7c488ffd64ba7397d37ed9d0d36306991f3b70800d3ae
C09 | sha | T5\cl999_push_ho7b_01\staging\push_ho7b_01_2026-12-08\records\DISCLOSURE_HO7B_HANDOFF_COPY_CTIME.md | 0f99057b85db29bb56cdde138887678622e68a12b9556754fbb2baccc869a3c3
C10 | sha | T5\cl998_push_7b_approval\push_cl998.py | 0d0eb7fe2eca80520b7bbe57ca75398570676b515040fe7d94806f8a5e01a5f5
C11 | sha | T5\cl999_push_ho7b_01\DIFF_push_cl998_to_ho7b_01.txt | 070d4ef5e207a2655c520df10ab2c671bff07a7054a8fb72015dcb4a735759d9
C12 | line | T5\cl998_push_7b_approval\REPORT_CL998_PUSH.md | 6 | contains "commit 90a2573b981d61d85c3d058561d78b02c8fdf57d"
C13 | line | T5\cl999_push_ho7b_01\push_ho7b_01.py | 19 | contains "2b65bf7603e95f86f300170f3a2d47d97af52c51"
C14 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999F_APPLY_FORMAL_RUN.md | 5 | contains "统筹把关放行"
C15 | sha | T5\cl995_push_blindfit_seals\WALK_CL995_PUSH_20261206.md | 906e7ee8381f44090b48739e9cd3a89bb81bba95ba35079a26fa3b4cbb29e856
C16 | sha | T5\cl995_push_blindfit_seals\EVIDENCE_CL995_PUSH_20261206.md | aa13c1537a1968feaf78d33f56c7141a8f5aaf8572dc984ef00e05025c72952d
N01 | nocode | push dispatch: what is pushed and why now, steps, constraints and what follows
```
