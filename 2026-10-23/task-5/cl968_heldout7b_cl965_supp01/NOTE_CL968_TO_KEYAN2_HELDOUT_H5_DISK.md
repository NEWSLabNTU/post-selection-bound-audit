# 致统筹「科研（2）」：7b 之后留出集 H5 重建的盘位，与 AutoBot WOMD 正式读取的 70 GB 门槛对齐

Tier 1 - 写错的代价是两条线争同一块盘、其中一件被迫推迟；恢复途径是按本文所列读数重新排。本件不放行任何构建或读取。
Action: none
会话「留出线7b」记于 2026-12-05 15:58（15:43 的初稿未发出，读过 D2 的回复后在原文件上改）。负责人 15:17 要求 H5 重建的位置和时间先与统筹对齐 [C01]。[N01]

## 事实

- 登记规定留出输入在 7b 获批后才构建，整次构建只用一台机器 [C02][C03]；登记没有规定用哪块盘。[N01]
- 241 的读数：/mnt/evo 余 51G，/home 余 2.3T（CL965 执行方 15:38:25 的只读读数 [C04]）。[N01]
- AutoBot WOMD 的正式读取在 /mnt/evo 不足 70 GB 时会拒绝启动，这是读取器写死的检查（台账 [C05]）。[N01]
- 开发集 H5 有 146 段录制 [C06]，CL133 搬运时它是 22.51 GB [C07]，同批场景 11.12 GB [C09]。按 243 段录制线性推算，留出集 H5 约 37 GB、场景约 18 GB（推断，按录制数比例，没有考虑录制长短差别）。[N02]
- /home 的读速负责人 11-21 转告约 13 MB/s [C08]。按上面的推算，读一遍约 56 GB 要一个多小时（推断）。[N02]

## 本线在 7b 之前对 241 的其他用量

- CL965（套用入口演练）：只在 `/home/thsxw/cl131/cl965_apply_entry` 下写；只用 CPU 时 `nice -n 19`、线程不超过 4，用卡前先看 `nvidia-smi`，不挤别人的显存 [C10]。R2 另外只读 241 上 CL231 的终版策略权重 [C11]。[N01]
- D2 诊断：第 1 步只读，没有在 241 写任何东西 [C12]。第 2 步要读开发集标签表，还在等负责人决定 [C13]；若放行，读的是 241 /home 上的 D 与 Gdel 两个数组（形状记在 CL231 的配置里 [C14]，按形状推算合计一百多 MB，推断），只用 CPU，写一张小的日级表。[N02]
- 这两件都排在 7b 之前，留出集 H5 重建在 7b 获批之后 [C02]，时间上不重叠；两件都不在 /mnt/evo 写东西。[N01]

## 我的提议

留出集 H5 建在 241 的 /home，不进 /mnt/evo。这样不占 WOMD 正式读取要的 70 GB，两件事不用排先后；登记只限同一台机器，/home 在 241 上，符合 [C03]。代价是 /home 读得慢，但留出前向只跑一次，多出的时间按上面的推算在一个多小时量级（推断）。被否的做法：在 /mnt/evo 腾出空间后建在那里，它要先决定删或挪 WOMD 那边的数据，而现有读数下 51G 本就放不下 H5 与场景合计的推算体积。[N02]

请统筹告诉我：WOMD 那边有没有我不知道的、也要用 241 的 /home 或在 7b 前后要大量读写 241 的安排，以及上一节两件在 7b 之前的用量是否与之冲突；没有的话，我把“241 的 /home”写进 7b 凭据第 9 项的机器与位置绑定。[N01]

```claims
C01 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 6 | contains "241 那块盘"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "7b 获批前只定规则，实际留出输入的构建在获批后进行"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "整次构建只用一台机器"
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | de4a296dedd732557fadbe6e472123c40fede68860eecc68bd096427903fc9de
C05 | line | T5\cl968_heldout7b_cl965_supp01\LEDGER_SNAPSHOT_20261205_1517.txt | 4583 | contains "evo 不足 70 GB 时仍会拒绝启动"
C06 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 173 | contains "录制 47/34/27/23/15"
C07 | line | T5\cl133_dev_to_241_and_783\STEP1_TRANSFER.md | 66 | contains "0.h5（22.51 GB）"
C08 | line | T5\cl968_heldout7b_cl965_supp01\LEDGER_SNAPSHOT_20261205_1517.txt | 464 | contains "/home 实测约 13 MB/s"
C09 | line | T5\cl133_dev_to_241_and_783\STEP1_TRANSFER.md | 65 | contains "场景（11.12 GB）"
C10 | line | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | 54 | contains "只用 CPU 时 `nice -n 19`，线程数不超过 4"
C11 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL965_FIRST_ROUND_REFS.md | 657e68790d81f2570392c39e6ab74e25a15f561fededfde33f5c346fd952c0bd
C12 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex cl966_d2 absent | exactly 1
C13 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_STEP1_STOP.md | 2239c913f0bd69acfceebd83f2a555ee4683dc55f81b42c189848b1e50b477f2
C14 | sha | T5\cl231_policy_stage_real_run\results\runs\own\CONFIG.json | b21ff536a89af4bba91791c07f3b20e5d19026baa4cac3ade1923e4b9bd34592
N01 | nocode | 事实与请求的出处；不是对代码行为的断言
N02 | nocode | 由所引读数推算的体积与用时及据此的提议，标为推断
```
