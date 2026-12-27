# MTR nuPlan 08：两份开发集账都齐了，超过 1 毫米的动作全部查明原因

Tier 2 - 错了会让一项装批比较带着没查明的差异进评分申请；不读标签，重算即可恢复 [N01]。
Action: none

写于 2026-12-26 22:03。执行会话：Claude Code。收件：统筹。依据：08 的放行件 [C01]，和补充 01 里“08 照此补进流程”一节 [C02]。没有读标签，没有评分 [C05][C06]。

## 结论

1. **正式账和证书账都算完了，** 各 2,915 窗、2,563,170 个动作，一个不缺 [C05][C06]。两份都从头到尾回读过，没有问题 [C07]。
2. **两份账之间差超过 1 毫米的动作有 2,238 个，全部重算过，五条判据全过** [C10][C11]。原因查明：单精度舍入，经地图折线选取放大 [C12]。换成双精度后，最大差从 865.4671 毫米降到 2.14e-10 毫米 [C13]，折线选择变了的动作从 2,374 个降到 0 [C14]。
3. **首选换了的动作有 6 个**，06、07 各是 3 个 [C08][C20][C21]。这 6 个在正式账里前两名概率几乎相同，双精度下两种装批的首选一致 [C15][C16]。
4. **08 还不能评开发集。** 评分前的那批无标签核对，08 还没有做；负责人签的两句处置只管 06、07 [C30][C31]。见第五节。

单独跑和同批跑那一项核对（总交付里报过）仍要两句一起读：原因查明，是单精度舍入 [C17]；实现差异没有排除，原因只是舍入时，也有可能出现这种读数 [C18]。只换注意力函数、仍用单精度时，9 个超过 0.1 毫米的窗里有 5 个再次超过，4 个窗的折线选择变了 [C18]。

## 一　两份账

|　|正式账|证书账|
|---|---|---|
|起止（服务器时间）|12-25 21:50:56 → 12-26 01:20:54 [C03][C42]|12-26 01:20:54 → 14:07:44 [C04][C43]|
|用时|3 小时 30 分|12 小时 47 分|
|用卡|GPU1，2 个进程 [C05]|两张卡，各 8 个进程 [C06]|
|中途重跑 / 等卡|0 / 0 [C03]|0 / 0 [C04]|
|字节数|45,748,733,107 [C05]|45,753,783,747 [C06]|
|账本摘要（`ledger_jsonl_sha256`）|`a477d4be` [C05]|`f28e461a` [C06]|
|作业摘要，和放行件相同 [C01]|`2bb62b00` [C45]|`511899aa` [C46]|

两份都在 Lab Drive 的 `mtr_formal/nuplan/ledgers_4090_20261212/` 下，文件夹名是 `prod_formal_s08` 和 `prod_certificate_s08` [N02]。检查点是第 40 轮那一份，摘要 `1a24fe93` [C07]。摘要全文都在 `T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt` [C47]，本件只写前 8 位。证书账用第二张卡，凭的是 12 月 25 日两张卡逐字节相同的那次对照 [C19]。

## 二　全量比较：正式账对证书账

三颗用同一支程序 [C09]。06、07 两列是 12 月 24 日报过的数，放在一起方便看 [C20][C21]。

|各 2,563,170 个动作|08 [C08]|07 [C21]|06 [C20]|
|---|---:|---:|---:|
|首选换了的动作|6|3|3|
|　换了的动作里，正式账前两名概率差最大|6.6e-06|0.058|3.4e-06|
|首选差超过 0.1 毫米 / 1 毫米|164 / 36|152 / 13|128 / 15|
|首选最大差（毫米）|995.354|965.425|935.824|
|　首选没换的：超过 0.1 毫米 / 1 毫米|158 / 30|149 / 10|125 / 12|
|　首选没换的：最大差（毫米）|14.119|8.789|7.163|
|保留六条的名单变了的动作|5|7|7|
|保留六条差超过 0.1 毫米 / 1 毫米|664 / 139|612 / 115|694 / 112|
|保留六条最大差（毫米）|51.266|33.389|27.280|
|全部 64 条差超过 0.1 毫米 / 1 毫米|9,471 / 2,238|13,668 / 2,475|10,080 / 2,127|
|全部 64 条最大差（毫米）|865.467|181.457|355.150|
|任一条轨迹的概率最大差|0.014|0.12|0.012|

- **08 的尾巴比另两颗重一些。** 首选差超过 1 毫米的动作 08 有 36 个 [C08]，07、06 是 13 个和 15 个 [C21][C20]；几项最大差也都是 08 最大。256 万个动作里仍是极少数，原因在下一节查明 [N03]。
- “首选差”在首选换了的时候，是两条不同候选之间的距离，不是同一条轨迹动了这么多 [N02]。08 首选没换的动作，最大差 14.119 毫米 [C08]。
- 差的算法：在 30 个计分帧上取最大的平面距离 [N02]。

## 三　查因

规则和 06、07 相同：被查的是 64 条轨迹最大差超过 1 毫米的全部动作，外加同一批里按固定间隔取的陪测；每个动作放回原来那一批重算 [N02]。选动作和判定的程序，与 06、07 用的是同一份 [C22][C23]；重算程序是 08 起跑前就定好摘要的那一份 [C24]。

|条|08|
|---|---|
|被查 / 陪测|2,238 / 4,492，涉及 899 个窗、正式账里 2,052 批 [C25]|
|F1 单精度重算与两份存档逐位相同|过，6,730 个动作 [C10][C26]|
|F2 被查动作的差重现|过 [C10]|
|F3 双精度下两种装批的差不超过 0.001 毫米|过，最大 2.14e-10 毫米 [C10][C13]|
|F4 双精度下折线选择不变|过，变 0 个 [C10][C14]|
|F5 双精度模型算的是同一个函数（中位差不超过 0.1 毫米）|过，0.0433 和 0.0325 毫米 [C10][C27]|
|判据自带的五个反例|5 / 5 被拒 [C11]|

- 超过 1 毫米的 2,238 个动作，单精度下折线选择**全都变了** [C28]。
- 折线选择没变、但差超过 0.1 毫米的有 15 个，最大 0.1369 毫米 [C29]。
- 陪测里超过 0.1 毫米的有 26 个，最大 0.7305 毫米 [C32]。差在 0.1 到 1 毫米之间的其余动作不在这次范围里 [N02]。
- 我另写了一段程序，从结果文件把个数和最大值重数一遍，全部对上；改坏四处，四处都看得出来 [C26][C33]。

**首选换了的 6 个动作。** 派发要求前两名的概率差不超过这个动作最大概率变化的 2 倍，6 个都满足 [C15]。这 6 个动作里，64 条轨迹各自的差都不到 0.05 毫米，所以是作为陪测查的 [C16]；首选换了，是因为两条候选的概率本来就几乎并列。

|窗号前 8 位 / 动作行号|前两名概率差|最大概率变化|64 条最大差（毫米）：单精度 → 双精度|双精度下两种装批首选|
|---|---:|---:|---|---|
|`51cef741` / 4095|4.5e-07|8.9e-07|0.02670 → 3.0e-11|相同|
|`918056d2` / 213|7.7e-07|1.9e-06|0.01909 → 1.4e-11|相同|
|`1f46ad9d` / 1921|1.5e-07|2.7e-07|0.01907 → 2.7e-11|相同|
|`c730d172` / 4618|5e-06|3.8e-06|0.01528 → 1.4e-11|相同|
|`89d267bd` / 2607|1.7e-06|1.1e-06|0.04825 → 3.2e-11|相同|
|`c841aff8` / 57|6.6e-06|4.1e-06|0.03056 → 2.5e-11|相同|

## 四　运行

- 证书账一结束就自动接着跑：回读 14:19:18 完，全量比较 14:38:26 完，查因 21:44:32 完 [C07][C34][C35]。11 个部分都一次跑成，没有重跑，没有等显存 [C36]。
- **比我说的慢。** 起跑前按 3 小时 48 分估前向 [C25]，实际 6 小时 53 分 [C35]。我下午报的“19 点到 20 点完”也因此不准。查因期间我每 20 分钟看一次，每次 118 上都有另一位用户的任务，这很可能是主要原因；影响多大没有单独量过 [N03]。

## 五　08 评开发集之前还差什么

06、07 评分申请里列过每颗都要做的核对。08 只做了生产前那几项和本件这两步，下面这些还没有做 [N04]：

|件|说明|
|---|---|
|账本索引、输入核对（T1、T2、T4）、槽位与重跑（T3、T5）、完全并列的动作|都不读标签，在 118 上做；程序是现成的，要换成 08 的摘要 [N04]|
|打乱周围车的槽位次序|06、07 都超过 1 毫米线，原因是模型取等距的最近邻时看排列次序 [C37]。08 是同一个模型，我预计也会超线，得照样查因；这是推断 [N03]|
|装批比较回执|数就是第二节这些，要写成评分入口认的格式 [N04]|
|两种处置件|负责人已签的两句写明是 06、07 [C30][C31]。08 要另签 [N05]|
|账本拷到 241|两份约 92 GB。今天上午 241 的 `/home` 剩 237 GiB [C44]，我的停手线是 230 GiB，**拷进去就会跌破这条线，要先定放哪里** [N04]|

**请统筹定两件：**

1. 上表里在 118 上做的无标签核对，现在就做，还是等 06、07 的四次读取批了以后再做。我建议现在做：不读标签，程序在 06、07 上都跑通过，做完只等签字 [N05]。
2. 07 的两张卡对照还没做，要占用一次 GPU0 [N04]；核对时 GPU0 是空的 [C38]。主线总表（二）给留出证书账用两张卡提的条件里，07 也要有这一项 [C39]。

## 六　没有做的

- 没有读标签，没有评分，没有进或列任何留出目录 [N04]。
- 没有删任何文件。118 上这次的结果都留在 `prod_r1/full_compare_s08` 和 `prod_r1/cause_full_s08` [N04]。
- 结果文件的摘要：全量比较 `72314676` [C40]，查因 `bbd8b1ed` [C41]。
- 同名不带 `_r2` 的那份，是没过提交关口的第一次生成，没有交付；内容相同，只差摘要的写法 [N04]。

```claims
C01 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C02 | line | T5\cl1332_mtr_nuplan_118\SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md | 50 | contains "## 四　08 照此补进流程"
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | regex ^2026-12-25T21:50:56\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | regex ^2026-12-26T01:20:54\+08:00 start prod_certificate_s08 waits 0 failures 0 second_card_mib 8192$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^RESULT ."actions": 2563170, "bytes": 45748733107, "complete": true, .*"job": "prod_formal_s08", "job_sha256": "2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f", .*"labels_read": false, "ledger_jsonl_sha256": "a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962", "missing": 0,  | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^RESULT ."actions": 2563170, "bytes": 45753783747, "complete": true, .*"job": "prod_certificate_s08", "job_sha256": "511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c", .*"labels_read": false, "ledger_jsonl_sha256": "f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45", "missing": 0,  | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^READBACK PASS ."actions": 2563170, "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db", .*"n_problems": 0, .*"windows": 2915 | exactly 2
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_end_26215723.txt | regex ^FULL .*"all64_above_0\.1mm": 9471, "all64_above_1mm": 2238, .*"all64_max_mm": 865\.467.*"kept_above_0\.1mm": 664, "kept_above_1mm": 139, .*"kept_max_mm": 51\.266.*"name": "formal_vs_certificate_s08", .*"top1_above_0\.1mm": 164, "top1_above_1mm": 36, .*"top1_changes": 6, .*"top1_max_mm": 995\.353.*"top1_same_number_max_mm": 14\.118 | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b  \.\./full_compare_s08/full_compare_r2\.py$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^PASS F[1-5]  | exactly 5
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^SELFTEST 5/5$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 128 | contains "FACT largest gap between the packings, mm: single 865.4671 double 2.14e-10"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 129 | contains "FACT changed selections: single 2374 actions, double 0 actions"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 22 | contains "MARGIN_RULE 6 of 6 changed actions hold"
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^CHANGED_TOP1 .*"changed64": 0, .*"listed_over": false, .*"same_top1_64": true,  | exactly 6
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_k7read_a02_01.txt | regex ^VERDICT cause established: single-precision rounding, amplified by map selection$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_k7read_a02_01.txt | regex ^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_checks_read_13.txt | regex ^PASS K4[fc] equal 18832 of 18832$ | exactly 2
C20 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 61 | contains ""labels_read": false, "name": "formal_vs_certificate_s06""
C21 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 47 | contains ""labels_read": false, "name": "formal_vs_certificate_s07""
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b  plan_cause\.py$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2\.py$ | exactly 1
C24 | line | T5\cl1332_mtr_nuplan_118\exec\s08_release\final\set\SUMS.txt | 17 | contains "c4e68adc693fd668d865a14a082bebc18eef1afdc23744090b645f9b1d38c950  tools/diag_full_s08.py"
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^PLAN ."batches_of_the_formal_ledger": 2052, "companions": 4492, "estimated_s": 13698, "listed": 2238, .*"windows": 899. parts 11  | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_recount_01.txt | regex ^COUNT .*"changed64": 0, .*"listed": 2238, .*"max64": 2\.135.*"same_top1_64": 6730, "stored_equal": 6730, "tested": 6730, "unique": 6730,  | exactly 1
C27 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 133 | contains "FACT distance of single from double, mm, median: 0.0433 0.0325"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 130 | contains "FACT above 1 mm in single: 2238, of these with a changed selection 2238"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 131 | contains "FACT above 0.1 mm in single without changed selection: 15, largest 0.1369 mm"
C30 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 36 | contains "MTR nuPlan 06、07 的打乱次序核对超过 1 毫米线，我已知悉。"
C31 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 40 | contains "MTR nuPlan 06、07 正式账与证书账的全量比较有超过 1 毫米的差，"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | 113 | contains "FACT companions: 26 above 0.1 mm, largest 0.7305 mm"
C33 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_recount_01.txt | regex ^RECOUNT PASS \[\]$ | exactly 1
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_end_26215723.txt | regex ^2026-12-26T14:38:26\+08:00 FULL_EXIT 0$ | exactly 1
C35 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^2026-12-26T21:44:32\+08:00 CAUSE_END s08 JUDGE_EXIT 0$ | exactly 1
C36 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^2026-12-26T[0-9:]+\+08:00 PART_[0-9]+ exit 0 waits 0 failures 0$ | exactly 11
C37 | output | T5\cl1332_mtr_nuplan_118\exec\APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md | regex ^\*\*模型在挑“最近的 7 个邻居”时，一样远的按排列次序取。\*\* | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_end_26215723.txt | regex ^0, 24109 MiB, 55 MiB, 0 %$ | exactly 1
C39 | line | T5\cl_mainline_mtr_nuplan_dev_20261225\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md | 25 | contains "每颗在分卡之前先用这一颗的检查点在固定样本上证明两张卡逐位相同，06 已有，07、08 各自要有"
C40 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^723146766fa1d7af317dbdebaaa6d4e5528889c9fe42995e2c9077e34e9e34cf  \.\./full_compare_s08/FULL_formal_vs_certificate_s08\.json$ | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s08_after_final_01.txt | regex ^bbd8b1ede60ca02a65c416c1a8b556ea594d955003d94f9cf6839783866b5047  DIAG64_FULL\.json$ | exactly 1
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | regex ^2026-12-26T01:20:54\+08:00 end prod_formal_s08 rc 0$ | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | regex ^2026-12-26T14:07:44\+08:00 end prod_certificate_s08 rc 0$ | exactly 1
C44 | output | T5\cl1332_mtr_nuplan_118\exec\site241\out\e01_wf_dev_ledgers_look_01.txt | regex ^ *237 /home$ | exactly 1
C45 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C46 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C47 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
N01 | nocode | 分级说明
N02 | nocode | 由程序和规则直接读出的事实
N03 | nocode | 我的读法或推断，没有另做试验
N04 | nocode | 执行会话对自己做过和没做的事的记述；剩余空间是 12-26 10:58 看到的
N05 | nocode | 等别人定的事项和我的建议
```
