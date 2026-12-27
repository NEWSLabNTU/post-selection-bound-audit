# CL1305 · 现场复核、DenseTNT 生产单元与 142 接合 [C001][C002]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 02:44 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C003][C004][C005]


**最新证据优先**　02:36–02:38 台北的内存与两盘变化，撤下早期“两盘可以放下”和“已知部分可装入”的工作假设。241 当前低于 AutoBot 已知情景，118 沿每盘留 30 GB 的规划连裸主账也放不下。盘留量是工程选择，不能把它定成科学门。没有预约、清盘、迁移、暂停或启动动作。[C006][C007][C008][C009][C002]

SUPERSEDED-OK DISK.tsv 仅复算 02:02 和 02:11 两种历史预算，现行容量采用 DISK_0236.tsv。[C010][C008]

SUPERSEDED-OK obs118.txt 只为复核 02:11 观测与逐盘恶化，不用作当前容量，02:36 新证为 obs118end.txt。[C011][C006]

## 六机 · 2026 年 12 月 16 日台北 [C012][C013]

只读命令和时刻见 OBS 与下列代号的 request 或 check 脚本全文。权限按原令的 nvidia-smi、ps、df、free、ls 和获准进度记录。原日志留本机。以 PC 采集时刻记，243 主机慢约 203 秒，139 主机时钟亦与 PC 不同。时钟差只用于计算进度，不修改原记录。[C014][C012][C015][C016][C017]

|机位|现场事实|预计与交接|
|---|---|---|
|241|02:36 原 06 的 F 全量回读与退出 0 已见；GPU0 的 PID 3892119 和 2004004 同在，GPU1 另有 2728161。02:38:39 见 C 正式第 650 窗、396,685 动作，651 个提交标记。|02:37:45 最新正式点，累计 17.149 与末 50 窗 7.341 动作每秒，余 2,754,101 代入，12/17 23:14 或 12/20 10:50 计算结束，接收核对另约 1.5–3 人时及回读。未释放。[C018][C019][C015][C020][C021][C007][C022][C023][C013][C024][C025][C026]|
|142|02:36:12，GPU1 上 2751054，07 a0001 在第 6 轮 batch 8178，检查点 005 的 13,790 是累计优化步，每轮 2,758。GPU0 7g.40gb 分区未见计算 PID。|上一轮与近四轮每轮约 10,419、10,534 秒，从第六轮起剩 35 轮减本轮已耗，约 12/20 05:53–07:00 自然结束。07 优先。分区只是 WF-T 候选，实测与审批未有。[C027][C028][C029][C030][C031][C032][C033][C013]|
|118|02:36:11，双卡 PID 1220481、1222528、1174844、1196713。原子集已 68/288，t68–71 已起。|近四和八片按四路均摊 40.50、40.34 分钟一组，末点 02:25:14 加余 55 组约 12/17 15:24–15:33。核两路退出、合计、三次回读和 FINISHED。无自动 B。[C006][C034][C035][C013]|
|243|02:36:21 PC，N1 的 2505951、N2 的 3253872。已完成 40/48、8/48，在 s40、s08。|N1 06 后原队列接 07 和 08，N2 并行只准 06。按末六片、四片、末片，N1 06 约 12/16 12:32、14:28、20:58，N2 约 12/18 15:32、12/19 03:06、12/20 14:13，非整队承诺。[C036][C037][C016][C038][C039][C040][C041][C013]|
|139|02:36:10 开始，未见计算 PID。|只说明采样时状态，保留 07、08 原机复验可能，不占用。[C017][C042][C043]|
|133|02:36:10 开始，PID 456504、456506、456505，未越权认领。|无可用结束时间。旧源保留，不由当前安装倒推原进程。[C044][C045][C046][C047]|

N1 06 已回 4,868 窗、2,495,748 动作，前 30 帧和全长单分量峰值 0.0228865、0.1140617 mm，首选变化 0。N2 06 已回 889 窗、522,223 动作，峰值 0.0496426、0.3678663 mm，全长超 0.1 mm 共 48 行，超 1 mm 为 0，首选变化沿原 s01 一行。计数依据 SHARD_CHECK 连号及退出成功字段，未读分片。两者只收进度，均未收全量终态。[C048][C049][C050][C036][C051]

**AutoBot 内存更新**　02:11:19 可用 91.754 GB，02:36:24 仅 80.814，02:38:39 为 76.656。相对已知 77.469 低 0.813 GB，相对补细项 77.954 低 1.298 GB，仍未算进程。早期算例只供敏感性，三颗 CPU 先行方案本次不能宣称可装。中速与慢速单卡估算各自从全部条件具备之时开始。即使忽略验收与独立端等待，按累计到卡情景加 30.38–30.48 小时约 12/19 05:37–05:43，末 50 窗到卡加 56.88 小时约 12/22 19:43；不是排定日期。[C052][C018][C007][C009][C053][C013]

## DenseTNT 单环境 B 候选 [C054][C055][C056][C057][C010][C058]

CL1205 继续。保留原 133，历史同次有效精度和构建缺证，训练单改约 0.389 卡时不能修主账。已同意的是 5,845 B 格式送验。B1、B2、B3、读者与切源仍须独立审批。若继续等待，论文暂缺该模型。若后续实施 B，需同一实际构建、环境全证，重新验收并保留旧证，不可凭新结果择源。[C046][C047][C059][C060][C005]

1. **B1 原生主账**　118 两个原 UUID，三颗各 5,858 窗、3,299,254 行，B1 逐窗、卡和源索引重建。保持原始 S0、D、R、O 单行，帧 21–80 全长与六路原分，4 B 序号、1 B 首选、5,760 B 坐标、48 B 分数、32 B 物理身份。独立检查点和进程证据覆盖启动、加载后、实际调用、退出，原 J90 还须从同次记录逐进程导出。约 28.009 卡时。[C054][C055][C061][C062][C060]
2. **两层分配**　B1 保留 GPU 动作均衡。storage 第 14–67 行另按两盘可用量与已授权余配额较小者扣保留、训练、中间件、目录和块对齐，以同一整窗三颗为单位按等长窗分组、二进制拆分及位集子集和求可达区间，逆推每窗落盘，在实际块上再核。独占新件与目录同步、独立复开、两卡回执按原序重建清单，封前失败原件隔离。尚未拿到真实额度、块或分片，不声称已找到整窗分配。[C057][C054][C063]
3. **B2 独立训练**　100 根各颗 36,854 SDC。训练推理端经 DD05、DD10 剥未来入口，授权校正端对独立键，按 raw20 朝向变换首选，selected 且速度≥0.5，九切点、同值入高层，十层逐时逐坐标中位数，每层≥5。train_check 独立重做旋转、线性分位、分层和中位数。运行记录、实测环境、原源核签、隔离与容差仍缺。该段约 0.389 卡时，不能用占位表。[C054][C058][C064][C065][C066][C067][C068]
4. **B3 原序回读及转运**　独立按共享动作规则重列键及换出换入对象，核序号、概率、首大、全长、窗界、EOF 和摘要。仅另签后按每模态前 480 B 提取 30 帧，R9 每行 2,933 B，每颗 9,676,711,982 B。建议保留 118 原全长源，获准后直接交 241 单独接收，不在 118 常驻三套 R9。接收端再从独立清单核物理顺序、原分和逐窗流，失败不补传。缺两端配额、通道、写端、实际授权、全量回读。[C055][C056][C069][C060]
5. **B4/B5**　核源、适配、原排除及支持、F0 两视图、环境、正控、读者和独算，切源由负责人裁。实装估 1–2 人日，B1+B2 约 28.40 卡时，双卡加转运约 15.23 小时，未含新 I/O、并发、审批和验收。即使原子集最早 12/17 15:24 便交还，其他条件也全齐，约 12/18 06:38 只到转运代理。[C060][C070][C071][C013][C002]

**逐盘预算与反例**　裸主账 57,852,418,890 B。各盘示例另留临时 0.25、索引等 0.15 GB，以 4 KiB 对齐上界每盘 71,965,530 B。第一盘另配 1.05 GB 训练，覆盖中间 642,254,658 B 量级及历史 116,114,982 B 记录代理，剩量仍待实测。02:02 小盘均分裸件已差约 0.4732 GB，按上述加项第一盘每颗需 1,703,530–1,833,877 行。02:11 变宽。02:36 的两盘仅 63.668 和 45.387 GB，每盘留 30 时裸件差 8.797 GB，加项差 10.791 GB，偏配也无解。即便各留 24，偏配每颗 2,140,955 和 1,158,299 行也仅各余约 0.604 GB，且未证整窗可达。建议等原作业后重核配额、近期增长、峰值和整窗，不擅降保留量或清盘。[C010][C008][C069][C011][C006][C072][C073][C002]

## Wayformer 142 与 MTR nuPlan [C029][C074]

- TREE142_r5 第 3 行已替换为 r5 apply_session，复核原 38 个必需项及额外 run_stage_b_r6，只有这一项换摘要。298 个导入点静态展开，不能当实际装载证明。project_r2 第 122 行额外导入 cl131.native_rows，定位到 fit241 冻结副本，仍须验同构；model 第 61–71 行动态取 train_entry 和实际包，另核 Unitraj、pth、动态库、已签环境。额外入口依赖 packing_gate、gpu_rehearsal_r4、diagnostic_i2_r5，未在这 38 件中，不能把可选程序变成正式入口硬门。[C075][C076][C077][C078][C079][C080][C081][C082][C074][C083]
- convert142 第 41–58 行绑定 243 录制和车日、分片准入，registered_counts 第 9、53、93 行提供城市映射来源。不能从录制名推车辆和日期。parent142 将原选择、城市、两字段的独立来源及逐分片关系核齐，适配器接收规范化清单。未取得实际签名名单及 vehicle/date 的同源授权证明，不能让两份自产 JSON 相互证明。按原历史速度，窗口键、L、元数据逐项对。[C084][C085][C086][C087][C088][C074][C089]
- 真实父端仍缺。候选父接口向原 CPU 入口提供一次核签、三颗首成与独立归档证明、同域暂存描述符。phase 第 60–86、92–154 行核实际 interpreter、CPU、临时域、全部依赖、锁及六段 build→compare→project→06→07→08 的访问和终态，按前序重新核索引、表头、控制件和绑定。套用另签一次，先核销，三颗全齐才暂存，不发布。新头要求 04r5-r1，冲突拒绝。旧开发事实不改。[C089][C074][C083][C029][C090][C091]
- 02:36 /tmp3 可用 1,305.357 GB、182,540,074 个 inode。沿 UU10 第 33 行低压余 109.447 GB，高压差 90.553 GB。待原域实测构建与暂存并存峰值，不能签容量。[C027][C087]
- E-A 模拟 101 窗仅 100 个正 L 满槽及 1 个 L=0 单非目标；每颗 10,952 动作，不能覆盖 L=0 未满槽且至少两个可置换对象的原生同步分支。独立 T5 不放宽。E-B 开发 31 窗双卡每颗每卡 54,354 动作。前者整卡 120 分钟，后者两卡各 15 分钟，合 150 卡分钟、顺排 135 分钟。各自独立专用根、权重、清单、实机资源与退出另签。[C092][C029][C090][C091]
- MTR 07 自然结束优先，无需暂停恢复。若日后获准，训练父 a0001→恢复 a0002；若再为正式前向停，须当时另签，不能复用，后继才可能 a0003。06 的 2,915 开发窗仅是开发，08 保持原停。演练、部署、正式前向与首次套用各自编号；旧正式约 12 小时仅从各项前置齐后算。[C093][C094][C095][C096][C097][C029][C002]

## 现在需要负责人决定的事项 [C014][C005]

建议本轮不签新的用卡、暂停、部署、重建或真实访问。先由原端在原权限内等原收货；放卡后重新核容量和证据。提前挤压空间仍不证明峰值可控，抢卡会改变已经批准的运行安排。其他主线按各自权限独立准备。[C014][C013][C008][C007]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

ZA00 [C001]　ZA01 [C002]　H91 [C003]　H92 [C004]　ZA02 [C005]　YS21 [C006]　YS33 [C007]　NY07 [C008]　AX02 [C009]　DB05 [C010]　YS07 [C011]　NY08 [C012]　NY06 [C013]　AA00 [C014]　YS17 [C015]　YS20 [C016]　YS24 [C017]　YS15 [C018]　YS16 [C019]　YS30 [C020]　YS31 [C021]　YS34 [C022]　YS35 [C023]　I40 [C024]　H21 [C025]　H22 [C026]　YS22 [C027]　YS26 [C028]　UU21 [C029]　SS40 [C030]　SS41 [C031]　WT11 [C032]　NY05 [C033]　YS25 [C034]　DD17 [C035]　YS18 [C036]　YS19 [C037]　DD30 [C038]　DD31 [C039]　WW43 [C040]　DD35 [C041]　YS28 [C042]　MM04 [C043]　YS23 [C044]　YS27 [C045]　N25 [C046]　WW47 [C047]　NY01 [C048]　NY02 [C049]　DD16 [C050]　NY11 [C051]　YS01 [C052]　AX13 [C053]　DB01 [C054]　DB02 [C055]　DB03 [C056]　DB04 [C057]　DB06 [C058]　WW45 [C059]　DD37 [C060]　DD01 [C061]　J90 [C062]　DD13 [C063]　DD05 [C064]　DD06 [C065]　DD07 [C066]　DD10 [C067]　DD11 [C068]　DD26 [C069]　J63 [C070]　J75 [C071]　NU08 [C072]　NY09 [C073]　UU20 [C074]　NU01 [C075]　NU02 [C076]　NU04 [C077]　NU05 [C078]　NU06 [C079]　NU07 [C080]　UU17 [C081]　UU19 [C082]　C12 [C083]　UU12 [C084]　UU14 [C085]　UU13 [C086]　UU10 [C087]　C01 [C088]　NU03 [C089]　F04 [C090]　F05 [C091]　UU01 [C092]　UU08 [C093]　P00 [C094]　R00 [C095]　MM07 [C096]　MM08 [C097]

```claims
C001 | sha | T5\cl1305_keyan10_mainlines\OWNER_CL1305.txt | a910bd8322d5cf8f76add6068de10eceae58ffec0a8049cc1bccdcbc3cf46e6a
C002 | sha | T5\cl1305_keyan10_mainlines\RELAY_CL1305.txt | 8f9be2984f0893599684d29cefb7cc6b88720ab12a543a07832b6c1885d8e29a
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1305_keyan10_mainlines\REGISTER_CL1305.tsv | 3b270bb24f9a0a4386e3b0bbab5e4c359ccddc34f895fbbdb174ab0339080f15
C006 | sha | T5\cl1305_keyan10_mainlines\work\obs118end.txt | b54cdc4d4bcb4234579672ff5dd945c673c61c4a868e2f86b8125497c7055b40
C007 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9489_10.4.42.241\stdout.txt | 12f47e82da7cd10e1b59298591793bd528d7646415827de5f94ff375f3f1064a
C008 | sha | T5\cl1305_keyan10_mainlines\dense\DISK_0236.tsv | 0b3ad1a13039bd00281ee9381f40d53c8756c7e480d9b1d9f326c1f4c0261931
C009 | sha | T5\cl1305_keyan10_mainlines\auto\PEAK.tsv | b8bf6ed3f0323433d40a3113ca04bc03bed554ee26b2cd0a8f7c0f7ffe94c7f1
C010 | sha | T5\cl1305_keyan10_mainlines\dense\DISK.tsv | 04f7a419016f6790a29a0ecfc356eff81d7cf0850a73998ad5e6f19a410b7e37
C011 | sha | T5\cl1305_keyan10_mainlines\work\obs118.txt | 3be1f9aac4840da8de7b8f97408892575355ece429aebfa6cbeff88a9a7bc40d
C012 | sha | T5\cl1305_keyan10_mainlines\site\OBS.tsv | 6665e2de1302291c889dc7c1b6809a7e4bc5acf76a6f8395c75f8195ecbbb99a
C013 | sha | T5\cl1305_keyan10_mainlines\site\ETA_r2.tsv | e0bee1395a266584ebb73b5816d3744eeb1011e2f7cbd6533987eddd4322505b
C014 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9486_10.4.42.241\meta.json | 6c8e865bb96e2752e6e2343ad253b2f9bef2b6acca623a6891dd826d6ed5350d
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9487_10.4.42.243\meta.json | af62d265abe53a8e4b0cb82cbd6c95c670e7aed872e3f506afd8e9cee466e629
C017 | sha | T5\cl1305_keyan10_mainlines\work\obs139end.txt | dedf6eab1281f7bb4ef238ecbedb7b3ab7c17f8543e90e269b42053a6a207c7f
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9486_10.4.42.241\stdout.txt | 2bf8734b3dc0f88fb39a520edb6c0fa1e5ec35982260e2ca785d57320ee213dd
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9486_10.4.42.241\request.txt | a6ab77bbb8b4a08840f597d220cf5e7179d385698b6ff96da9fb91735e7b03db
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9488_10.4.42.241\stdout.txt | b73983bc1ac81f54a5e6450e8cccbe06095673548472f0fb30815e2f4a4772f9
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9488_10.4.42.241\request.txt | 1f1b61a6480d232cea75d778c50a0b9710322126626c89aaa1f6bbfab9109347
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9489_10.4.42.241\request.txt | 1f1b61a6480d232cea75d778c50a0b9710322126626c89aaa1f6bbfab9109347
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9489_10.4.42.241\meta.json | c7a9fe3f1538323b7a54b013ec1b9a55010fdf88b41c684f46f4f90a0386c2b2
C024 | sha | T5\cl1303_keyan10_mainlines\mtr\ACCEPT.tsv | f40eecdccc30ced8645b511c6bcf839a86d412a3e1d3cb8d8e8288592a509802
C025 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C026 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C027 | sha | T5\cl1305_keyan10_mainlines\work\obs142end.txt | b96cad32cad97e23863074cb89f1195397e6778ee69141a0a7c125cbbdb43329
C028 | sha | T5\cl1305_keyan10_mainlines\work\check142end.sh | e865ea898130bfe54c32c0c338009697855d051e10cf197fbf637a28becad72e
C029 | sha | T5\cl1304_keyan10_execution\wayformer\NUPLAN_CL1304.md | 2cb026df2e2d4feb53e8b1f7242c0403d7592a91f439eb73a5ea80d0d2d67e96
C030 | sha | T5\cl1304_keyan10_execution\work\obs142status.txt | a42aed97de028fa47424c32914baa0b1d4670807e8b7029f233c6a28595b607e
C031 | sha | T5\cl1304_keyan10_execution\work\check142status.sh | e865ea898130bfe54c32c0c338009697855d051e10cf197fbf637a28becad72e
C032 | sha | T5\cl1305_keyan10_mainlines\wayformer\FIRST_CL1305.md | 42820f28bcaa61d96569319788de1712b17685f0fed7538d3dd075b12bdfef95
C033 | sha | T5\cl1305_keyan10_mainlines\work\eta5r2.py | 644b49ccf5e2b52386e14f5b0306549d9c2505f88278cff99eb032e127f32845
C034 | sha | T5\cl1305_keyan10_mainlines\work\check118end.sh | db5f46396fb8802f56e1dc1d2ca338c065a6d84644cde902e70de2c78d90d2cf
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C036 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9487_10.4.42.243\stdout.txt | 23b4194ce0059b3d42bbc17aea440dfb3233d70ffc225cd23859b395c7a8504d
C037 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9487_10.4.42.243\request.txt | fff543ebe37f2632ec61476f3cc0c166b564933f95ea1ec3b7ed5ed472c31bf1
C038 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C039 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md | 2eb0dfa94d14e238ab708921ce382a5f2214094a434a450436d8db27daa3bde6
C040 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C041 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C042 | sha | T5\cl1305_keyan10_mainlines\work\check139end.sh | 06512c8305a8592b75c11da4c01bd84b2a59021f75ffdcd308713b78c1ce1ad5
C043 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C044 | sha | T5\cl1305_keyan10_mainlines\work\obs133end.txt | 52f53d3107624f77f3cd57e540a1eca1cc06c0063db50d427c431b7ddb2d981c
C045 | sha | T5\cl1305_keyan10_mainlines\work\check133end.sh | 06512c8305a8592b75c11da4c01bd84b2a59021f75ffdcd308713b78c1ce1ad5
C046 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C047 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C048 | sha | T5\cl1305_keyan10_mainlines\work\count5.py | 423b592d07e260b1369cfd4955890f86a11506e25cc9f5846fad129ea0e05db9
C049 | sha | T5\cl1305_keyan10_mainlines\site\NDP_0236.tsv | 04890264fc2ab44c2cf0f9e9673b50928e38e17103c4df6998d35990973ff5e3
C050 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C051 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C052 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9484_10.4.42.241\stdout.txt | f8087aead4f811bed423625f940a13f868536592490d0063ca9551d881b32cde
C053 | sha | T5\cl1305_keyan10_mainlines\auto\PAIR_CL1305.md | facb5a63efec9e6271f2bac3f7a5961d444c1f23669f7433bdb870cb609ab285
C054 | sha | T5\cl1305_keyan10_mainlines\dense\b12.py | 4e8128e7fc3b766f7799034fb242b30063876b91698fd7044d38b333961be842
C055 | sha | T5\cl1305_keyan10_mainlines\dense\b3.py | 35ade6c2008c88757488135f0062055634e5f333b8cf64ca95ed048482d3af8a
C056 | sha | T5\cl1305_keyan10_mainlines\dense\receive.py | 463dcfb10cdf59162536195204aa6fad94d9661271e50743a1f0a42377fe2d93
C057 | sha | T5\cl1305_keyan10_mainlines\dense\storage.py | 41fdc4703b28f7f06748ad0a5c1d0f37f6b162eafb40246f0ffb9bc977af2155
C058 | sha | T5\cl1305_keyan10_mainlines\dense\train_check.py | 4d4a325a2ec15aa8ff21395548fa5f1d1a786b5a9cf8ae8ad8590e438007b9d5
C059 | sha | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c
C060 | sha | T5\cl1304_keyan10_execution\womd\DENSE_NDP_CL1304_r2.md | 16233d7fc69a584d7904464e177ee46e43c404ce8a38bc97fda5d555a68a1ffe
C061 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C062 | sha | T5\cl1303_keyan10_mainlines\womd\preflight.py | 4ff4ef06af998fcfa4197a35068f155041cf463b098738b35669069500c1d626
C063 | sha | T5\cl1304_keyan10_execution\womd\dense_b.py | 4648dd4ef1f5a3722c50d53b3c4217700f2848b72204ee89cced949705f06c18
C064 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\forward_train.py | 87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810
C065 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\build_table.py | 82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2
C066 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\recompute_table.py | 5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097
C067 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_06\dense_input.py | 96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11
C068 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\ctrain_lib.py | 652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129
C069 | sha | T5\cl1304_keyan10_execution\womd\STORAGE.tsv | 23657395e1e131083b1aaee4a24aa796256bc58192b6daae05da8ddb3d5bf539
C070 | sha | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 4010f56f35d034af498c3b7fab72db8f89aaed072af8c8e5fac7bd99a0d596d9
C071 | sha | T5\cl1303_keyan10_mainlines\womd\main_candidate_r3.py | 9e39b61d79163a0b0c9dc9a4cfac86e17099e2d90abc91ea18d9f14731068c2c
C072 | sha | T5\cl1305_keyan10_mainlines\work\plan5.py | bb8533fe133cbc10b7338fd9e6478f5bacfaabae0b7f1b164f2aadbb903f2ea2
C073 | sha | T5\cl1305_keyan10_mainlines\work\late5.py | 8c8a6a2963d9ebe781495d70f8efa2518ba9940312a900ef20bbd9978dd55af4
C074 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C075 | sha | T5\cl1305_keyan10_mainlines\wf142\TREE142_r5.tsv | 38578aaa62d80ece96670e5478cbebb03bc4c87bd04ddd14013044aebcf9c83e
C076 | sha | T5\cl1305_keyan10_mainlines\wf142\IMPORTS.tsv | 686eec7b23be7db5c65c6f1a053ff565f0e4de9ba99b7ce3582daaf3835ca9e9
C077 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C078 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C079 | sha | T5\cl788_wayformer_ledger_stage_b\code\project_r2.py | a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07
C080 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\run_stage_b_r6.py | e28d62395e0fa0dde770c3ed5d44fa35e03138eb6b4d11ff9eada5dcac00de02
C081 | sha | T5\cl1304_keyan10_execution\wayformer\TREE142.tsv | 8c3df7f7522ed8f9f746844e229f7535485366e0e47e78dce58f17babeaf2448
C082 | sha | T5\cl1304_keyan10_execution\wayformer\METADATA.diff | 18835b8966cdb766c19cbea407bc24fcc291772b97649a24f0f24d6048022147
C083 | sha | T5\cl1303_keyan10_mainlines\wf142\phase.py | 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
C084 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\convert142.py | 3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897
C085 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\registered_counts.py | c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9
C086 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\eligibility_v1_0_1.py | 0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945
C087 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C088 | sha | T5\cl1303_keyan10_mainlines\wf142\speed.py | 3976bbd4228b538e8db5454ed7339604b8fc657cc52a0797cf3944c649198cac
C089 | sha | T5\cl1305_keyan10_mainlines\wf142\parent142.py | 66aec8bfc090b711a8617eb1e0379fdd30e27dbc43a87f29114e680dc47cb5ef
C090 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C091 | sha | T5\cl805_wayformer_amendment_04\SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md | 80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b
C092 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
C093 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C094 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_PAUSE.md | b734bb71e7025b3d5b179ec40f2e9cbbf717a7adb5993177fcc3bcbc1463139c
C095 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
C096 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_FORMAL_S06_END_20261212.md | c1005f967f5b507b91925f4e8cfa5398724e9fe0c405796f8a5c971c91ff9f50
C097 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | fb3b310705df54e5a37a14d33c94503686f69e2981226518f9507cfcecf2b368
```
