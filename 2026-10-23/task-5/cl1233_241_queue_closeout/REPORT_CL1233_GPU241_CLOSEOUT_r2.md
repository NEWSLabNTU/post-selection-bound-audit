# CL1233 | 241 双卡收尾、跨机前置核对与 Wayformer 接续 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:03 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

首稿引用的检查点全摘要未直接绑定文件，保留退件。这里以两份回执的 checkpoint_sha256 栏为据，补入最新转运轮询。[C48][C49][C50][C51][N01]

## 已核 · 台北时间，12 月 14 日至 15 日 [N01]

12 月 15 日 00:59:46 快照，241 GPU0 空余 28,182 MiB，利用率 99%，GPU1 空余 30,743 MiB，利用率 68%。三条计算进程均非我方账户。tmux 只列 wf31_cl1019_a01，窗格已退出。当前两卡都没有我方运行项、结束估时或已挂的 GPU 接续。排程按可用显存判断，其他用户在算本身不作拒绝依据。未动任何进程。[C02][C05][C06][C08][N01]

| 卡 | 上次正常结束及原因 | 下一项、能否自动接续 |
|---|---|---|
| GPU0 | 补量 21:01:23 退出 0。原 21:15 补位提前领段，21:30:21 已完成，LR_END 与 RUN_241_GPU0_END 均 0。CL1200 排除接 08 | 主线优先给 AutoBot 多对象留出。未获正式令，不挂。当前无可立即插入且可承诺随时完整让回的在案项。[C14][C15][C38][C43][C45][C46][N01] |
| GPU1 | 12 月 14 日 MTR WOMD 08 两段全完，最后一段计算 23:25:34 结束，队列 23:28:04 退出 0。仅此两段，段表已空 | 候选 Wayformer WOMD 08 的 P7。P6 已设转运，未设 P7 自动开跑。开跑需实际包及其放行，尚无确定起止时刻。[C01][C02][C05][C28][C29][C35][C36] |

### GPU1 结束证据与保存范围 [C01][C02][C05][C42]

- 已核。段 [4500,5250) 于 22:06:30–22:49:05 计算，退出 0，22:53:10 核验，23:25:34 登记。段 [5250,5858) 于 22:49:12–23:25:34 计算，退出 0，23:27:55 核验，23:28:04 登记。两次 hostcheck 均过。计算结束和 R 通过是两道判断，R 处置见 CL1234。[C01][C02][C14][C16][C42]
- 最后两行原文摘录自队列，可与 00:59:46 快照交叉核对。[C02][C05]

```text
2026-12-14T23:28:04+0800 ZQ_DONE rows done on this host: 2 last answer of the table: NONE_LEFT
RUN_241_S08_END rc 0 2026-12-14T23:28:04+08:00
```

- 等待程序只在退出 5 时再等，首轮 20:49:08 已以 0 完成。队列没有下一段就结束。共享进程结束后保留约 3,600 秒，12 月 15 日 00:29:33 记 SH_END。原队列没有衔接其他模型的指令。现场四份相关程序摘要与本机相符。[C02][C09][C10][C11][C12][C13]
- 原 epoch 040 检查点在位，这次只查文件状态。两段实际回执的 checkpoint_sha256 同为 372280801a46…e699751f6，完整值见 C50、C51 第 1 行。[C50][C51]无段中断可续。两段本机均有 END、清单、SEG_VERIFIED 和 done。00:44:49 NAS 已挂载，约定的两段终目录和 .copying 均未见，故只认本机完成，未证实异地归档或全种子通过。[C01][C02][C06][C16][C42]

## 241 空档可用性 · 已核与估时分开 [N01]

**跨机检查已从依赖核起。** 本机和 NAS 窗口表的 SHA256 均匹配。按两套包的记录路径和 241 既有求值根核对，入口、源码和配置 75 个引用均缺失，合并为 71 个路径。6 个权重落点均无文件，指定环境解释器缺。派生件接收目录没有生产入口。仅据已知绑定及备选落点判断，未遍搜机器，未重哈希权重。逐机规则要求先核齐，故停在依赖步骤，无数值实跑，不能说数值检查没过或已通过。[C03][C04][C07][C17][C26][C27][C41]

| 主线 | 在 241 的批准及无标签检查 | 一小时、时长和让卡判断（推断，邻机实测另注） |
|---|---|---|
| NDPNet WOMD 08 | 可先核跨机条件。原 CL1201 的数值包指向 133/139，正式作业须另按摘要批。需全 5,858 窗 S0 同机两遍、首两窗 N1/N2 与 S0、对 243 正式账本。未具备环境 | 无法承诺一小时。243 两遍实测 13:54:38–15:13:35 为 78 分 57 秒。118 的 A 六遍共 70.2 分，机器不可互代。241 无实测，正式全程未知。分片与主机先锁死，同片零正幅同机，无临时转出保证。[C03][C04][C17][C18][C21][C22][N01] |
| NDPNet WOMD 06、07 | 既有包限 243、118。迁入也需跨机复核、同片绑定和准入 | 依赖未齐，一小时不能保证。243 上 06 的 N1、N2 估 24.6–29.3 和 25.9–30.8 小时，118 双卡 07 的 N1 估 9.6–15.2 小时。无在此空档内干净交还的依据。[C04][C18][C19][C24][C25][N01] |
| DenseTNT WOMD | 正幅和同机零幅基准按 118 处理。241 没有可直接沿用的放行，即使只做跨机比对也不能替换已定基准 | 缺环境且没有一小时内能完成的同机闭环。118 双卡正幅估每颗 14.5 小时、合计 43.5 小时，未计额外开销。无法保证随时让回。[C04][C20][C23][N01] |
| AutoBot WOMD、留出 | WOMD 多对象 R4 已正常结束，原分组亦已交。留出正式接线、终审和启动令未齐，Q6 只签计次 | 跨机检查不能解决权限。旧合成演练约 43 分钟不代表正式耗时，不重复。正式单次任务不可抢占。[C14][C38][C43][C45][C46][C47][N01] |
| MTR WOMD、Wayformer nuPlan | 无可领 MTR 段，R 处置暂停。nuPlan 留出前向限定 142，241 的 B 是 CPU 且未正式签发 | 没有一小时跨机检查即可上卡的项，时长与交还不适用。[C02][C15][C16][C37][C39][C45][N01] |
| Wayformer WOMD 08 | 241 GPU1 原定候选。先验 P6，后做实包和逐机核对。无另一个可提前开跑的跨机检查 | 尚无法定一小时内开跑。07 参考段 124 秒、间隔 35 秒、全动作账本 3,755 秒，共约 65 分钟，仅作主段参考，不含转运、审包及后续。该项本身是接续目标。[C17][C28][C29][C44][N01] |

## 142 训练之后，分别看三项自动化 [N01]

1. 已核。00:56:34 的 142 GPU1 仍有训练进程。MTR nuPlan 07 的 chain_mtr.py 在 WAIT_CARD，原恢复进程在，无 STOP。资源观察器 WAIT_TRAIN。原队列在等训练终态与卡条件，未部署特殊暂停。Wayformer nuPlan 7b 第 13 项仍未签。[C34][C37][C40][C45]
2. 已核。Wayformer WOMD 08 的 P6 电脑转运程序保留，约每 300 秒一次。00:58:29 和 01:03:31 仍为 WAIT_FINAL_RECEIPT 134。[C35][C36][C48][C49]按 20:32:22 的 125 到 00:43:25 的 134 线性外推，余 16 轮约 7 小时 26 分，完训约 08:10。轮询有滞后，仅作估算。负责人给出的 07:39–08:16 是完训窗口，不能当作 241 开跑时间。[C28][C29][C30][C31][C32][C33][C35][C36][N01]
3. 已核。P6 核对落地后程序记 DONE 并退出。CL1204 只放行按实件生成并送审，未放行实际 P7 上传、预跑或占卡。GPU1 无已生效的 P7 自动启动指令。未另挂重复任务，未动他人进程。[C05][C28][C29][N01]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9040_10.4.42.241\stdout.txt | ed078c95df678fdc8cc6219a8d292bd5cd8f40e4262502291120efac55e1fa62
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9073_10.4.42.241\stdout.txt | 041477e7e48d01687d1da98d2a1e4391aacdbee2052afb018f8473d7d108cb0a
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9076_10.4.42.241\stdout.txt | 23468fa771117463acc50e3a686a919031f44bed235ba90a64dde21569540516
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9078_10.4.42.241\stdout.txt | 4a32bada52ec2927ee724e240ebbfd9ef6f8066299cd0bd76cf4e7fdc8484a22
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9081_10.4.42.241\stdout.txt | 2b24c54c8b1ca9dac7ad821c833074a3b1145fce293e0fdf1a7fc1d3f2e92002
C06 | sha | T5\cl1233_241_queue_closeout\queue_closeout.sh | b538fddf3c625efa3a667e334dcc885af4060aebcf29f9e7d554a9ec340770ab
C07 | sha | T5\cl1234_mtr08_r_diagnostics\crosshost_inventory_241.sh | 581f9728e0800d02094b4349b182c9b2230d77dccad0a02f35c01507fe056abd
C08 | sha | T5\cl1233_241_queue_closeout\snapshot_241.sh | 24b0b1b8d97386b658e7ccce73a410ec14db88fbd73c8337f9cd169d2da17118
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\s08_run.py | 8a79dea9eb0bd2b463cb50bbaf5f43b5cc35458844cd680ddbd8101aed7b7eb2
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\claim_row.py | b4e09d88bf8ed35daef518b3211bf36562c2c192d5552f56f47cd6f296f24f76
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\share_241.py | e3fecadc2a37a5981bb012b1b5ab7adaee664652aea594726609cea425d2e4d1
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_rounds_s08.sh | ec9a27a4c7ceda090f758fb52b04e2b0325369818ea4e4fd1d0826fc2f82ac66
C14 | sha | T5\cl1219_241_runtime\RECEIPT_CL1219_241_r2.md | 33fb8ad11d562f42100fcd709c8e362615e4e3ccdc0ad24ab2c96417046afde2
C15 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C16 | sha | T5\cl1234_mtr08_r_diagnostics\REPORT_CL1234_MTR_R_r2.md | d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5
C17 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C18 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C19 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C20 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\records\watch243_01.txt | 660338c2339b96fc0b5b9e431969ca3f6fbc1398224b90230d1eebfda04063f1
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | a13b7153420151831da4f99715f22ba81626a8386b5da60ec3bb382acbdc305c
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md | b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\expected.json | bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\code\expected_02.json | 9e6046f37fad311c619726680cc980e4716b6491e3fd8ee083bbfabbed6545dc
C28 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\wait_p6_s08.py | fb785a007561dfe01b2d5557589f0a26cc0b433104e01e38e36bf8395b3eb3ee
C30 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2859_10.2.15.142\stdout.txt | 382467156b241578c4ede00337ea4aec45cb6ae4b6e5d9c1b6f32e9d395df0ee
C31 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2859_10.2.15.142\meta.json | 9088443886bc1927ea6827c5d627728b3d66c906953c833de0dd02bd4dadb571
C32 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2921_10.2.15.142\stdout.txt | d5f4d4f814223b007d06864dc8e84cef045e4d2ee272d937c7dbd53c2c9209e0
C33 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2921_10.2.15.142\meta.json | f7b6a5734c243e0939e3b01d8ef7fae3458f31f6cc7936550127306bd0440bb6
C34 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2924_10.2.15.142\stdout.txt | 1a7ca7a76b0d66d9d812a2942b2428eb5f06a4102816b37aa452ca324d2ef747
C35 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2925_10.2.15.142\stdout.txt | d5f4d4f814223b007d06864dc8e84cef045e4d2ee272d937c7dbd53c2c9209e0
C36 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2925_10.2.15.142\meta.json | a88ee6ad1fbd9f54f606823ec8de69ed01c28e0222e2a88c79a2b421c7bbd653
C37 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C38 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C39 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C40 | sha | T5\cl1203_keyan9_scheduling_and_receipts\queue142.sh | b24c74115df28ddba6b40de6dc94d4e6a4a6b9c540a20efafdd32d519bdf56fc
C41 | sha | T5\cl1234_mtr08_r_diagnostics\prereq241.sh | b1aac5607f89fb296ac328fb5e3bc2371b4c482d315fbaabaaf9ca532155c32e
C42 | sha | T5\cl1228_gpu241_mtr08\REPORT_CL1228_GPU241_r3.md | a21b8a1dababcd8ba94e6239ef37d2b4c9bbd2edefebf9d7ada62b7f325225c6
C43 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C44 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_SECOND_RETURN_S07_MAIN_20261213.md | 4ccf606fc03113b095a9bb4c1d548352696aa31a57aaf09a5314305715c7b104
C45 | sha | T5\cl1232_heldout_small_cell_review\REPORT_CL1232_COORDINATION.md | 23067624e43667b363e8fc3ee76d392d919bfc06ccb038d80e374971d143761f
C46 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C47 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C48 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2926_10.2.15.142\stdout.txt | d5f4d4f814223b007d06864dc8e84cef045e4d2ee272d937c7dbd53c2c9209e0
C49 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2926_10.2.15.142\meta.json | 726fa416f317214899b2ed9105ddce5ada1054f587e5efacdd0114ff97643325
C50 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_4500_5250.json | f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e
C51 | sha | T5\cl1234_mtr08_r_diagnostics\SEG_VERIFIED_s08_5250_5858.json | 9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
