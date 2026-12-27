# 尚无新增正式论文结果。MTR 07B 已核收，06、07 各选三例，三颗科学读取仍锁定。[C91][C119][C151]

Tier 3 - 科研（10）CL1330 · 2026 年 12 月 20 日台北时间，各线按列明的最近回执。报告取代本目录各过程稿。[C01][N01]
Action: none
Kind: supplement

## DenseTNT WOMD

- **读前准备完成，尚未读取。** [合并申请 r3](t1/REQUEST_r3.txt) 第 1–10 行取代旧稿。唯一入口为 join30 的 tree 与 outer30_r2。第 3 项已恢复，三颗各交私表一次、三次应答和两端退出核实后，241 才预约真值并自主计算。沿用 B，保留 06 原批外层失败、07 中断及补验锁停。三颗原账与读回摘要已对上。K6 全收通过后立即合送 E8、正控采信、真值、私表、汇总和本次进程检查线由 12 调至 32 GiB。48 小时是拟议上限。[C06][C07][C08][C113] 1 [C116] 7、10 [C114][C115][C124][C125]
- 新分解与 a03 数值核心已合并。修复解包和路径后核符 96 件及两端 29、101 件。合成三颗各 5858 窗，主表 32 行、补表 4 行各 33 列，两端退出 0。现场身份、网络、数据与部分数值用替身。供给端从转换后的单精度转为双精度。合成九种布局首选 1652 项、六路 9912 项逐位同，不符布局走逐行式。出手有符号贡献和未出手绝对贡献用全体权重，保留负值，补项缺失不重开。[C11] 6–23 [C12][C13][C14][C15][C16][C17] 117–142 [C18] 124–146
- **正控覆盖有边界。** 按合同第 76 行逐项核双视图、基线、拟合、门限、交叉评分、支持名单、联合与独算、植入恢复和打乱、十项故障、双向 CV、峰值与退出。外审异议保留。真值安慰剂、G_direct 及强制变体、P_del、G_rank 全预算仍在正式首读同次做。合成小样不能代验这些项。[C04] 39、76、101–106 [C06] 7 [C117]
- **时间估计。** 已选跑 107 组。12:23:28 见第 6 个完成标记。按前五个间隔均值约 1199 秒推至 21 日 22:02，按发令预算推至 22 日 09:51。科研（11）收正控，118、241 原端优先衔接 21 日 22 时至 22 日 10 时，早到早接。桌面宜留半小时，保持在线至交接完成。通过并获批后，训练另估 12–16 小时，再加交接、扫描、评分与收货，争取 22–23 日出数。[C153] 31–37 [C85] 11–14 [C110] 1–13 [C06] 8–10 [N01]

## MTR WOMD

**07B 于 12:49:15 收妥。** F、C 各 5858 窗、3150786 动作。原 F 和回读退出 0，C 退出 1，末态永久未知。事后 335/336 映射相同，不能排除数值影响。我漏审了首次补验第 37–39 行的变量覆盖，已修正并保留失败。[C01] 40–45 [C22][C23][C25][C91] 1–2

每颗分母 3150786 动作。前三列为首选、保留六路按位、原 64 路同号的坐标最大差严格超过 1 mm 的动作数。末帧列为同号超线动作中最大偏差落在第 30 帧的比例。[C83][C92][C93][C151]

|种子|首选|按位|同号|同号且没换序|换首选／次序／集合|末帧|触及首选／六路|
|---|---:|---:|---:|---:|---|---:|---|
|06|12|125|1615|1614|3／29／13|79.75% [C201]|9／97 [C83][C151]|
|07|16|152|1442|1442|5／48／17|82.32% [C202]|11／104 [C93][C151]|

- **换序无法解释同号漂移。** 07 三类并集 1490，1338 仅在 64 路超线，同号峰值 237.51 mm [C203]。两颗全部 128 个批位置都有同号超线，首选切换均符合概率间隙必要条件。06 换号在满批零基位 33、47、94，断点 2979 前、当窗、后各 1、0、2 次。两颗可替换窗首选在六路外均 0/3247，唯一最大在外均 0/3150786。08 同流再核。[C83][C90][C93][C95] 295、298
- **定位。** 06 正常收货。07 全验后选例和汇总已落盘，55 秒连接超时，打印断管，退出 120 并锁停。我已从行政汇总重建字节核符。只沿用已存三例，首次取用验摘要，不重选。两端原批和单行须各自逐字节复现才做逐层比较。定位入口已完成差异独核和合成贯通，尚未正式复现。[C187][C188][C189] 1–8 [C119][C131] 106–120 [C148][C149] 1–9 [C150][C151][C158]
- **139 的 08 已获准并行生产，尚未签发。** 我手抄错一位摘要，签发前已更正。父端已部署，已取真实挑战，三份事实凭据已备。两臂同放第三盘，可用约 1735 GB，要求 130.84 GB [C204]，另留 32 GB 审计。台北 13:21:50–53 核到 GPU0 余 28542 MiB，仍有一个计算进程，两次利用率 83% [C205]、88% [C206] [C176] 1–14 [C192]。本组优先 08，尚缺空闲时段或可信同构共卡峰值和余量。07 从开跑至末检约 82 小时 17 分钟，08 暂留 120 小时，非完工承诺。[C96][C120][C126][C127][C129][C133] 21–27 [C177][N01]
- **241 训练校正。** 复用 407 项和 36854 条起源名单，保留 07 正式 a0008。06 于 12:27:37 启动。13:27:55 仍待退出，无锁停或中间行数。配对、07 和 08 尚无启动回执。[C193] 1–3 每颗先收预测，再独立配对验表，达标即接下一颗。06 实耗已超原预留，我把未签发的 07、08 组内排程延至今夜 20:40，完成即还，不作物理独占或完工承诺。[C194] 3–7 预测每颗至少留 60 分钟、配对 30 分钟。若同类阶段超过预留，后续按实耗向上整分再加 5 分钟。[C190] 9–22 主读合成每颗 25 窗通过，注入 07 对照故障后主表保全，未做真实评分。[C01] 47–50 [C34][C36] 10–15 [C163] 3 [C183][N01]

## AutoBot nuPlan 多对象 Q6

- **条件已批，12:53:16 完成安装。未预记，未开件。** 原留出端执行，CL253 供核，我独立登记计次和收货。原配置、隔离和现场 51 件已核回，桌面 15 件和两支配置已备，初始评估计次为零 [C208]。登记、两项独占写及收货已合成贯通。开件前核唯一权，分组优先 A。24 项全符才出表，各档报相对 N6、S 的点值和两类区间。仅前者判定，同档双甲才阳性，六上端全低于 Δ 才阴性，余未定。相对 S 直接描述额外价值，补充失败不重开。[C40][C41] 2–6 [C89][C100][C102][C103][C104][C105][C155][C178]
- **下一次资源合格交班即接。** 12:46:22 扣 K6 的 70＋24 GiB 和校正 8 GiB，同一进程已驻留只抵一次，余 11.81 GiB [C207]。主机可用 24 GiB 与显存 8192 MiB 是启动门槛。菜单净数组 4,681,487,220 字节未含全程开销，历史样本缺完整峰值。下一颗校正按当前方式需卡空余 32000 MiB。原端交班核实际时段、卡、主存、盘及净额，够用即可共卡。[C86] 2–3 [C101] 1–15 [C109] 4–12 [C162]

## 243 十窗及其他线路

- NDPNet 十窗四对交叉 57204 次，首选、前 30 帧和六分数逐字节一致。与旧正式、旧批量首选分别差 3、7 行。60 帧触发 11 窗，前 30 帧口径 10 窗。交叉后旧清单计数断言失败，另按实签 67 件核过。[C50] 1–15 [C16][C03] 24–35
- N1 08 的 12 行均精确并列。N2 06 仅 2 行并列，另 8 行严格领先 1–2 个固定单位。2⁻²⁴ 未必是浮点末位，两分数可反向动。噪声均值为 0 不能推出比值偏移方向。九窗占逐窗最大替换距离和约 99.46% [C209]。同菜单同真值下，|H′−H|≤d₀＋max dᵢ 的全窗平均上界约 0.201 mm [C210]，仅约束事后提升空间。迁移比还受赢家切换、兑现和分母影响。保留 V、噪声暂停和 N2 07/08 缺测。[C01] 59–69 [C03] 24–35
- 既有两模型 WOMD 不重开。HP07 a05 已关闭，代办例外不延用。142 上的 MTR nuPlan 08 与 139 分开，11:40:31 见第 1 轮、第 2559 步。Wayformer nuPlan 待 142 MIG 实例和第 13 项许可，构建与应用在 241。[C01] 50–56、73 [C52][C53]


## 证据索引与 SHA-256 · T5 为 D:\Codex\2026-10-23\task-5

```claims
C01 | sha | T5\cl_mainline_next_keyan10_return_20261220\NEXT_KEYAN10_RETURN_20261220.md | a2e5ba87b1d64e06d318c71819bf4aad2cc6199f7e196aa75bff052723be9aba
C03 | sha | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 5424ebe38fda90cb16cdc7714e6f12b87cd1d9fa76ff355e703282fd3e24fee8
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl1330_keyan10\t1\REQUEST_r3.txt | 0327c377a1d1458d013e014af8554c38807966a3015c59158561a1443e0d8587
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\FILES.json | c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2.json | eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec
C100 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10119_10.4.42.241\stdout.txt | 8ccf946fa1bfe09f50b5947ec5a04f28c1bc03545939a1bc57d240d42e8d752f
C101 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10121_10.4.42.241\stdout.txt | 85cd57a9f4bbe9b685d25096a54b61d1da8924a19eab6cd7af830cf8bbd88189
C102 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10122_10.4.42.241\stdout.txt | 10f96d2fb62a47654b984c8890f928ffd9445c1c4e0b2a1fbd0196fe52274caa
C103 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10124_10.4.42.241\stdout.txt | a2fd1b18979d2057de2f28153bc5538e61bdd885740b2ed56823680262ba9c63
C104 | sha | T5\cl1330_keyan10\records\station01.txt | 4d35e9d29c9ac0ad9744d0aad87ca760742eab726e4ffc60eea2b5d854a8932c
C105 | sha | T5\cl1330_keyan10\records\desktop03.txt | f5efa1ce936f81d3a9beaf5a760114d070f0b98c9431118f9d42ae3146e4495f
C109 | sha | T5\cl1330_hp_origin\records_r2\Q6_FIELD_AFTER_10124.txt | 09996bd12c5721c6d2b05da21d3c93703f4bedba4cdeb7fade40dcac82dcb4c4
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\sim30\sim04.txt | c8891684c58b84784fc3e69c7bd527c444fc7462fe0ed79f389a8ce7237f8da7
C110 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\prep30\HANDOFF.txt | 53cda9d570ce368e654bd061f620cb7da4a447d6731649df7e0d0e5d190040f4
C113 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9719_10.4.42.241\stdout.txt | 1636434c33c9fcc6665db99f43605e61fe539b866e5c709d85a000a3495cbeb9
C114 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9693_10.4.42.241\stdout.txt | 50f5b507c32c8eee8e264a26833567a8f5e52fd5f926ed38bb87e1ad8078b733
C115 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9696_10.4.42.241\stdout.txt | 69b317719669e409d4d024b37c8a24e39d8b8e174b92a74f735d58d75f74cbab
C116 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_observe | a6a2bfcf33af194ca6a5093e8b56a5e95dbf92ed2aa8bdeea4d4f55aa4cc3880
C117 | sha | T5\cl1325_keyan10\work\verify25_01.txt | 2187766181d86fee216bf2cc744cd410a88149acc055808503d12a9debd2d06f
C119 | sha | T5\cl1330_keyan10\mt\OWNER08P_r2.txt | aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\sim30\checkpc01.txt | 1d9139f055f4849974aadce0e2785fefd29c7d39ce5937fb996376ea8474fcc6
C120 | sha | T5\cl1330_keyan10\mt\REVIEW08P.txt | 703dfad44f1a48d72eab5745d8e32f9d027113069da9e3d13aa8c52d5d454433
C124 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9697_10.4.42.241\stdout.txt | 1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e
C125 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9700_10.4.42.241\stdout.txt | 8f20b5d8c052533ea0f4c21a2fee3488177504f2ee3ce79a2467f9f6c2e988bc
C126 | sha | T5\cl1330_keyan10\mt\OWNER08P.txt | 6e300d0ae06897fa3f5f97981428a733e61d94f0d24b66f80c42967e5fb2d3bc
C127 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\challenge.out | 4c43e35e6e3af136be010d5f0e66a6992c03ff4b43422e59cc0a1fe6daa0b695
C129 | sha | T5\cl1330_keyan10\records\decision08p.txt | f7fa21a5aec6aa45fc5ca2b96d4aa5b473ea581d9ff3fc6e5bdc7a96ba03ae3b
C13 | sha | T5\cl1330_keyan10\records\join01.txt | 73fbe8fd68da4b2c44627555dd9d1902a04f8324d1f1cd7e5df9ca5295bdbf96
C131 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\locate\bound.py | 57698a38a8444cd221d1e520360b512821681ed3880b997952e046d38d57906a
C133 | sha | T5\cl_mainline_review_handback_20261220\HOLD_139.txt | 1c6c6ce71efa444943e2566fc1ff3f2f488de856a342450f264d374faddb43be
C14 | sha | T5\cl1330_keyan10\records\layout.txt | c99ed4ca7d7dc557fe831fe467a2352027a5ece5bf435c25043368baeec63ff1
C148 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10131_10.4.42.241\stdout.txt | ba41de394863622c61671b1dc30d2e302cc7c91cea5682023a5a960298c0ab3c
C149 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\diag07receipt.out | 6fd820b8facb7e40cb71a96cdb24849b721dbfa31758d1d77c8e9ab6785394fa
C15 | sha | T5\cl1330_keyan10\records\fields30.txt | add58b7d9b021df0d1ebd913374e54aadfd679eb13640b629687b3b3c50e8e75
C150 | sha | T5\cl1330_keyan10\mt\DIAG07_HANDOFF.md | aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38
C151 | sha | T5\cl1330_keyan10\records\verify_diag.txt | cae19a8c5e3caf363864d820201a8b3182fdcec523eaeb5520abb78070d6c95f
C153 | sha | T5\cl_mainline_check_1330_20261220_1225\SNAP241.txt | f49721c2c12001feddf1ed13a7fd490df38c295fdb9143a3a9b6970d8d75e3e2
C155 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1330_q6\records\review_desktop03.tsv | e64938c75130dc3f63f29cb70fa389109b1eed542d79cf5e199d7105feb1ff78
C158 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\contact08.py | 7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33
C16 | sha | T5\cl1330_keyan10\records\audit30.txt | 641f90038c5c027f2f23f2a9105c6faa5a1f63ddf83ffab9a3dd8d8b75c8b3be
C162 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review7\code\site241.py | 1d74240d006885421c63a8706a67ed104b276bd8c33fcefd2a8ef4ed82ccda4e
C163 | sha | T5\cl1330_keyan10\mt\PRIORITY3.txt | 10735290c2789e6c746d60345b30646943dd5c1683ce4857259c48af0eb5d2a3
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\provider24.py | 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709
C176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\resources02.out | 6e90da3f1520ab9469a001dc2c6c3495dd57d24fa3062fb82553d0c93f94fb0c
C177 | sha | T5\cl1330_keyan10\mt\PRIORITY139_08.md | 97a432d6400ae97eac15bdc4f3b665ba9a799afbc435e0ed84465570362fd39b
C178 | sha | T5\cl1330_keyan10\records\desk_material.txt | 77d89a9e5e0a5e78e543c3e42fb573b29b4cd6b764fcfa308a2834fd40c66d79
C18 | sha | T5\cl1330_keyan10\t1\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C183 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\follow.py | f3c28e05e8da444e9b21a9c6acddbd64872ff794d8e1845eafd31cebd17a6f51
C187 | sha | T5\cl1330_keyan10\mt\REVIEW_TRACE.txt | d13954b1db319234cb84f119cfb813bdf9b8cb8c2e9b842d54440a911a78f55a
C188 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\locate\TRACE.sha256 | fe25f5da90bb2b34bcc35dc0bcc213d2b3e95ab8cd5b2d5b5034719f04cecf2f
C189 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\locate\chain01.txt | 56d2eb190320aa4aa2bdb576de79c32a5875272826d36af63935e9bde5655664
C190 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\training\follow_timed.py | 6620cdd059899e4b037886593e6c4ab4d641e0f59afdba054604f767a949e39e
C192 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\resources02.status | e279921c902b419e5c2f01d2e19460eb04a79443e6efa9c4dfe8e43b55c8e085
C193 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10145_10.4.42.241\stdout.txt | d423fded58001856fb949259998341b5a87e4f51216ddfa26916c363f164fc57
C194 | sha | T5\cl1330_keyan10\mt\PRIORITY_FOLLOW30.md | 0da4da1e4d73c44ea8199f7efef81b3558b6b38398e633f12a8da6fe0727949a
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\admit07files.out | 111ca92b74d265da115efdb89cdc31b14818ef11f35267770e61dcb9030ef45b
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\exception30\project.py | 046d05e3cd6e336c9e7f348177a4bb890a46f43c6d4c47a3ddf39ec6c9bcb76e
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\check2.txt | 23bf30e0b482296efe39ab7188a86cff64455f8e12cefa864892fddd580db006
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10105_10.4.42.241\stdout.txt | a236264b35e8e054227c1487da6006f6757e7cd8650f461b7a17f352d3ea5a72
C36 | sha | T5\cl1330_keyan10\records\mt_flow.txt | 639fcdbbad60e731d715d82772f18f93c913744e530610875d056269f114316f
C40 | sha | T5\cl1330_keyan10\q6\OWNER.txt | 8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069
C41 | sha | T5\cl1330_keyan10\q6\REQUEST.txt | 0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d
C50 | sha | T5\cl1330_keyan10\records\cross30.txt | 7815426c082506f478ef41133eca101ee23da0fb52d6c6a0167ca9893b8851ff
C52 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3256_10.2.15.142\stdout.txt | 782235c7e5a9d8e0dc02cc8cd0b944db6ad103addeba7c7bd8e464e3e0b6a96a
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\REPORT_CL1330_WF.md | 6524905b1b3f1632fab3f44c9e3cdaca817c10beb0e400267ab58f8c6f97aee4
C83 | sha | T5\cl1330_keyan10\records\interpret06_310.txt | 248f9ab0a2634eac5af7d63e46352198939128ce9452ab92aaf084730c79f812
C85 | sha | T5\cl_mainline_check_1330_20261220_1225\CHECK_CL1330.md | a96b0e12616bc0888b4962708e49d9bb143f83c203489c340927cc4812e18e00
C86 | sha | T5\cl1330_keyan10\q6\PRIORITY_Q6.txt | 078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561
C89 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1330_q6\records\CL253_Q6_ATTEST_08.txt | c641246f3bfc6f5f3b596663378c6ec7f924d9bee8ec343b457c856823e85820
C90 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C91 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\receipt07b13.out | af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\final07b\aggregate07b.out | 9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0
C93 | sha | T5\cl1330_keyan10\records\contrast30.txt | d003e42e1558f93d580bf9241c9dba52f450a11759882244207289fd3a091814
C95 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C96 | sha | T5\cl1330_keyan10\mt\REVIEW08WD.txt | 42c551d2e8b0f8573a1b238781f6ef3e9eb2498f585d7999b6b55873c2d9e136
N01 | nocode | 本轮协调分工、处置条件和时间推断，未增加实验结果
C201 | value | T5\cl1330_keyan10\records\verify_diag.txt | 1 | 1288 1428 (\S+) | 79.75% | point | single
C202 | value | T5\cl1330_keyan10\records\verify_diag.txt | 2 | 1187 1289 (\S+) | 82.32% | point | single
C203 | value | T5\cl1330_keyan10\records\contrast30.txt | 3 | peak mm (\S+) | 237.51 | point | single
C204 | value | T5\cl1330_keyan10\mt\REVIEW08WD.txt | 4 | =([0-9]+) B | 130.84 | point | single | 0.000000001
C205 | value | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\resources02.out | 8 | , (\d+) apps | 83% | exact | single
C206 | value | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\resources02.out | 9 | , (\d+) apps | 88% | exact | single
C207 | value | T5\cl131_post_seed2_tools\phase_b\ssh_log\10121_10.4.42.241\stdout.txt | 8 | room_after_8 (\d+) | 11.81 | point | single | 0.000000000931322574615478515625
C208 | value | T5\cl1330_keyan10\records\station01.txt | 3 | 'evaluation': (\d+), | 零 | exact | single
C209 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 33 | percent (\S+)$ | 99.46% | point | single
C210 | value | T5\cl_mainline_review_handback_20261220\RECHECK.txt | 25 | bound (\S+) windows | 0.201 | point | single
```
