# 118 MTR nuPlan 07 核对作业 · 行政回执与执行准备 [C01][C03][C04]
Tier 3 - 仅列现场证据与待发参数。现有作业未启动，本件不签发执行权限。[C01][C03][C04][N01]
Action: none
Kind: supplement

**12 月 22 日 11:09:34 台北快照。** 118 原 GPU1 型号 RTX 4090，UUID 与配置相符。总量 24564 MiB，已用 5106 MiB，以设备直报可用 19058 MiB 为准。主存可用 117627600 KiB，交换区只余 68 KiB。系统盘可用 109976936448 B，Lab Drive 可用 15934634246144 B，分别超过原作业下限 69976936448 B、15434634246144 B。原查询一次成功，不作实时保证。[C01][C02][C29][C37][C38][N01]

- C01 第 18–54 行显示第 40 轮副本 783998365 B 和输入行政标识在场。七项控制、暂存和输出路径均未见，公共父目录在场。仅查已点名路径的属性，未扫描历史重命名目录，未打开权重或输入。原输入摘要证据为 C22 第 13–16 行。未把旧摘要当作当日复算。本岗没有另行安排占用该卡的任务，其他岗未兑现承诺仍需统筹在发出时核算。[C01][C02][C22][C28][C38][C39][C40][C41][C42][C43][C44][N01]
- 现场软件两项摘要见 C01 第 55–56 行，匹配 C30、C31。解释器和训练框架版本见第 57、62–63 行。直属包目录未报 Torch、NumPy、CUDA 或 cuDNN 元数据，不能据此判缺包或断言栈未变。C21 第 45 行只证明历史版本。仍缺当期栈同源证据、配置和权重说明到位、监督器与作业部署核签，以及正式发号复令。[C01][C21][C23][C25][C28][C29][C30][C31][N01]

## 显存依据和备选次序 [C03][C04][C05][C06][C07]
C06 第 9–40 行的起讫对应 C08 至 C20 第 6–7 行。第 42、44、46、47、49–51 行提供进程数和预留量。C05 与 C06 第 6 行显示原底数 24 MiB。原生作业同刻三个进程各 6300 MiB，整卡 18943 MiB，扣底数的增加为 18919 MiB。其与进程预留峰值和 17398 MiB 的差为 1521 MiB。整卡采样、进程用量和各进程峰值的时点不同，无法分离纯上下文峰值。[C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C24][N01]

按本轮指定口径，三进程采用同组最大观测差 1603 MiB，来自 2623 减 1020。future128 无同期整卡照，采用自身历史预留和 17704 加此差值。八进程证书按同型 6949 MiB，未挪用十二进程的 10412 MiB。拟用额内保留原底数，不再扣一次。按现场可用量只减尚未反映的并行承诺，不重扣当前占用。这些是调度估量，不能保证峰值。[C03][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C24][N01]

C03 依原序列出预算 19307、19297、6949、19257、10985、2623、19001 MiB。当时第 3、5、6、7 项分别余 12109、8073、16435、57 MiB，第 1、2、4 项分别差 249、239、199 MiB。仅在复令确认允许暂留未发项时，足量项可按原相对序单项串行，其余留在同一清单。C03、C04 取代本目录无版本号的参数草稿，保留旧稿和原始程序，未动原作业顺序文件。[C01][C03][C04][C26][C27][N01]

## 入口与职责 [C04][C23][C26][C27]
原 ORDER 仅列七个核对任务的名称和摘要，原文逐行见 C26。旧链第 31–44 行串行并有重试，不照搬。验收表第 14–21 行、补充第 15–38 行和原放行第 22–34 行未见冻结七项跨作业次序。原先正式后证书的生产安排不在本单。单作业独立进程、独立写路径，共用只读输入。窗口选择、批内置换和还原由 C23 第 84、115–127 行决定。保持原卡、环境、批量、进程数与判据。未批准调整发出次序时仍按原序等待。[C23][C26][C27][C34][C38][C39][C40][C41][C42][C43][C44][C45][C46][C47][C48][C49][N01]

C04 为逐项参数表。原岗须先核授权、版本、落点及资源，单发后保留原退出，拒绝不重发。监督器第 336 行先读窗口清单，不能用来探测资源。CPU 比较 K6b、K5、K6a 分别需要第 2 项与第 3、4、5 项，K7 只需第 7 项，K8 取第 1 和第 6 项。原头部汇总器会扫同级目录并取旧文件名，不能直接调用。仅按七项原头部和结果核新代码名及摘要，交本机判定。原合成证明范围见 C35、C36。本次未重跑，未进入生产、评分或其他站点。[C04][C23][C27][C31][C32][C33][C35][C36][C50][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\admin07_118_once_01.txt | 13461925e062a91dcc63083b571ef154db366cf28d31a984679062bb693ae63b
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\remote\admin07_118_once_01.sh | e25c1dc16ae1fa91b0f5c85bb30175edf0818d87a7ed052711c985546de72cd6
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\admission07_01\REQUEST07_r2.tsv | 2146b9b6a7820df66fa8bd747b40769d6df41d324bb01439a390c818b19b7b18
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\admission07_01\ENTRY07_r2.txt | f50a6e3f75fa5262ed45480dccfa8bb3548df822ce6a4c5fb1430afa1f7e2508
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_start_checks_gpu1_out.txt | bc91da9fe755cade6a5679718948e7c4ea91d63dbc259ee3992c30f0e40ea6a7
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_24_out.txt | ff91d85cbc31e8923817e166b868f49a85d76617abab9a49d0e139469987eb93
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_gpu_mem_01_out.txt | b22bac358b5d98f4c4b230fbab9a92ede36fdfe29cccefa4063651dfed6068f8
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_01_out.txt | abcc036e712be7a2f571ec837a827a8f201251e232738583216f7c6687ba54bc
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_05_out.txt | dd6c2f147fb7d1f876349d832e6bf988b2523ac1db92d627dd7f79b4d53145bc
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_06_out.txt | e533f5342a8b79901f459873ff57feefdc9805b13c1054395e0979f64f26c4e7
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_10_out.txt | 6471ee18e67789a612fa984c0a665aadfb4ee90aaf1d73effb15ec45e4f2d022
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_11_out.txt | 304e14ed12be3a8efad4bae155c1b16fbdb7c4baeef3d8ae8226854170887e09
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_12_out.txt | e2f36ae2a2fd23454ddbd1e64ca3f46e962458ff41d0df33bc1c1c19177199a1
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_16_out.txt | 4e88f8620d1024c3ded192ff5c4b2169b81f5f004cc941c3feb0a2666a042f66
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_17_out.txt | 11259eb992901bade2db1498eacd6a897026a8530f002ade4a334b773cf407c5
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_18_out.txt | 026ab3212c0dd199a423eea6806df6441ebb95036148cc4a02eba1fd190a975d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_19_out.txt | 37dbae2fd304a02f138ccb72e339ce383cb6545177aae6721d39c17898d6c7ee
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_20_out.txt | deaed03eb247040cb9a134e8828daae2a67e4b1186e95becd4e3c363ebe7d2f8
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_21_out.txt | 26fc9cc046c4b696df9e3b28a580e5eef0abebed2be473ac00bf093518b97162
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_read_checks_22_out.txt | 7644b2edb54cfbfded5a484df18255777d5dd5446460a372871b8874ca931eee
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\probe_118_02_out.txt | 19f9a223c36efb1234354bda1f3df0131d419e76b6a40d81931d146187b1110e
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_check_inputs_out.txt | e32c3dd041e4b7469fb9ee09a8efbd38b419e290a18d4954d5eef01fe93793af
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\increment07.tsv | 0afce870c5010423e5a3c78cf92a09dccdaa145a061d624b3e54a01303c11558
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\SHA256SUMS | 47ea1e2f467fd85c98745e4e8e2fa42b9faa759a9bf1d506181be66d47b54b72
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\ORDER.txt | 600a182cb6385ab4bbbd7cff81a892a32474edea7d7886eacc98b05ded4ec05a
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\PAIRS.txt | f29fb3058f7e4c4e5a2edb3352efe999b12381bcf174cc81808ea931ce661fa7
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\payload\WEIGHTS_07_E40.json | 3954b9679ce5ebc4c6812bc2d880df582d527741fe696feb27233555b8590b85
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\payload\EVAL_07_118_GPU1.json | 48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\print_heads.py | fddf1889196d8a81e06d63cf0147978d2e770fcacfca46069bef676142247b6a
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\chain_checks.sh | a49d9e9be921b27ee74ae587170fea6821b43d59451a52676a03302c2c240adc
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PC07_CHECK.md | 8fe712c5e3625b13dda04acb3ac72fb6a4c66def89ec778e1fb72b923df83583
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\CLAIMS_PC07_CHECK.txt | 2192904146bc99bbe47a99005bdc46f9c2589caa918eb5d7ca5af67a73b09cca
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_future128_s07.json | 782f1edd23193c371cd8c58c3f4fe1f20d4079cb3f59898b16d1ebcdcb71c81b
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_off_s07.json | 9ab5d57b4d3d5a62e6d8ad0292aff9175e070f03b3faf44d63cda581e1f94a31
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_cert_off_s07.json | 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_perm_s07.json | 5096c913c825eb108e679a30767a3cf02bac0b8c4a8e4d074e076474097919d9
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_formal_batch64_s07.json | c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_future1_s07.json | b175f0a361464bd131935ec8fa7047641f0b60d21b6a40f33f38483d0d2fcc2b
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C46 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C47 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\prepare07.py | 80e0fc8c4e14035bfa03158ad9255e0b52e95a89b86e347e1f8190034ade82af
C49 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\admission07_01\PINS07_r2.sha256 | 52f9304f54a3f779095cb926ee7b051da758bcd6790c4f0865caf3a79435665b
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
```
