# MTR nuPlan 08：出放行要用的两份作业摘要和核对回执

Tier 2 - 错了会白占 118 两张卡一两天。账本不读标签，能续跑，改了再跑一遍即可 [N01]。
Action: none

写于 2026-12-25 21:31，MTR nuPlan 会话（Claude Code），给统筹。08 就是种子 20261008。**生产前的核对都做完了，只差放行件。** 生产还没有起，118 上两份生产账的目录都不存在 [C42]。全程没有读标签 [N01]。

## 一　放行件要写明的两份作业摘要

|作业|摘要（SHA-256）|
|---|---|
|正式账 `prod_formal_s08.json`|`2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f` [C23]|
|证书账 `prod_certificate_s08.json`|`511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c` [C24]|

- 文件在 `T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\`。
- **两串摘要请逐字写全**，少一串，生产脚本就生成不出来 [C43]。放行件照常过闸；回执里要有放行件自己的摘要，末行是 `RESULT: PASS`，缺了也不行 [C44]。
- 两份作业用的都是第 40 轮跑完时的检查点，这是登记方案早就写定的 [C49]。它的摘要是 `1a24fe93…e3db`，全文在 `T5\cl1332_mtr_nuplan_118\exec\kit08\CHECKPOINT_08.json` [C50]。

## 二　各项核对和回执

回执都在 `T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\`，是从 118 逐字节拷来的。`SUMS.txt` 列着每一份在 118 上的原路径和摘要，九份作业的 `RESULT.json` 也在里面，一共 21 份 [C56]。

|核对|结果|回执|SHA-256|
|---|---|---|---|
|K1 九份核对作业|齐全，没有缺窗，身份都对 [C01]|`SUMS.txt`|`21ced8c518fa4cc5b6251e9748d2bdb653a5401ac81005688f40573a06ac1427` [C11]|
|K4 两张卡对照|**过。** 正式、证书各 18,832 个动作，逐字节相同 [C02]|`K4_JUDGE.out`|`a71023280964242a6a3577c04470cfdf31f68413c155294cd2c9237c9df2970a` [C12]|
||通过标记，生产程序凭它用第二张卡 [C03]|`K4_PASS.txt`|`c448f2dde0225b075838ff1ef0d4f6aed86f1c44c87bfc3f4ed8e34bb7ed106d` [C13]|
|K5 批内换位置|**过。** 没有动作超过 0.1 毫米，首选没变 [C04]|`K5.json`|`8c72a989e0b6fe4e7a1f7ac233981e295c734f282bf3ad4468a2d1371d59bce9` [C14]|
|K6a 批长 64 对 128|**超线。** 15 个动作超过 1 毫米，最大 23.5 毫米；首选没变 [C05]|`K6a.json`|`c5352a4af454cb02472bfe3f235e3337aef4c3990317bf827fc328ed4225f919` [C15]|
||查因五条全过：单精度舍入，被选折线那一步放大 [C06]|`JUDGE_K6a.out`|`bad6850d2d3530e8d724777eb04e5a8cf636a6183a93c365c57102551136f1b6` [C16]|
|K6b 单条对 128|**超线。** 15 个动作超过 1 毫米，最大 13.6 毫米；首选没变 [C07]|`K6b.json`|`7d77df4838f7df8609a788b5c5f2f7cf8976f5ad4a4e527146a814d4a7c571e8` [C17]|
||查因五条全过，原因相同 [C08]|`JUDGE_K6b.out`|`54705f6cf56f2540cfce95e9b13244f281190f8d68c373204b62f093e759de22` [C18]|
|K7 2,915 窗单独跑对同批跑|**超线。** 2 窗超过 1 毫米，最大 19.7 毫米；首选没变 [C09]|`K7.json`|`5aedd017b8bb58b4b5e7358994ca2743bd88993affe73e80f353048ec9c44adb` [C19]|
||查因五条全过，原因相同 [C10]|`SINGLE_RUN_CAUSE_SUMMARY.json`|`6a5a341bb157fba9c32a5a6100176fd8dae20c8efc21a8f2276614c5196ce166` [C20]|
|K8 造的未来字段|**过。** 两种批长各 32 窗，输出不变 [C40]|`gpu1_future128_RESULT.json`|`eaaa5a713a9f78f177333d1cab1bf06d6b85fc57b1131e063fe4de7318732933` [C21]|
||同上，单条那份 [C41]|`gpu1_future1_RESULT.json`|`30d920582004ee1a37f90b5c11a53aeb3aa1885af3a7379dd4ed955a7a184f64` [C22]|

- **1 毫米线没有动。** 三处超线照“超线”登记。负责人定的条件是：超线用同一套双精度五条判据查，全部通过、放行件到位、显存够，就起生产 [C47]。前一半已经满足。
- **K7 要两句一起读：** 原因查明，是单精度舍入 [C45]；实现差异没有排除，原因只是舍入时，也有可能出现这种读数。只换注意力函数、仍用单精度时，9 个超过 0.1 毫米的窗里有 5 个再次超过，4 个窗的折线选择变了 [C46]。写法和 07 那次相同。
- K2、K3 没有重做：06 的结论对三颗通用，07、08 各自补 K5 到 K8 [C48]。

## 三　放行之后怎么走

1. 我先核放行件的摘要，再生成启动脚本，跑完发出前的两项测试，然后发一次 [N02]。
2. 正式账用 GPU1，要 13,568 MiB [C51]。证书账接着跑，两张卡各要 8,192 MiB [C52]。21:25 两张卡都还空约 19 GB [C53]，放得下。
3. 两份账跑完，118 上自动接整份读回、全量比较和超过 1 毫米的查因 [C54]。哪一步不过就停在哪一步，报你。
4. **用时是推算：** 按 07 的平均速度 [C55]，正式账约 3.5 小时，证书账一张卡约 23 小时，两张卡约减半 [N03]。
5. 不读标签，不评分 [N01]。

**请你做的只有一件：出放行件，把路径和摘要发给我** [N04]。

```claims
C01 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PASS K1 every job complete with the planned identity$ | exactly 1
C02 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K4_JUDGE.out | regex ^PASS K4[fc] equal 18832 of 18832$ | exactly 2
C03 | output | T5\cl1332_mtr_nuplan_118\exec\s08_release\chain_prod_s08.sh | regex ^  \[ -f \$P/log/checks_gpu0_s08_w2/K4_PASS\.txt \] .* SECOND=0  | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K5 .* top1 0 keptset 0 >0\.1mm 0 >1mm 0$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K6a .*maxgap_m 0\.0235 .* top1 0 keptset 0 >0\.1mm 30 >1mm 15$ | exactly 1
C06 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\JUDGE_K6a.out | regex ^PASS F[1-5]  | exactly 5
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K6b .*maxgap_m 0\.0136 .* top1 0 keptset 0 >0\.1mm 34 >1mm 15$ | exactly 1
C08 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\JUDGE_K6b.out | regex ^PASS F[1-5]  | exactly 5
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_judge_read13.txt | regex ^PAIR K7 alone_vs_first_in_natural_batch .*maxgap_m 0\.0197 .*top1 0 keptset 0 >0\.1mm 9 >1mm 2$ | exactly 1
C10 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SINGLE_RUN_CAUSE_report.1.out | regex ^PASS F[1-5]$ | exactly 5
C11 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SUMS.txt | 21ced8c518fa4cc5b6251e9748d2bdb653a5401ac81005688f40573a06ac1427
C12 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K4_JUDGE.out | a71023280964242a6a3577c04470cfdf31f68413c155294cd2c9237c9df2970a
C13 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K4_PASS.txt | c448f2dde0225b075838ff1ef0d4f6aed86f1c44c87bfc3f4ed8e34bb7ed106d
C14 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K5.json | 8c72a989e0b6fe4e7a1f7ac233981e295c734f282bf3ad4468a2d1371d59bce9
C15 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K6a.json | c5352a4af454cb02472bfe3f235e3337aef4c3990317bf827fc328ed4225f919
C16 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\JUDGE_K6a.out | bad6850d2d3530e8d724777eb04e5a8cf636a6183a93c365c57102551136f1b6
C17 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K6b.json | 7d77df4838f7df8609a788b5c5f2f7cf8976f5ad4a4e527146a814d4a7c571e8
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\JUDGE_K6b.out | 54705f6cf56f2540cfce95e9b13244f281190f8d68c373204b62f093e759de22
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K7.json | 5aedd017b8bb58b4b5e7358994ca2743bd88993affe73e80f353048ec9c44adb
C20 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SINGLE_RUN_CAUSE_SUMMARY.json | 6a5a341bb157fba9c32a5a6100176fd8dae20c8efc21a8f2276614c5196ce166
C21 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\gpu1_future128_RESULT.json | eaaa5a713a9f78f177333d1cab1bf06d6b85fc57b1131e063fe4de7318732933
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\gpu1_future1_RESULT.json | 30d920582004ee1a37f90b5c11a53aeb3aa1885af3a7379dd4ed955a7a184f64
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C40 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\gpu1_future128_RESULT.json | regex "future_pass": 32, | exactly 1
C41 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\gpu1_future1_RESULT.json | regex "future_pass": 32, | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_s08receipts_01.txt | regex ^ABSENT .*prod_ | exactly 8
C43 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\make_set_r3.py | regex sys\.exit\('REFUSED: the release does not name ' \+ k\) | exactly 1
C44 | output | T5\cl1332_mtr_nuplan_118\exec\kit08\make_set_r3.py | regex splitlines\(\)\[-1\] != 'RESULT: PASS': | exactly 1
C45 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SINGLE_RUN_CAUSE_report.1.out | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 1
C46 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SINGLE_RUN_CAUSE_report.1.out | regex ^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$ | exactly 1
C47 | line | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_01.txt | 7 | contains "超线用同一套双精度五条判据查，全部通过、放行件到位、显存够，就自动起生产"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "K3 的结论对三颗种子通用；07、08 进生产前各自再跑 K5 到 K8"
C49 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 75 | contains "use the checkpoint at completion of epoch 40 of its predesignated run"
C50 | line | T5\cl1332_mtr_nuplan_118\exec\kit08\CHECKPOINT_08.json | 4 | contains "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db"
C51 | output | T5\cl1332_mtr_nuplan_118\exec\s08_release\ORDER.txt | regex ^prod_formal_s08 .* 13568 0$ | exactly 1
C52 | output | T5\cl1332_mtr_nuplan_118\exec\s08_release\ORDER.txt | regex ^prod_certificate_s08 .* 8192 8192$ | exactly 1
C53 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_s08receipts_01.txt | regex ^[01], GPU-[0-9a-f-]+, 1[89][0-9]{3} MiB,  | exactly 2
C54 | line | T5\cl1332_mtr_nuplan_118\SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md | 52 | contains "两份生产账跑完后，自动接全量比较，再自动接这一套查因"
C55 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md | 120 | contains "全程平均：正式账每秒 203 个动作，证书账每秒 31 个"
C56 | output | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SUMS.txt | regex ^[0-9a-f]{64}  \S+  <-  | exactly 21
N01 | nocode | 分级说明和范围
N02 | nocode | 我的安排
N03 | nocode | 推算，没有实测
N04 | nocode | 这一步由谁做
```
