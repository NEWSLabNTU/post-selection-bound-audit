# CL1304 · 118 分项申请与 243 主读准入 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 01:45 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]


## DenseTNT　准备统一 B，保留原源 [C005][C001]

论文要同时核对事后替换空间、训练校正和同信息修正后的额外收益。现有 133 三颗六路 60 帧和 118 的旧训练表仍各有用途，但旧生产精度缺证，不能用后来复放补签。维持 CL1205，不替换旧账、BASELINE 或既有噪声产品。下列内容为分项拟签，未授生产。[C005][C006][C007][C008][C009][C001]

**请先确认的实际取舍**　建议新源采用等精度定长存储，逐窗独立签收，允许以此作为 B1/B3 精确版本的审查基础。若不接受格式变更，则保留旧库结构，待有合规容量再办。当前未核配额、实际分片、封存端及收货通道，不启动。[C010][C011][C012][C013][C014][C015]

- 01:21:20，118 两卡 UUID 分别与旧脚本 DD02:10 一致。/home 与 /mnt/renegade 可用 63.696、66.721 GB，两处用户父目录 0700、0755。拟用 /home/thsxw/dense_B_CL1304 和 /mnt/renegade/thsxw/dense_B_CL1304 两个新私有根，均未探、未建，第二处需实核继承权限。网盘文件系统 16.44 TB 可用不证明项目配额和新用途许可；CL1192:42–46 的内存网盘方案属于旧子集。[C016][C017][C018][C019]
- 沿用旧主账脚本启动时 30 GB 的工程保护线作为两盘规划留量，并非负责人新硬门。旧整库加一套派生和记录 116.030 GB，双盘预留后差 45.613 GB。单放旧主账 86.884 GB 也超。新源每动作 4 序号＋1 首选＋6×60×2×8 原生坐标＋6×8 分数＋32 物理身份摘要，三颗 57,852,418,890 字节，完整有序物理键由已绑定原名单、生成器和行号重建，并逐行验摘要。原始全长不删，真实源仍须另留索引、封印与现场回执。[C018][C011][C020][C013][C021][C015][C022]
- 近均分每盘约 28.926 GB，训练记录代理 0.116 GB 之外，双盘共余 12.448 GB 给索引、日志、临时、训练中间件和其他变化。按每盘另占 1 GB 的示例，较小盘每颗最多 1,864,607 行；执行前必须按实际整窗分片、页块、并发、训练存储和各盘配额逐盘核算。全量 R9 若在 118 共存仍差 16.582 GB。拟按原序直接流写 241 的 /home/thsxw/dense_R9_CL1304 独立接收根，源读两路归并，不在 118 留第二套，241 只保留 29.030 GB 一份、原地回读签收，另计清单和临时峰值。01:16:58 该文件系统可用 1,370.77 GB，不等同获准落地。拒绝直送则等已获准空间，不能擅用 NAS 或删旧件。[C012][C021][C015][C023][C016][C022]

|单项申请，批次不得串签|实际对象、程序、核验及停止条件|预算与签发前缺口|
|---|---|---|
|B1 仅无标签主账|118，三颗各 5,858 原窗，3,299,254 行。DD13:21–93 调 DD01 的原生 Dense 输入，三颗权重逐核，固定真实 UUID，按整窗行数平衡，三颗相同分配。动作严格 S0/D/R/O 原序，单动作行 0，所有六路原生 60 帧，逐动作核物理对象。原 r4 第493行只存30帧，改从第245行取得全长，不改模型。|28.009 卡时，理想双卡14.004小时。须补获签启动器、实际导入闭包、授权源、写端、互斥、失败隔离和分片验收。如要求唯一物理卡，按一卡上限排程，盘仍可分。[C024][C018][C020][C013][C006][C025][C026]|
|B2 单独训练侧|同一 DD13:37–65 模型、配置和单行动作，三颗各36,854 训练 SDC。DD13:94–123 分离无未来推理及训练域校正，绑定 DD05:25–34、DD10:58 起的无未来输入。100根身份逐项对齐，raw20 朝向下首选减训练未来，仅 selected 且速度≥0.5，线性九切点、右插、十层逐时逐坐标中位数，层少于5、非有限、错对齐即停。核 DD06:13–22、48–59 与 DD07 独算，E10 另列。|0.389 卡时。须钉最终训练输入版本、独立核验、同环境签署及隔离权限，训练表不占位、不与评估未来混用。[C027][C028][C029][C030][C031][C013][C007][C025]|
|B3 完整回读及受限转运|DD14 独立展开物理序和进出对象，全长有限、概率和、首大、精确 EOF、逐窗流及签收。另获导出许可后每模态只取前480字节，保留小端连续序号、首选和六分，2933 B/行，每颗9,676,711,982 B，接收端独立按窗验。|旧转运核验 0.841 小时，加新源全长复核及通道等待。先签原库绑定，再签导出接收，失败隔离，不自动补传。[C012][C014][C025][C026]|
|B4 到货与读者|独签 A1–A5、S0、F0 两视图及读者绑定，重核原九排除、先验 3247 有替换、2611 无替换、5折，不把旧摘要嫁接到新源。|CPU 未测，先收 B3。[C032][C033][C025]|
|B5 验收和主源裁定|S6 最终读者、独立复算、实测 K6、故障及源差异齐后再提切源。保留旧源及负例，禁止按结果选源。|费用按下段。正式读取、真值、切源、噪声另案。171.10、298.30 是后续嵌套量，不累计申请。[C025][C034][C001]|

DD25 本机静态核三份权重、r4、窗口摘要常量、动作程序、两个 UUID 及格式算术，未导入候选或使用真实数据。site 为待接的真实服务接口，未实现实际落盘和传输。J90:1–末的证据投影须读每个原生产进程头尾及装载后记录，绑定出生身份、设备、驱动、解释器、Torch/CUDA/cuDNN、扩展库、模型及适配器、FP32、highest、禁 TF32 与 autocast、确定性实际配置、单行、时间和退出；双卡须按比较臂分开出证。未核条件不发令。[C021][C013][C014][C035][C009][C008]

**动态更新取代前述容量快照用于排程**　01:43:12，SS60:15–16 两盘仅余 63.681、59.748 GB，扣两份 30 GB、主账和训练记录仅余约 5.461 GB，较小盘均分后仅余约 0.82 GB，已容不下上述每盘额外 1 GB 算例。可按实测整窗向大盘倾斜，不把合计容量当作逐盘通过。[C036][C037][C021][C013]

118 原子集 01:43 为 63/288，t63–66 各已起。按 SS60:23–34 最后四个完成时刻分别减前四或前八、平均后折算每四片 39.13–39.24 分，余 225 片，从 01:38:54 估 12/17 14:20–14:26，另加尾片波动和回读。[C036][C037][C038] 按 DD17:58–60、88–91 核两路退出、288、三次回读与 FINISHED，原链没有 B 自动接续。重新点盘后才取释放、签署、最终绑定的最晚点。接入仍预留 1–2 人日。B1+B2 28.3975 卡时，双卡顺接转运最理想 15.234 小时，若 12/17 14:26 即可开始则 12/18 05:40 左右只到转运代理，新增 I/O 和验收未计。[C016][C039][C038][C040][C026][C001]

## NDPNet　新反例与旧账的区别 [C041][C042]

台北 01:25:35 第 9475 号回执，主机慢约 204 秒。按 SS34:18–57、68–74 的原 SHARD_CHECK 逐片核编号连续与成功退出，取截断前的完整统计字段。DD20 核对 s01 与 #9471 所取 job_N2_06.log:11–12 和 #9475:75 的告警一致。下表只涵盖 06 已回片，同窗可跨产品，不能相加。[C043][C044][C045][C046][C047][C048][C041]

|产品|片、窗、动作|最大单坐标差 30/60 帧 mm|全长超0.1／1 mm 行|首选变化 行／失败窗|
|---|---|---|---|---|
|N1|40，4868，2495748|0.02288650 / 0.11406172|6 / 0|0 / 0 [C041]|
|N2|7，752，452016|0.04964265 / 0.36786635|44 / 0|1 / 1 [C041]|
|其中 N2 s01|1，88，63116|0.03763116 / 0.35707942|28 / 0|1 / 1 [C043][C045][C041]|

连续同编号轨迹很近也可能改变首选，不能把同编号坐标最大差当作首选轨迹跳幅。s01 的分数最大差约 5.99×10⁻⁶，但未见该行动作的间隔和误差，不能归因于具体算子，也不能由一次换首推导 S 出手、收益或标签结论。比原两窗653行动作多了一项离散反例。[C049][C041][C043][C042]

- DD16:63–66 的 bitwise_equal 是全长坐标、分数与首选同时算术相等的行数。两个产品已回各片该项均为0，不是单独的原始字节验证。非零差已足以否定 N2 全等，V 不通过。日志名 GATE_R_HIT 不改变 N2 适用 V、N1 适用 R。保留原判据，#9/#10 及 T3、T4 仍停。[C049][C041][C042][C050]
- 键、身份、值失败数在已回片均零。未证主账错误，若另见错键才沿 K3b 查作用域。原账保留，T1 和主联合不等噪声。唯一直接阻塞是三颗旧进程环境无法达到 CL1278 签字要求，现有来源无合规正式主读路径。无事前 E8 后备，不拆读，不从复放倒填。[C009][C010][C050][C051][C052][C041]
- W4 的 S0 与 W2 的 S0+R 仅为依赖测算，三颗分别约0.282、144.45 卡时。整站至少 3×3,299,254 含 D/O，06、07、08 各 46.725、55.641、56.369，合计158.735，严格压力 414.68–547.44，未计全量验收。W3、训练 E10 若保留另需同构建训练侧，三颗前向代理 1.062 卡时。重建代价高，当前不送签。[C051][C026][C010][C001]

**继续可做的独立工作**　沿 J75、J64、J78 将实际读取和独算锁到同一 S5 身份、两视图、原评分序和全量支持。训练折、内层排除、N6 方向、S 数值首大、供体抽取与联合分母逐项对，实际准入还缺环境、故障实证和 K6。按 J63:2–8 分站点核16格，恢复、打断、归零不能互相代替。19 零档、24 植入、57 打断、7 其他共最多107组，短版59组只覆盖指定三抽，归零仍未证。各模型用本模型实测 t 计 107t 或 59t，另计故障。保留约2人日零卡准备，不重送已批计时，不执行新计时或正式主读。[C053][C054][C055][C034][C056][C057][C001]

**原有接续**　CL1265 的旧等待器已退，原 06 N1 和 N2 各一进程，DD15:7、200–202 记录超线后可继续计算，键、身份、值或控制错即停新片。核原 JOB_END、逐片与总回执再收货。[C058][C042][C059][C060][C061][C062][C045][C038][C040] 按近六片／四片／末片并发耗时，从当前片启动计，N1 约12/16 12:32／14:28／20:58，N2 约12/18 06:31／08:29／18:54。s07 本次已经长于近四片均值，尾时不保证，另计总核。[C058][C042][C059][C060][C061][C062][C045][C038][C040]

**纠正范围**　台北 01:44:04，第9483号启动记录 L5 对上 CL1185 的 02 版，DD30:32–36 顺序确为 06、07、08。CL1180:23、CL1185:20–28、CL1187:77、CL1249A:11 明定原 N1 三颗，CL1265:8、11–13 仅替代等待与串接。DD15:103–109、184–198 是把未完片依次入队，若条件允许会接 07，不以 06 总核通过作为后颗取片的前置。N2 仅 06，未准其他 N2 或正幅。两条 L6、9 的 JOB_END 属于更早前置，不能算本项退出。维持原作业，不重复起、不转机。[C063][C064][C065][C066][C067][C068][C069][C070][C071][C059][C058][C042]

台北 01:43:09，243 仍为 40、7 片，外部进程同卡。N2 s07 从主机 23:27:46 到 01:39:46 已 132 分钟，若剩余 40 片仍按最近四片均速，单从此时还需至少按约 55.57 小时预算，推至 12/18 09:17 及以后，若每片均为 132 分钟则约 12/19 17:43，均另加本片剩余。N1 同资源按近六或四片外推，后两颗 96 片还约 134.8–158.1 小时，非 06 后整卡可用。仅排程情景。[C072][C073][C074][C075][C063][C059]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

AA00 [C001]　H91 [C002]　H92 [C003]　AA05 [C004]　DD19 [C005]　D20 [C006]　D32 [C007]　D46 [C008]　N25 [C009]　D03 [C010]　DD04 [C011]　DD12 [C012]　DD13 [C013]　DD14 [C014]　DD26 [C015]　SS32 [C016]　SS33 [C017]　DD02 [C018]　WW45 [C019]　DD09 [C020]　DD25 [C021]　D48 [C022]　SS24 [C023]　DD01 [C024]　J60 [C025]　J70 [C026]　DD05 [C027]　DD06 [C028]　DD07 [C029]　DD10 [C030]　DD11 [C031]　N09 [C032]　J03 [C033]　J63 [C034]　J90 [C035]　SS60 [C036]　SS61 [C037]　DD22 [C038]　DD17 [C039]　DD23 [C040]　DD21 [C041]　WW44 [C042]　SS04 [C043]　SS05 [C044]　SS34 [C045]　SS35 [C046]　SS36 [C047]　DD20 [C048]　DD16 [C049]　N05 [C050]　J62 [C051]　J67 [C052]　J64 [C053]　J75 [C054]　J78 [C055]　J73 [C056]　V01 [C057]　WW43 [C058]　DD15 [C059]　DD18 [C060]　DD24 [C061]　SS29 [C062]　DD30 [C063]　DD31 [C064]　DD32 [C065]　DD33 [C066]　DD35 [C067]　DD36 [C068]　SS62 [C069]　SS63 [C070]　SS64 [C071]　SS57 [C072]　SS58 [C073]　SS59 [C074]　DD34 [C075]

```claims
C001 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1304_keyan10_execution\REGISTER_CL1304.tsv | f7d6950ccdedc9b3584db2d0e480900b40c46009444c94921f68a35daa687795
C005 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C006 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C007 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C008 | sha | T5\cl1297_dense118_decision\ENV_CL1297_r2.tsv | fb237d61f0028e586bf5077305364e3cb7bf51cb36a776bf3e5a324316787f66
C009 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C010 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C011 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C012 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C013 | sha | T5\cl1304_keyan10_execution\womd\dense_b.py | 4648dd4ef1f5a3722c50d53b3c4217700f2848b72204ee89cced949705f06c18
C014 | sha | T5\cl1304_keyan10_execution\womd\dense_verify.py | b6c7b65f4d56ac379474bdcfda10f301d8528adf7319cf3c09fa92b6b8c86da4
C015 | sha | T5\cl1304_keyan10_execution\womd\STORAGE.tsv | 23657395e1e131083b1aaee4a24aa796256bc58192b6daae05da8ddb3d5bf539
C016 | sha | T5\cl1304_keyan10_execution\work\obs118later.txt | bc9bcde02a561b985cd6cf89cd2529ba8f755ab9f66ed2e38a8d1e7af722473e
C017 | sha | T5\cl1304_keyan10_execution\work\check118later.sh | db5f46396fb8802f56e1dc1d2ca338c065a6d84644cde902e70de2c78d90d2cf
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C019 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C020 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\entry\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C021 | sha | T5\cl1304_keyan10_execution\work\dense4.py | d34391805d100d86453d8768e9252005b4967d1a8c19c017c622980c581a8468
C022 | sha | T5\cl1297_dense118_decision\COST_CL1297_r2.tsv | a72cc719917bf9caaccf14626469e42024bd85f785297fa1d492a7be637461b7
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9473_10.4.42.241\stdout.txt | 4054214c06a8a8e1909f5e5fac4110ba6e7b1633fedf6af78a66c544d942e635
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C025 | sha | T5\cl1303_keyan10_mainlines\womd\PLAN_B.tsv | 30689e70a0dda53d0fea4ab6f49f94096750106f9b67282eea43f93e1636782c
C026 | sha | T5\cl1303_keyan10_mainlines\womd\COST.tsv | 9d590f39165f46efcf1d13d00db861db62e7da9b9ca7dac5ae46a4146892da59
C027 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\build_table.py | 82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2
C029 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\recompute_table.py | 5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097
C030 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C031 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ctrain_lib.py | 652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129
C032 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C033 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C034 | sha | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 4010f56f35d034af498c3b7fab72db8f89aaed072af8c8e5fac7bd99a0d596d9
C035 | sha | T5\cl1303_keyan10_mainlines\womd\preflight.py | 4ff4ef06af998fcfa4197a35068f155041cf463b098738b35669069500c1d626
C036 | sha | T5\cl1304_keyan10_execution\work\obs118end.txt | 2a11c46b2dbdd22000c75d073305677ba2d46cd9e010e671f337a8b60782575b
C037 | sha | T5\cl1304_keyan10_execution\work\check118end.sh | db5f46396fb8802f56e1dc1d2ca338c065a6d84644cde902e70de2c78d90d2cf
C038 | sha | T5\cl1304_keyan10_execution\work\eta4.py | 326045a336b346642d81e7abfe60b1f47b1ef200cbb9b11451efb222bc0f9691
C039 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C040 | sha | T5\cl1304_keyan10_execution\work\early.tsv | 657da95b5671d9bf19c5f81ee6127c58323e30bdf6a137846d23326953bf2c31
C041 | sha | T5\cl1304_keyan10_execution\womd\NDP_0125.tsv | 92f5747cd5d0aae2955e69f2b82f0c86f7f0e1472390665292f76bd8daf6f870
C042 | sha | T5\cl1265_ndpnet06_243_zero_parallel\GATE_CL1265A_243_START_AND_HOLD.md | 4d44ecfdba8db06ba19c24a824892e0d2280757f3e16e2ae99cdaf41f85d843e
C043 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9471_10.4.42.243\stdout.txt | 15a4662108a6a2dd781b1bc747921230744c2e5d718eb7b63c7764ca266484dd
C044 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9471_10.4.42.243\request.txt | bcbf28d7c376763700a3208382d9ff5adf8c5bebd557c7a739c143ffdc677dd4
C045 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9475_10.4.42.243\stdout.txt | 55c82081d20b7ab66e87e93390681cfa92c4306fe150c7db6cbc3cb1ec09bb27
C046 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9475_10.4.42.243\request.txt | fff543ebe37f2632ec61476f3cc0c166b564933f95ea1ec3b7ed5ed472c31bf1
C047 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9475_10.4.42.243\meta.json | 2c1bf02fa7ffbea246b60f1aac6e4576c47968edbe6b805f7bb6ca824eb1e957
C048 | sha | T5\cl1304_keyan10_execution\work\ndp4.py | 68f9eb685811e06615d9f3860d33ad212a3d78d8d0dcec408d709ce902dd7dc3
C049 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C050 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C051 | sha | T5\cl1303_keyan10_mainlines\womd\NDP.tsv | 42e919dca085732ec1273ab76e5d40a5150ca54a36a7c4e60574ea0c24af99e0
C052 | sha | T5\cl1303_keyan10_mainlines\womd\REPORT_NDP.md | 3d9cb2d63f25fcc07d128550172fe69c8f96362dca8445ad7d79e86536ab7fb7
C053 | sha | T5\cl1303_keyan10_mainlines\womd\independent.py | bd861b52f2688d01e3a152749c9c51a2fbd74a1107e90b9ebe6e5e7e92e31021
C054 | sha | T5\cl1303_keyan10_mainlines\womd\main_candidate_r3.py | 9e39b61d79163a0b0c9dc9a4cfac86e17099e2d90abc91ea18d9f14731068c2c
C055 | sha | T5\cl1303_keyan10_mainlines\womd\ORACLE.tsv | 3df18318d1bc991e13e84632b10719dc712527b90010e5e191d4da6e6bdd0e55
C056 | sha | T5\cl1303_keyan10_mainlines\womd\adapter_r3.py | f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58
C057 | sha | T5\cl1276_k6_physical\SIGN_CL1261_K6_METHODS_SEPARATE_r3.md | 272e1dba3612c8a68a625a6c0f1a6516fd1f450ffae280c082a4815ff0d41081
C058 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C059 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C060 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\guard.py | ddec0659860237bc4dbd524757d50971f58f615d4be2f503989db99c92d58a18
C061 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C062 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9474_10.4.42.243\stdout.txt | b147ccf0ce71c70aefecb49ae082fdca67d5ac1a6f8f6cfd5ffeae2cd0f4ef5d
C063 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C064 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md | 2eb0dfa94d14e238ab708921ce382a5f2214094a434a450436d8db27daa3bde6
C065 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C066 | sha | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 375cdb490de0605ec562b301a8c2229af6c2af819d82fe7882dd98ac45a6b688
C067 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C068 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C069 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9483_10.4.42.243\stdout.txt | ca6fcfbe349fd1f356d7c9260ad41c95361e677588dca36e3db7c198a4c5c437
C070 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9483_10.4.42.243\request.txt | 7ec86efec5eeb4b859d630ec6154ce50e11200b21c6959c1ed4055c7b13bd753
C071 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9483_10.4.42.243\meta.json | 7642bb56a0956617902ec25a5c637f67f4a8c8c27bb09a8bd49c226fc4493677
C072 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9482_10.4.42.243\stdout.txt | 28c9ab633134f2d0d77bd495ea578c384d16c42491eafdecb403672b01bc4d95
C073 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9482_10.4.42.243\request.txt | cd27ef4f2540cad1722318c3bd3699825961d6d588ba8262670116027a12f519
C074 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9482_10.4.42.243\meta.json | 3d71e00ceff6973b29c2c7b9e1815963027f7aa854cb4eaa599658b55d89feb3
C075 | sha | T5\cl1304_keyan10_execution\work\ETA.tsv | 54a2a75c8d21e72f7706f5d9647fe7e7671990d40ba3a99234c7526c50358468
```
