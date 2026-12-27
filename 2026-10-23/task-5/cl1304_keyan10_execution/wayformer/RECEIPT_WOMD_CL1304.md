# CL1304 · Wayformer WOMD 三颗 P7 原始终态与科学准入 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 01:40 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


**收货结论**　12月16日 01:37:42 台北，08 最后一段 N1b_a3 用时 5,503.3 秒，退出 0、已封，原后续执行器同秒 done 并正常退出。01:37:54.195 外层看守记录 completed、chain complete、rearms=0。01:38:05 241 GPU1 未见原 1111210，另有进程。三颗原 P7 执行等待解除，未占用卡或接续新作业。[C005][C006][C007][C008]

第9477号 01:37:13 尚未封，9478 只有38条控制台封存。9479 在 01:37:53–54 见后续完成，9480 在 01:38:05 取外层退出。命令见 SS43、46、49、52，PC 时间与返回见对应 meta。只读原日志、阶段启动和终态元数据，不读预测数组、标签或受限件。[C005][C009][C010][C011][C012][C013][C006][C014][C015][C007][C016][C017][C018]

## 独立核对到哪一级 [C019][C020]

- 第9416号已留的 WW18:4–5、8–9、12–13，逐颗核 model 对象完全相同、三颗 checkpoint 各异、epoch150、reference_seal_sha256 正确指向本颗参考回执。三颗各5,858窗、3,150,786动作。PAIRS 保存完整摘要，其中 positives 列的阶段状态以01:04为截点，**终态采用 ADMIN39**。[C021][C019][C022][C020][C023]
- WW61 核对 39 个原控制台 SEAL 摘要对 39 个原 segment_end，均 rc=0、sealed=true，绑定至对应八份执行器退出。与 PAIRS 的三对引用交叉核对，07 原11项 SEAL_OK 与本次相同；08 当前 release 摘要与旧 WW08、实际 launch 相合，十次正幅逐段绑定同一零幅摘要，11 个后续段均有 seal 且未见失败标记。WF08_STATUS 保留选取的原行。[C020][C023][C008][C024][C025][C026][C006][C007]
- 原装载记录为 241 RTX5090、Torch 2.11.0+cu128、float32/highest、模型 deterministic=true；只有参考头另证 Python 3.10.22、NumPy 2.2.6，逻辑 cuda:0 不直接指物理 GPU0。参考按 UTF-8 场景序成批128，F 窗内按原动作序128、末批真实长度。未按段级证据推断所有正幅子进程实载库。[C027][C028][C021][C029][C030][C031][C032]
- 按 WW05:13–17，原键含场景、锚时与中心，身份还含槽、候选和原始对象。S0 5,858，删除148,468，替换2,996,460，按槽外循环、候选内循环，含六路原生60帧、原分数、首大及输入摘要。不得把 vehicle_day 作场景键。未包含 O。按 WW26:173–186 原参考写后逐字节回读，WW49:90–92、121–146 对参考核模型、账本逐片回读及 S0 比较，WW50:211–244 检查 R/V 和正幅片回读。此次核的是原回执和生产逻辑，未重新验阵列，也未签总根或判断所有读取条件齐备。[C033][C029][C030][C031][C032][C034][C035][C036]

|种子|参考与全账完成 台北|S0 对参考，前30帧单分量峰值 mm|噪声零幅 R，同单位|V 与后续|
|---|---|---|---|---|
|06|12/13 03:24:34、05:09:23|0.031233，首选0变|0.015259，首选0变|V 全量，10套完成于12/13 19:42:06 [C037][C038][C026][C007]|
|07|12/13 14:30:04、15:33:14|0.019073，首选0变|0.011444，首选0变|V 全量，10套完成于12/14 06:31:43 [C039][C025][C038][C026][C007]|
|08|12/15 10:33:53、11:39:03|原段过，精确数未查到|0.015259，首选0变|零幅记5,858窗、3,150,786行；10套完成于12/16 01:37:42 [C040][C041][C026][C006][C007]|

06/07 参考对 F 的整条轨迹相同计数各 2,981，见 WW21:147–154、WW64:60，不能写成两种放置逐位都一样。R 是另一个比较。08 采用 Q13:152、394–402 已取的行政头联合本次零幅摘要和退出，WW50:219 是逐字段检查，原头无逐位相等总数这一栏，不补造。[C037][C039][C025][C034][C041][C006][C007]

## 对出数的影响 [C001][C042]

原三颗 P7 无待重启段，正幅 4+4+2 均已产出，不能据此签发正式读取。先办 WF-T，保留 #6 处置请求，详见 SIGN_WF_TRAIN_CL1304_r2。若能补交先前签字、私封和 O 的真实凭据即核旧件，不重算。主读不等展示；验全部产品与签总根、冻结顺序、读者与独立复算分开记。名义新增科学证据是生产覆盖和数值一致性边界，尚无跨架构 W4、W2 或安慰剂结果。[C001][C042][C043][C036][C023]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　SS42 [C005]　SS48 [C006]　SS51 [C007]　WW63 [C008]　SS43 [C009]　SS44 [C010]　SS45 [C011]　SS46 [C012]　SS47 [C013]　SS49 [C014]　SS50 [C015]　SS52 [C016]　SS53 [C017]　WW07 [C018]　WW53 [C019]　WW61 [C020]　WW18 [C021]　WW54 [C022]　WW65 [C023]　WW08 [C024]　WW22 [C025]　SS18 [C026]　WW09 [C027]　WW10 [C028]　WW24 [C029]　WW25 [C030]　WW26 [C031]　WW49 [C032]　WW05 [C033]　WW50 [C034]　WW51 [C035]　WW06 [C036]　WW21 [C037]　MM09 [C038]　WW64 [C039]　WW23 [C040]　Q13 [C041]　WW59 [C042]　WW29 [C043]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9477_10.4.42.241\stdout.txt | 012cae082deccacb33657064ffc1513e4d20a5d1bd94e9be5831e6ac6a555339
C006 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9479_10.4.42.241\stdout.txt | 4dd80bac825cd72540b937c03dc16fe54298ccb21392ce576b7ef0231ff092c2
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9480_10.4.42.241\stdout.txt | 763864126ea90fac30a94939351df51b6f8de81f89bd6fa2c9e0915dd7e5dc5d
C008 | sha | T5\cl1304_keyan10_execution\wayformer\WF08_STATUS.tsv | 63f449d72b03cfacc20f8116dd6e9cc0eeddf26658bee2645e4728eabb41d343
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9477_10.4.42.241\request.txt | 5dde997a8429b4fa2b3a2c8002f4c8b72b1fc9244b204d584bd347c01fdc23b3
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9477_10.4.42.241\meta.json | 87e27222be0c45bc50557075b19592fa29d4c77eafbf425480555afa5e8d41c3
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9478_10.4.42.241\stdout.txt | 4655ea7824b4854c6115a9b8705ba751e536afe8fa2432f5db74f9a65f4df998
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9478_10.4.42.241\request.txt | 81ffb1965da6ce3ce716fadcfed6bdbda92db8c6cbd539f405bdd8ae36b01f02
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9478_10.4.42.241\meta.json | 38af0a59cd09f8780e539b61b40a773813e1ba62bfbfdc308bf8d923c2c8fbaa
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9479_10.4.42.241\request.txt | 5dde997a8429b4fa2b3a2c8002f4c8b72b1fc9244b204d584bd347c01fdc23b3
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9479_10.4.42.241\meta.json | 3720dd26389d1c6a451a3c2a17bf7ec2b995cb66c7fe2f4ccd09c7e96fde4ce8
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9480_10.4.42.241\request.txt | 81ffb1965da6ce3ce716fadcfed6bdbda92db8c6cbd539f405bdd8ae36b01f02
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9480_10.4.42.241\meta.json | 510f4df02e4bd78763e469bc659c33250115a94843dc71b763175eaaa5d6aa46
C018 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live.sh | 7a500c424b1bfb5cd017103ec37b7fbe7424d9284e044bafd89f8f28caa1019c
C019 | sha | T5\cl1304_keyan10_execution\work\wfreceipts.py | 8b575d49e0bd8186ae42ecac00567e21c5469f1ae4765ee2bc2064220be67505
C020 | sha | T5\cl1304_keyan10_execution\work\finishwf.py | 5a978de4e680a1901e22ebf5840425d348413e281d9e213abbbaa1d7607549da
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9416_10.4.42.241\stdout.txt | 7e50556b196548509231d077732982633f3ccd9e0cacf311ac1e8ca17e2d9d8c
C022 | sha | T5\cl1304_keyan10_execution\wayformer\PAIRS.tsv | f215498d8da33034b4658d10564ba3f257506b4bb18d8135e258242d9da1ba82
C023 | sha | T5\cl1304_keyan10_execution\wayformer\ADMIN39.tsv | 43e386983d1903321143ff33bb1ec913ab37adec7745a00c7fde7a5f3584409c
C024 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live01.txt | 03a41231f2615bc78538463b560335538510ec4788354288432d3d292399d416
C025 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9472_10.4.42.241\stdout.txt | bff5dd565bd711cca7617b8be0b858ebffbae3ce1c20d5ff2214422f659745e0
C027 | sha | T5\cl1280_environment_evidence\PROCESS_CL1280.tsv | 08953f1b63557436d360d29f46b5ac6a91a17b732473ec1d26c3dffcf36d9932
C028 | sha | T5\cl1280_environment_evidence\REVIEW_CL1280_PROCESSES.md | f036306a3a461f35046cc99105068d2ffe3742e5d15e11aca6b00af27be7cbd8
C029 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C030 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C031 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C032 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C033 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C034 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C035 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C036 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C037 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8
C038 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C039 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 3922afec86df0a8bc9bc88bf1e9915c73e89d4b4ce52c981293a41b48b880482
C040 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\transition03.txt | 558234d6372c6387053a2464db5b2b5acd964b1caceaacef4ca739537d82a91f
C041 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C042 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C043 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
```
