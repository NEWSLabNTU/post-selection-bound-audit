# MTR nuPlan 06、07 开发集评分：证据清单（第 2 版）

Tier 3 - 开标签时没留下的证据，事后补不回；恢复途径：本件只列清单，不放行 [N01]。
Action: none

写于 2026-12-26 09:37。**本件代替 `EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225.md`** [C30]。配套：走查第 2 版 [N01]。

**结论：只剩两行现在拿不到，都是负责人的签字：打乱次序的处置、装批差异的处置** [N05]。签之前不能放行。

|谁要用|证据|由哪一行写|过了什么时候就没有了|拿什么比|状态|
|---|---|---|---|---|---|
|计划第 318 行，判定须两项上界都小于零 [C01]|F3.json：两项比较、窗数、身份摘要|入口第 103 行 [C02]|标签关上之后|复核脚本对主备两份|运行时会留|
|计划第 327 行，逐颗打分 [C03]|正式账 ACTIONS、WINDOWS、RECEIPT|入口第 116 行 [C04]|同上|同上；另用独立重算抽查|运行时会留|
|第二版计划第 89 行，正式回执先于证书 [C05]|ORDER 里的先后事件|入口第 118、129 行 [C06]|进程结束|对事件次序|运行时会留|
|严格数值界|FORMAL_RADII、CERTIFICATE_RADII|入口第 119、146 行 [C07]|标签关上之后|回执 status|运行时会留；失败就缺|
|每颗每用途只读一次|ACCESS.json、READ_COUNTS.json、日志两行|读标签层第 128、139、142 行 [C08]|标签关上之后|窗数 795 和 2,915；与日志编号对账|运行时会留|
|标签文件是登记的那一份|打开后算的整份摘要|读标签层第 118 到 134 行 [C09]|同上|与登记摘要比|运行时会留。事先只能看文件大小和修改时间，不去算摘要：那样要通读标签文件 [N02]|
|两份账是同一批动作|索引摘要、动作键|`index_mtr_ledger.py`|开标签之前|入口第 63、125 行|有。241 上的四套索引与 118 相同 [C16]|
|替换动作和槽位次序正确（RANK）|06、07 全量重建结果|`gate_evidence_mtr.py`|开标签之前|入口的前置检查 [C10]|有。两颗都过 [C11][C12]|
|换槽位次序，输出不变（B10）|06、07 各 100 窗的结果|同上|开标签之前|入口的次序处置检查 [C31]|**两颗都超线** [C19]，原因已查清 [C20]。处置件已备好，**差负责人签字** [C32][N03]|
|空槽位填充不影响输出（T3），登记要求打分前做 [C17]|06、07 各 4,059 个输入的结果|`t3_mtr.py`|开标签之前|只登记，不挡打分；入口不查|有。两颗都逐位不变 [C21][C22]|
|07 的原位写回对照，计划第 130 行 [C23]|100 窗全部替换的结果；首选位移和切换 [C33]|`writeback_mtr_r2.py`|不读标签，以后也能补|只登记，入口不查|有。两遍相同：143,158 个替换里 22 个换了首选，在 8 窗 [C41]|
|地图并列，全部 2,915 窗|并列组数、第 7 与第 8 近邻的并列|`map_ties_r3.py`|不读标签，以后也能补|只登记，入口不查|有 [C34]|
|输入核对（T1、T2、T4）|100 窗全部动作的结果|`t124_mtr.py`|开标签之前|入口不查|有，全过 [C18]|
|装批差异的原因和处置|两颗的五条判据结果；负责人的处置件|查因程序；负责人|开标签之前|`packing_gate.py` [C13]|原因有 [C14]。处置件已备好，**差负责人签字** [C32][N03]|
|装批比较的逐条差异文件|DIFFERENCES.jsonl，每颗约 1.5 GB|`packing_gate` 的比较步|开标签之前|回执里的摘要|有。241 上重做一遍，回执与 118 的逐字节相同 [C35]|
|程序就是核过的那一份|部署包清单、进程自己的启动记录|启动器|进程启动时|与本机包逐件比|两颗的包都在 241，逐件核过 [C36]；正式启动时再留一次 [N02]|
|用的是哪台主机、什么版本|主机名、Python、numpy、h5py|启动器|进程启动时|与 Wayformer 评分那台比|启动时要留 [N02]|
|策略收益没有被看过|本入口不算策略，不打印收益|入口全文 [N05]|—|读代码|有|
|逐动作三秒终点误差，“描述用”|ACTIONS 每行的 `descriptive` 一栏|`wfledger/scoring.py` 第 67 行 [C37]|标签关上之后|独立重算抽查 [C38]|**第三版起会留**|
|更正件第三节第 5 项：07 的事后赢家里有多少是切换过的动作 [C39]|评分后的私有得分，加写回对照的切换标志|打分写一半，写回对照写另一半|都落盘，不会没有|评分后另跑，不再读标签|两边都会留|

## 不会留下的

- 未来坐标和逐查询误差不落盘，全量演练里查过 [C15]。
- 得分只在 241 的私有目录和一份备份里，不拷到本机 [N02]。

SUPERSEDED-OK EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225.md 绑它的摘要，只为说明本件代替的是哪一份；内容以本件为准 [N01]

```claims
C01 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 318 | contains "nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0"
C02 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 103 | contains "persist_json(primary, backup, 'F3.json', out)"
C03 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 327 | contains "\| nuPlan 训练及标签前验收 \| 逐种子使用固定末 epoch"
C04 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 116 | contains "good, failures = formal_files.commit(formal"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 89 | contains "Formal scoring and its receipt precede certificate scoring in the same authorized access after F3"
C06 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 118 | contains "event(primary, 'formal_committed'"
C07 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 119 | contains "stage.radius_stage(primary, 'FORMAL_RADII'"
C08 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 139 | contains "json_new(destination/'READ_COUNTS.json'"
C09 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 127 | contains "valid = digest == request['h5_sha256']"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | 49 | contains "doc['status'] == 'pass' if gate == 'RANK' else settled("
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_rank_01.txt | regex ^ecd7b45e4a027ef1a94f2232954cffd12a21798b3343300761db276abb2d4bda  | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_rank_01.txt | regex ^601f4c38d0de7700f162c6a36db73be0cd16928c931ec328cab0c5f8de60240e  | exactly 1
C13 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 21 | contains "coordinate investigation needs the reviewer record and owner disposition"
C14 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_118_SUPP01_CAUSE_20261224.md | 10 | contains "07 的 2,475 个、06 的 2,127 个，全部重算过；两颗五条判据都全过"
C15 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PASS R12 no coordinates and no per-query losses in the outputs  | exactly 1
C16 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\index_all.log | regex  INDEX_SAME [a-z]+_s0[67] [0-9a-f]{64}$ | exactly 4
C17 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 373 | contains "时点：每个种子的最终 checkpoint 各做一次，在该种子的 dev 打分之前。"
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_01.txt | regex ^T124 \{.*"actions": 146358, .*"status": "pass", "windows": 100 | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_facts_10.txt | regex ^B10 0[67] .*"status": "over_line" | exactly 2
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^NEAR 0[67] .*"N1": true, "N2": true, "N3": true, "N4": true.*"status": "pass" | exactly 2
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^T3 06 .*"repeat_bitwise": true.*"status": "invariant", "support_as_registered": true | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readall_02.txt | regex ^T3 07 .*"repeat_bitwise": true.*"status": "invariant", "support_as_registered": true | exactly 1
C23 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 130 | contains "compact versus in-place writeback on every replacement"
C30 | sha | T5\cl1332_mtr_nuplan_118\exec\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | 9ccd970872f2c2431a7d96b9a15abe31691e8613ceb23ebd4bfa7b9a8354a470
C31 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\order_gate.py | 11 | contains "def settled(receipt_ref, receipt, decision):"
C32 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_dispositions_02.txt | regex ^DISPOSITIONS 2026100[67] PASS 16/16$ | exactly 2
C33 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\writeback_mtr_r2.py | 851afc9fa19e50cdafa9bdd4e1173a4aa20028276df99fb641c2702c9ca2de32
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_listdig_02.txt | regex ^MAP_TIES .*"status": "pass" | exactly 1
C35 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\packing_same.txt | regex ^PACKING_SAME 0[67]  | exactly 2
C36 | output | T5\cl1332_mtr_nuplan_118\exec\site241\out\d03_scoring_r3_01.txt | regex ^FILES_OK | exactly 1
C37 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 67 | contains "return dict(top1_endpoint_3s_mm=1000.0 * float(last))"
C38 | output | T5\cl1332_mtr_nuplan_118\exec\total_1225\records\full_s06.log | regex ^PASS R09 independent recomputation, (formal) .*"endpoint_checked": [1-9] | exactly 1
C39 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\CORRECTION_01_ORDER_READING_20261225.md | 28 | contains "报 07 的事后赢家里切换动作占多少"
C41 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_readwb_01.txt | regex ^WB07 r2 .*"replacements": 143158, .*"top1_changes": 22,  | exactly 1
N01 | nocode | 分级说明、收件人和配套文件
N02 | nocode | 我的安排或承诺
N03 | nocode | 没有做、没有量或还没有结果的事项；要别人定的事项
N05 | nocode | 由代码和回执直接读出的事实
```
