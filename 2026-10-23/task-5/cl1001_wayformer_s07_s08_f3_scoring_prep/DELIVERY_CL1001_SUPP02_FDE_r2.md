# CL1001 交付 · 补充 02 的三次安慰剂读取与 FDE 补做（均为探索性、未登记）
Tier 3 - 本交付报告六次开发集真值读取（每颗两次：安慰剂一次、FDE 一次）；错在这里，会让开发集的一次访问花在与 AutoBot 不同的构造或与正式打分不同的窗口上，或让 FDE 与正式 ADE 走不同的代码路径 [C01][C03]。
Action: none

本文件取代 r1；r1 被 gate 拒绝（七条声明的正则里有竖线，被解析器当成分隔符），本文只改这七条声明 [N01]。

## 0 结论

六次读取全部完成，每次都过了 check_split（split dev，各自的用途），在 cl149 的访问日志里各记一条，共第 77–82 条 [C31][C32][C42][C43][C46][C49][C50]。
安慰剂：三颗的锚点都通过（最大相对差 ≤ 5.2e-16，NA 为 0），换位与删除的供体比 ρ（三颗比值的均值，登记的日等权）分别为 0.712 和 0.713 [C55][C56][C57][C61][C62]。
FDE：三颗的 ADE 复算都逐位等于正式输出，每颗比较 2,563,170 个动作行，最大差 0.0 [C63][C64][C65][C41]。
FDE 第 30 帧（3.0 s），S0 的三颗日等权均值：Top-1 FDE 670.100 mm，minFDE6 238.546 mm [C66][C67]。
所有结果都标“探索性、未登记”，不进入 Δ_WF 或任何策略增益 [C01][C03]。

## 1 开始条件与依据

开始条件：真实锁定 JSON 已写出，摘要 de864fdd… 已记入任务目录；锁定结果另有交付 [C06][C07]。
补充 02：锁定后直接跑三次开发集读取，经 check_split 和访问日志，不写未签文件 [C01][C05]。
FDE 裁定：三颗都等锁定通过后跑，标签每颗读一次，经 check_split；正式 ACTIONS 只用 top1_ade_mm 做逐位核对；写入根目录 /home/thsxw/cl1001_fde_explore_01；访问日志每颗一条，用途 "FDE exploratory, unregistered" [C03][C04]。
注册文件用 Wayformer 计划 v1.0（405f50ad…），解锁短语为 DEV-UNBLIND:<用途>:<计划摘要> [C08][C42][C43]。

## 2 脚本

开发集访问模块 dev_access_cl1001.py 照搬 CL812 access_io.open_access 的流程：check_split → 先在日志里预留 → 用同一描述符打开 H5 并算整文件摘要 → 只读硬链接的标签组，每个窗口至多一次 → 关闭行 [C08]。
与 access_io 的差别只有两处：日志标题写 CL1001，日志行带上用途对应的摘要字段 [C08]。
安慰剂脚本 placebo_real.py 由 P8 排练脚本派生，真值读取之后的计算不变；它先查锁定 JSON 的摘要，真值经访问模块读取，锚点读该颗的真实正式打分 [C09][C11][C12]。
FDE 脚本 fde_explore.py 用登记的 wfledger.scoring.loss_row 算 ADE，用同样的前 30 帧、同一 read_label 掩码、np.argmax 选 Top-1 [C10]。
ADE 必须在每个可计分动作行上逐位等于正式 ACTIONS 的 top1_ade_mm，窗口集合也必须相同，否则在给出任何 FDE 数之前停下；WINDOWS 文件不打开 [C10]。
生成器、对账、摘要提取、汇总脚本及其摘要见 [C14][C15][C16][C17][C18][C20][C21]。

## 3 先用合成目标排练

真实读取之前，我在 241 上用 06 的合成目标把两个新脚本各跑了一遍。测试外壳只在内存里把访问模块指向合成 H5，日志写到一份测试日志，不是共享日志 [C13][C22]。
安慰剂排练：锚点最大相对差 4.5e-16，SUMMARY 与 P8 排练的同一目标完全相同 [C23][C75]。
FDE 排练：2,563,170 个动作行逐位相等，S0 的日等权 ADE 等于合成锁定中 06 的均值 [C24][C74][C22]。
表格脚本先在暂存目录里用排练的 SUMMARY 做替身测试，通过 [C19]。

## 4 真实运行

一个分离的驱动按顺序跑六步：安慰剂 06、07、08，然后 FDE 06、07、08；任何一步失败就停，不再读 [C25]。
启动脚本先跑 df，核对所有上传文件、锁定 JSON 的摘要，确认日志副本和输出目录都不存在、没有其他 CL1001 进程，再把 PC 日志（02e99b2a…）的字节副本放到 241 [C26][C28]。
ssh_log #6459 于 10:02:34 启动；六步都返回 0，12:48:25 结束 [C29][C76][C53][C54]。
#6483 收取；对账 22 项全 PASS：241 日志副本的前缀等于基准，后缀六条格式正确（各有预留和关闭），PC 日志未变，于是追加后缀，PC 日志变为 4cdc4bd7… [C27][C30][C31][C46][C47][C48][C51]。
六次访问都打开了同一份开发集 H5，整文件摘要为 b31ee1e9…，可用，每次读 2,915 个窗口 [C78][C79][C80]。

## 5 安慰剂结果（补充 02，按补充 01 P9 第 3 项）

每颗：check_split 返回值 {"purpose": "placebo_donor_ratio_exploratory", "registration_sha256": "405f50ad…", "split": "dev", "unlocked": true} [C42]。
日志条目原样见后缀文件：06 为第 77 条，07 为第 78 条，08 为第 79 条，各带两个补充文件的摘要 [C32][C49][C52]。
锚点最大相对差：06 为 4.75e-16，07 为 5.18e-16，08 为 4.91e-16；NA 都是 0，空供体池 0 [C55][C56][C57][C58][C59][C60]。
加载的模块与核心：placebo_real.py 8735ce48…，wf_placebo.py 2547f784…，dev_access_cl1001.py c6d77542…，cl240_core.py 00ddbf73… [C69][C70][C72][C73]。

| 种类 | 聚合 | H̄ 06 / 07 / 08 | H̄′ 06 / 07 / 08 | ρ 06 / 07 / 08 | 三颗比值均值 | 三颗均值之比 | H̄ − H̄′ 三颗均值 |
|---|---|---|---|---|---|---|---|
| 换位 | 日等权 | 56.652 / 46.442 / 58.167 | 40.000 / 35.030 / 39.234 | 0.706 / 0.754 / 0.675 | 0.712 | 0.709 | 15.666 |
| 换位 | 简单 | 53.181 / 44.173 / 55.469 | 37.798 / 33.499 / 37.008 | 0.711 / 0.758 / 0.667 | 0.712 | 0.709 | 14.839 |
| 删除 | 日等权 | 36.914 / 32.136 / 39.242 | 26.069 / 24.449 / 26.379 | 0.706 / 0.761 / 0.672 | 0.713 | 0.710 | 10.465 |
| 删除 | 简单 | 35.710 / 31.706 / 38.205 | 25.100 / 23.982 / 25.339 | 0.703 / 0.756 / 0.663 | 0.707 | 0.705 | 10.400 |

单位 mm；ρ = H̄′ ÷ H̄；负责人定的主读数是三颗比值的均值 [C40][C34][C35][C36]。
换位的日等权 H̄ 与 FDE 表里“登记选择”的 ADE 差值（56.652 / 46.442 / 58.167）一致，两条代码路径互相印证 [C40][C41]。

## 6 FDE 结果（负责人裁定）

每颗：check_split 返回值 {"purpose": "FDE exploratory, unregistered", "registration_sha256": "405f50ad…", "split": "dev", "unlocked": true}；日志条目 06 为第 80 条，07 为第 81 条，08 为第 82 条，各带裁定记录和请求记录的摘要 [C43][C32][C50]。
加载的脚本：fde_explore.py 42e4183d…，dev_access_cl1001.py c6d77542…；241 上 wfledger/scoring.py 为 a6bc9aa3… [C71][C73][C24]。
ADE 一致性：三颗各比较 2,563,170 个动作行、2,915 个窗口，全部逐位相等，最大差 0.0，NA 0，存储的 Top-1 与 argmax 处处相同 [C63][C64][C65][C41]。
完整的结果表（日等权和简单均值，每颗和三颗均值，含相对 S0 的差值）在 FDE_TABLES_01.md [C41]。三颗日等权均值摘要如下 [C41][C66][C67][C68]：

| 动作组 | 窗口 | Top-1 FDE@3.0s | 相对 S0 | minFDE6@3.0s | 相对 S0 |
|---|---|---|---|---|---|
| S0（原生） | 2915 | 670.100 | 0 | 238.546 | 0 |
| 删除动作（窗口内平均） | 2912 | 673.668 | +3.395 | 239.558 | +0.935 |
| 替换动作（窗口内平均） | 1915 | 687.880 | +3.472 | 240.877 | +0.406 |
| 登记选择（最佳替换或弃权） | 2915 | 525.559 | −144.541 | 213.723 | −24.823 |

“登记选择”是按真值 ADE 增益挑出的最佳替换（没有正增益就弃权），选择本身用了真值，所以它是事后的上界，不是可部署的策略；它的 FDE 差值只说明按 ADE 选出的动作在 3.0 s 终点上也更近 [N01]。
各动作组的值先在窗口内对该组动作取平均，再跨窗口聚合；没有该组动作的窗口不计入该组 [C10][C41]。

## 7 披露

1. 我的对账脚本 reconcile_dev_reads.py 只提取出六份 SUMMARY 中的一份：它按目录切分收取输出时去掉了每段最后一行的换行，而 SUMMARY 总在每段末尾。日志对账本身不受影响，已经完成，不能重跑；我另写 extract_dev_summaries.py，从保存的收取输出里提取六份 SUMMARY，每份都与 241 打印的摘要一致 [C15][C16][C33][C77]。
2. 安慰剂的状态读取脚本想滤掉 SUMMARY 行，但 tail -c 600 截断了行首，所以 06 的部分汇总数字在一次状态读取里显示了出来。这发生在锁定之后，读取本身已经允许 [C29]。
3. 合成排练中，check_split 是对合成文件以 split dev 调用的（为的是走通真实流程），没有读开发集数据；排练日志不是共享日志 [C22][C13]。
4. 我在查看合并结果时运行了一条空的行内 python 命令（python -c "pass"），它什么也不做，违反了“不做行内检查”的习惯 [N01]。
5. 第 77–82 条按补充 02 和 FDE 裁定写入 cl149 的访问日志，这是派单写禁区的例外 [C01][C03]。

```claims
C01 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/SUPPLEMENT_02_CL1001_PLACEBO_READS_UNDER_OWNER_RULE.md | c25fe93a35244511f65d99f1b57be3561f9103618a7d2f565345c333a5496b81
C02 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/SUPPLEMENT_01_CL1001_POST_SCORING_PLACEBO_DONOR_RATIO.md | b5cf327f90bf1f18c01e5c5cb410b8464e5bb6e07d2821e2ef1bed243200ddb8
C03 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULING_FDE_20261207.txt | 6cd90eb6e6bcfdaa3bdd9d58c6ba92bf3da68312a51a9281a71ca04a314195f1
C04 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_REQUEST_FDE_EXPLORATORY_20261207.txt | 55c3a42a1d921490cdcfe6cb228cacdc9a1d79b6dc77a682276f31536eb2320b
C05 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/OWNER_RULE_DEV_EXPLORATORY_DIRECT_20261207_REVIEWER_COPY.txt | 21365c8c5c84ca816df11a8aec688dcaa35472ca54524c3f82bfbb811a870609
C06 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/DELTA_WF_REAL_DIGEST_01.txt | 216b4a0efd411a89329f50c3fd0d09fc69e7d8e2e91f61881d8d50209426223c
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DELIVERY_CL1001_DELTA_WF_LOCK_r3.md | f308c6365e7bb822eba09fa673de367a6de80775c03d6e5ab63bb64c284581cb
C08 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/dev_access_cl1001.py | c6d77542b0b3d6b2b4a329df1f56494730af2496a05e0faf0d060a1c3c73b91b
C09 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/placebo_real.py | 8735ce48b0f70b9a2860a3b4b42ee0ee2c159e7fa909fb1768a8997eeea3688a
C10 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/fde_explore.py | 42e4183d74e50b25a8e214110dc0000b7ddf93943b790d7880bddd66d3d71e6c
C11 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/wf_placebo.py | 2547f7849455f394780b072671f30aa489bb5b74a861694a7b0b79afe881d72a
C12 | sha | cl243_stratum_prior_lower_bound/code/cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C13 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/test_dev_scripts_synth.py | 921c8aae4a486470665022cf4222ca6ab54eb23cdcd484ef4a93c4a00416f666
C14 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_dev_reads_241.py | 6e4298240dbde19d8cbd7af70224e88c1b304bc16f4008b52fd9aeb9b72afe39
C15 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_dev_reads.py | e06e6f91428a804932e4e8b5e27b72bbb6130743b76e1e4120582e48815a958b
C16 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/extract_dev_summaries.py | 4e01f959f74358a63b0b4e082e6a35e785a12da6df5ee9f3c93d3cca6eb1562b
C17 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/placebo_combine.py | be8416f075d6e98cbb2510e0511e14c07a7de27d1f2c4af13152a10fe2491c65
C18 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/fde_tables.py | 3b88eac532d943aeac2ce7cbfaa56ba480fb34d6f18de6f82e00cfc6fb87ee67
C19 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/test_fde_tables_standin.py | db893bc6acbaa58c097c37e62e8ea4972a7273ad03ba82402997725d08285809
C20 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/DEV_READS_SCRIPT_DIGESTS_01.txt | 6100178318a562f61703c875d305ee9b1b5849859e52f0664752360e7bbd308b
C21 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/DEV_READS_SCRIPT_DIGESTS_02.txt | 8451acc34e58c7de723b2361a0dff630c43834f7b246ec3cfca3b7a2a80ba8e3
C22 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/test/TEST_RESULT_NOTE_01.txt | ea9680d80e9154611715bf7b554120ffe55b11da1308f30cc68747144af57e3e
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6456_10.4.42.241/stdout.txt | 565c0ee261e02f231455ad62b551814ff5f3f35f59551ee5a31504600ce3e9a8
C24 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6458_10.4.42.241/stdout.txt | 750d119fcd4dd6431ebc948097576798f13732d6669ad3467a2dacbfc8993ed9
C25 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/run_real_241.sh | 0d035fc929d8fa4c633c6cd1ae94bc44173b3d2668f291d858782429c7fe0378
C26 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/stage_launch_real_241.sh | 110d151f44f8edc58299b2d374848498ac114dcfdfb83136e316294711672407
C27 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collect_real_241.sh | 95cf78ef823b762d091eb5a1ecd3678d93906e43f79436647ff7ce4135eab126
C28 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/log.base.md | 02e99b2ad9f88db6e48c4f4768c2c323596235fcf024d608a6b46fdef72ca794
C29 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6459_10.4.42.241/stdout.txt | 3b1888dbe4d880c31b199d4393cae5bc05b539e067f1a849fcb2324d0c02440b
C30 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | 74aff62ddd16c512b3731cb1d3a316723fd80d3dd405d75cc40d2fcb8c590638
C31 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_DEV_READS_OUTPUT_01.txt | 79b090675e0a6561a015d53297a700e8a157231ba3bec691a2a0705e964af118
C32 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/log.suffix | 87de0577db237951c787a19cd89aaaeb6e31906e7cb71eac1ac65ea25bcaddf5
C33 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_DEV_SUMMARIES_OUTPUT_01.txt | ce4330555ba7955fc44408951f2be21897f1f71f644e014f7c230ed1b85c76b0
C34 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s06_SUMMARY.json | e4dd9f390f506beb5961f0c2589f67156f2c0cae9db99e2119f7b01e706c7af1
C35 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s07_SUMMARY.json | cd81f723dc82b737ddd232acedb29285ccb6c0db49022b7d1d0e0c4df3a859d6
C36 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s08_SUMMARY.json | e4b9696f13810d8b64b1e9b01efb982eb1d83e3ebea39e9ceebc89dcce3935f4
C37 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s06_SUMMARY.json | c57cba1dc1a3accdb00360852721ed8768647651822aac14948f14c37c4db737
C38 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s07_SUMMARY.json | a90ce97efcb29785c8049d6f79bb9f0da9241c4aa9e810054f3dbe2975f70410
C39 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s08_SUMMARY.json | 45b6c4f9a984a3c23beb1c424c7403fa7a61c17a20477f5ba7be1d204715fc75
C40 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/PLACEBO_COMBINED_01.json | 2069ae4902fd86de155f7d7e34475371ef1c3c105ebfd7468328400a0e1fd0f7
C41 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/FDE_TABLES_01.md | d77d8cfff556945608a93dd8a5249aa8982bc80cf70fb167b7ed08e8125f7384
C42 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/placebo_real_01_s06_CHECK_SPLIT.json | 96cf2ba74ffee1b6c6a07148173c8fdd877d44fb678aac1d8edd25c5a6aa11ba
C43 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/fde_explore_01_s06_CHECK_SPLIT.json | 83ae48fbc40fbedf4fe0365f2527ecf30f07d23a84bc0442661c388f814a7c6d
C44 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/CFG_PLACEBO_s06.json | 45fad54c3236081a0f09c68210487b0878c82f8496c06a103649e33fd150c9c0
C45 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/CFG_FDE_s06.json | fe3009c46dd23f49b62ea15576a7dbff34dd4f4aa44181fd4f9d7bf04b4d8430
C46 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_DEV_READS_OUTPUT_01.txt | regex ^RESULT reconcile PASS$ | exactly 1
C47 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_DEV_READS_OUTPUT_01.txt | regex ^RECONCILED pc_log 4cdc4bd749c0d06e0c4c7e16c26a734d37c8b3b78ae5844c35bd2f473940e2c8$ | exactly 1
C48 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_DEV_READS_OUTPUT_01.txt | regex ^CHECK .* PASS | exactly 22
C49 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/log.suffix | regex ^## 第 \d+ 条（CL1001，placebo_donor_ratio_exploratory）$ | exactly 3
C50 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/log.suffix | regex ^## 第 \d+ 条（CL1001，FDE exploratory, unregistered）$ | exactly 3
C51 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/log.suffix | regex "event": "closed" | exactly 6
C52 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/log.suffix | regex "supplement_02_sha256": "c25fe93a35244511f65d99f1b57be3561f9103618a7d2f565345c333a5496b81" | exactly 6
C53 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^RUN_DONE 2026-12-08 12:48:25$ | exactly 1
C54 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^END \w+_s0[678] rc=0 | exactly 6
C55 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s06_SUMMARY.json | regex "anchor_largest_relative": 4.745510501822885e-16 | exactly 1
C56 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s07_SUMMARY.json | regex "anchor_largest_relative": 5.178291425154896e-16 | exactly 1
C57 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s08_SUMMARY.json | regex "anchor_largest_relative": 4.914342996728769e-16 | exactly 1
C58 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s06_SUMMARY.json | regex "windows_na": 0, | exactly 1
C59 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s07_SUMMARY.json | regex "windows_na": 0, | exactly 1
C60 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/placebo_s08_SUMMARY.json | regex "windows_na": 0, | exactly 1
C61 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/PLACEBO_COMBINED_01.json | regex "mean_of_seed_ratios": 0.7116127036254664 | exactly 1
C62 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/PLACEBO_COMBINED_01.json | regex "mean_of_seed_ratios": 0.7130700539763208 | exactly 1
C63 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s06_SUMMARY.json | regex "all_bit_equal": true | exactly 1
C64 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s07_SUMMARY.json | regex "all_bit_equal": true | exactly 1
C65 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/summaries/fde_s08_SUMMARY.json | regex "all_bit_equal": true | exactly 1
C66 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/FDE_TABLES_01.md | regex S0（原生）.{3}Top-1 FDE@3\.0s.{3}2915/2915/2915.{3}665\.703.{3}652\.869.{3}691\.727.{3}670\.100 | exactly 1
C67 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/FDE_TABLES_01.md | regex S0（原生）.{3}minFDE6@3\.0s.{3}2915/2915/2915.{3}235\.706.{3}231\.545.{3}248\.387.{3}238\.546 | exactly 1
C68 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/FDE_TABLES_01.md | regex 登记选择（最佳替换或弃权）.{3}Top-1 FDE@3\.0s.{3}2915/2915/2915.{3}513\.330.{3}529\.258.{3}534\.088.{3}525\.559.{3}-152\.373.{3}-123\.611.{3}-157\.639.{3}-144\.541 | exactly 1
C69 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^8735ce48b0f70b9a2860a3b4b42ee0ee2c159e7fa909fb1768a8997eeea3688a  /home/thsxw/cl1001_placebo_real_01/exec/placebo_real.py$ | exactly 1
C70 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40  /home/thsxw/cl1001_placebo_real_01/exec/cl240_core.py$ | exactly 1
C71 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^42e4183d74e50b25a8e214110dc0000b7ddf93943b790d7880bddd66d3d71e6c  /home/thsxw/cl1001_fde_explore_01/exec/fde_explore.py$ | exactly 1
C72 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^2547f7849455f394780b072671f30aa489bb5b74a861694a7b0b79afe881d72a  /home/thsxw/cl1001_placebo_real_01/exec/wf_placebo.py$ | exactly 1
C73 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex ^c6d77542b0b3d6b2b4a329df1f56494730af2496a05e0faf0d060a1c3c73b91b  /home/thsxw/cl1001_\w+_01/exec/dev_access_cl1001\.py$ | exactly 2
C74 | output | cl131_post_seed2_tools/phase_b/ssh_log/6458_10.4.42.241/stdout.txt | regex ADE_CONSISTENCY .*"all_bit_equal": true | exactly 1
C75 | output | cl131_post_seed2_tools/phase_b/ssh_log/6456_10.4.42.241/stdout.txt | regex ^COMPARE_WITH_P8 EQUAL$ | exactly 1
C76 | output | cl131_post_seed2_tools/phase_b/ssh_log/6459_10.4.42.241/stdout.txt | regex ^START real 2026-12-08 10:02:34$ | exactly 1
C77 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_DEV_SUMMARIES_OUTPUT_01.txt | regex ^RESULT extract_summaries PASS$ | exactly 1
C78 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex "usable": true | exactly 6
C79 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex "h5_sha256": "b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560" | exactly 6
C80 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/dev_reads_01/real/collected/stdout_6483.txt | regex \{"count": 2915\} | exactly 6
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
```
