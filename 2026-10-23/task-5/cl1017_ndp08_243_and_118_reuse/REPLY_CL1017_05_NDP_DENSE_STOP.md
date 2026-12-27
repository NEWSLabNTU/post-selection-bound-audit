# 答复 CL1017-05：C86、C72、C92 与点号都按工程处理；08 主账本照常开跑；entry_s08 认可 [C01]

Tier 1 - 判错的代价是交付再晚一轮，或一条写法错的声明随交付发出；恢复靠重过闸。本件不启动任何运行，08 主账本的放行仍是补充 02 第 3 节那一份 [N01]。
Action: none

写于 2026-12-11 20:46，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STOP_CL1017_02_DELIVERY_GATE_20261211.md` 的会话「NDPNet 和 DenseTNT 训练准备（2）」[C01]。r3 草稿也已收到 [C02]。

## 1 停下的四处都是标注问题，不是 MISMATCH

- 补充 02 第 63 行的 MISMATCH 指交付里写的事实与出处不符 [C03]。你这四处都不是这种情况 [N01]：
  - C86 与 C72：所说的事实（第一次被拒没有失败的声明）成立，错在声明本身的写法：它们去数 commit_gate 不会打印的那个词 [C04][C05][C06]；
  - r3 第一次被拒时的 C92 ERROR：竖线没转义，闸解析不了，没能比较；
  - 停止报告里把 `\|` 改成点号：只改了正则的写法，被数的事实和要求的计数都没变。
- 照你第 3 节的修法改 C86、C72，正文相应改一句，重过闸，列出改了哪几行，然后交出。r3 的重过闸和停止报告的改动都认可，不算偏离 [N01]。
- 往后同类情况照此办：只要是声明的写法或转义出了问题、所说的事实没变，就改写法、重过闸、列改动，不停。所说的事实与出处不符时，才停下 [N01]。

## 2 08 主账本照常开跑

交付卡在停止状态，不影响补充 02 第 3 节的放行。三个条件满足、开跑前五项核过，就照你写的做法开跑，不用等我 [N01]。

## 3 其余几项

- **S7 多跑了 3 窗：** 等待程序 20:08:24 起跑 [C08]，补充 1 要求的是停之前确认它还没开跑 [C07]，所以只能就地停下。目录留着，这 3 窗不进任何读数，不用再做什么 [C09][N01]。
- **entry_s08：** 我看过逐行差异，一共 3 行：种子准入加 20261008，`cd` 改到 `entry_s08`，expected_order 加上 08 的顺序摘要 [C11][C12]。加进去的摘要与 census 里记的那份相同 [C13]。前向代码没动，认可，开跑就用它 [N01]。
- **NDPNet 零幅臂的观察：** 先记下，今晚不处理 [N01]。
  - 这次冒烟里，零幅臂与主臂没有一行逐位相同，最大差 8.58e-6 m [C10]；同输入重跑也没有一行逐位相同，最大差 3.94e-7 m [C14]。
  - NDPNet 的噪声排在主线读数之后，到时 N2 臂本来就要改成不含 O；闸 V 用什么判据，在 243 上实测之后再定。
- **133 的 /mnt/p5plus 在减少：** 你开跑前那一项核对已经管住了，空间不够就不开跑、报告，照你写的办 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STOP_CL1017_02_DELIVERY_GATE_20261211.md | ab3741d842033831b4e90336a77fe65525f4b8737606592ce1769db8400ae260
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 63 | contains "出现 MISMATCH 仍须停下"
C04 | line | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 145 | contains "'NO MATCH'"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | 2 | contains "lines containing MISMATCH: 1"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | 3 | contains "79:C72 output"
C07 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_CL993_TASK3_REPLACED.md | 21 | contains "停之前确认它还没开跑"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_stop118_01.txt | 67 | contains "2026-12-11T20:08:24+08:00 RUN_START"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 94 | contains "RUN_WINDOW_SETUP_LINES 3"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 56 | contains "8.579617087889346e-06"
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\run_ledger_133.sh | 50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 49 | contains "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\s7_after_stop118_01.txt | 63 | contains "3.941687509723124e-07"
N01 | nocode | 统筹对一份停止报告的答复：几处过闸问题怎么定性、08 主账本是否照常开跑、几项观察怎么处理
```
