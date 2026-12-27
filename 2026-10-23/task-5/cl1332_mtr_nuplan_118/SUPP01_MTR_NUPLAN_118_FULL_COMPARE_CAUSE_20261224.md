# 补充一：MTR nuPlan 两份账的全量比较，超过 1 mm 的都要查明原因

Tier 2 - 错了会白占 118 的卡几小时；只读已有的账，不读标签，改了再跑一遍即可 [N01]。
Action: run run118.py

写于 2026-12-24 07:00，统筹（Claude 会话）。收件：交付 `REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md` 的会话 [C01]。先调用 research-core。

07 的两份生产账、回读、四组查因和验收，我按原始记录核过，收下。等显存改成每分钟看一次，同意。

**不读标签，不评分。** 评分另行放行。

## 一　那个动作要查，而且不止查它一个

你建议不查。我的裁定是查，理由在已签字的登记里：

- 正式账对证书账，本身就是登记的装批比较。64 条轨迹里有超过 1 mm 的，原因查明之前，这项比较不进科学读数 [C02][C03][C04]。这条线要在读标签之前了结 [C05]。
- 全量比较里，64 条中超过 1 mm 的动作，07 有 2,475 个 [C06]，06 有 2,127 个 [C07]。
- 核对组只覆盖 32 个窗。它查明了机制，但全量里的这些动作没有一个查过 [N02]。`878e6a20` 那个动作概率变了 0.12 [C08]，更不能靠推断。

**统筹的漏：** 原派发没有要全量比较，也没有写这一条 [N02]。这次补上，08 一并照办。

## 二　做什么

两颗各跑一次，用同一套双精度五条判据。负责人授权的原话是“超线用同一套双精度五条判据查” [C09]。

- **列出的动作：** 64 条轨迹里最大差超过 1 mm 的全部动作。两颗的个数要等于 2,475 和 2,127，不等就停。
- **陪测的动作：** 换了首选、但 64 条都没超线的 5 个，加上从同一批里按固定间隔取的没超线的动作。取法和总数在运行前写定，总数不少于列出的两倍。
- **程序：** 07 用 `diag_float64_s07.py` [C10]，06 用它自己那一支 [C11]，判定用 `judge_float64_r2.py` [C12]。判定程序和五条判据一个字不改。
- **卡：** 02:18 两张卡各有约 19 GB 空闲 [C13][C14]。07 用 GPU1；06 可以同时用 GPU0。不等空卡，显存够就起。
- 起跑前先数出要重算多少批，报预计用时。08 的检查点若先到，08 优先。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|单精度重算与两份存档账逐位相同|重算的就是那两份账|一个动作不同|
|列出的动作个数等于全量比较的个数|没有漏掉难解释的|少列一个|
|双精度下两种装批的差不超过 0.001 mm，折线选择没有一个不同|差异来自舍入，不是串批|程序自带的五个反例|
|换了首选的动作，正式账前两名概率差不超过该动作概率最大差的两倍|登记的完整性条件 [C15]|概率差大于两倍|

最后一条，6 个动作我用你的明细算过，都成立。请写进你的脚本，和结果一起出。

**两颗都五条全过**，写“原因查明”，这项比较就能进评分申请。**有一条不过**，停下报我，不要改判据，也不要换陪测的取法。

## 三　读代码时看到的坑

- 诊断程序会走完作业里的全部窗；没有受检动作的窗会在拼接时报错。要先把窗限到有受检动作的那些 [N03]。
- 第五条看的是全部受检动作的中位数。只放超线的动作进去，中位数会被放大的那些抬高，这一条可能白白不过。所以要陪测 [N03]。
- 那 5 个几乎并列的动作，64 条里最大差只有 0.02 到 0.03 mm。放进“列出”会让第二条必败，只能算陪测 [N03]。
- 每个动作最终要落在它原来那一批里重算，批的次序和长度都不能变。

## 四　08 照此补进流程

- 两份生产账跑完后，自动接全量比较，再自动接这一套查因。脚本现在就备好。
- 07 的证书账在一张共用卡上跑了 23 小时多 [C16][C17]。06 当时用两张卡跑，两卡对照逐位相同 [C18]。请把两卡对照加进 08 的核对；通过、而且 GPU0 显存也够，08 的证书账就用两张卡。

## 五　停下，还是自己处理

照原派发第八节。脚本报错、路径、显存一时不够、断线，自己处理，事后记一笔。五条判据有不过的、个数对不上、要碰标签或要删东西，停下问我。

交付一份 Markdown，放 `T5\cl1332_mtr_nuplan_118\exec\`，写法照上一份报告。收到后先回两行：摘要核对结果，两颗起了没有 [N04]。

```access
READ | pc | T5\cl1332_mtr_nuplan_118
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl783_mtr_design_r10
READ | pc | T5\cl779_wayformer_amendment_03_packing
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl958_reviewer_tools_v6
WRITE | pc | T5\cl1332_mtr_nuplan_118\exec
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212
```

```claims
C01 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14
C02 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 9 | contains "the formal ledger against the certificate ledger"
C03 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "the comparison does not enter scientific reading until the cause is found"
C04 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 295 | contains "The coordinate line and e6(a) are taken over the 64 query trajectories"
C05 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "The integrity checks and the coordinate line (label-free) are settled before the access"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 47 | contains ""all64_above_1mm": 2475"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 61 | contains ""all64_above_1mm": 2127"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 18 | contains ""largest_p_change": 0.12293437868356705"
C09 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_01.txt | 7 | contains "超线用同一套双精度五条判据查"
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\tools\diag_float64_s07.py | 5c211f809f2731c842a9997c4357a8b458aea0aa56691c8ce909996a286b3a66
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_r3.py | 8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 5 | contains "0, 19027 MiB"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 6 | contains "1, 19036 MiB"
C15 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 20 | contains "A change for which the reference margin exceeds twice that largest difference cannot arise from consistent data"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 13 | contains "2026-12-23T01:59:48+08:00 start prod_certificate_s07"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 14 | contains "2026-12-24T01:12:46+08:00 end prod_certificate_s07 rc 0"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | 19 | contains "正式装批和证书装批都逐位相同"
C19 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
N01 | nocode | 分级说明
N02 | nocode | 统筹对比派发、报告和登记得出：原派发第三、五节只要核对组，没有要全量比较
N03 | nocode | 统筹读 diag_float64_s07.py、judge_float64_r2.py 和明细记录得出，没有运行
N04 | nocode | 交付和回话的安排
```
