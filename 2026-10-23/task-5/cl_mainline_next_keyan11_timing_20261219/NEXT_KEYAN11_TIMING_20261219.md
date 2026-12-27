# 给科研（11）｜第三个模型正式出数与服务器接续

Tier 3 - 错用一次性读取或发令会损害审计证据。保留原号与原记录，异常只暂停受影响步骤。
Action: none
Kind: supplement

**本轮目标是尽早拿到第三个模型可写进正文的正式数字。** DenseTNT 和 MTR WOMD 并行，谁先具备条件就先送主读，获准后立即执行并交付。争取 12 月 23 日，12 月 23–25 日是工作估计。AutoBot 多对象留出同步推进，旧表补算不挡任何主线。以下接续 CL1329，收到后以更新的原始终态覆盖旧估算。[C01] 39–44 [C03] 198–229 [C05] 5–11

## 一　收到后同时推进这三件事

1. **先查原号，再按实际状态接续。** 通过已有只读入口核 241 的 K6 a02、MTR 06 与 139 的 MTR 07。已有终态直接收货。连接失败只记最后核实时间和未知项，其他工作照常进行。[C01] 39–41 [C06] 19–22、27
2. **立即选 E 做独立差异复核，同时备齐 DenseTNT T1 和 MTR 正式主读。** 不等 B 计时、不等 241 放卡、不等 07 结束。把可以提前完成的工作从服务器等待时间里移走。[C01] 21–35 [C09] 111–117、158–160
3. **把原端承接一次落实。** 沿现有授权和可用通道，直接用下表对接。若 Claude Code 确实无法到达某原端，收到指令即把缺的行合并交我一次转达，不等整轮结束。已确认的事项不再询问。[C03] 137、175、187、212–222 [C37] 1–4

| 原端 | 请一次确认或完成 |
|---|---|
| 科研（10） | 请确认能否继续在 241 独立受理 HP07-a01、逐项预记和对账，是否备齐调用对象，条件到达后多久可以接手。无法承接请直接指出原因。[C19] 1–4 [C20] 52–87 |
| MTR WOMD 原执行端 | 请同时确认 241 训练校正的无卡准备、最早完整预测时段，以及 139 上谁在 07 终态后接收事件、回送四份材料并核实 08 真正启动。若两机操作人不同，明确各自承接人。[C22] 13–19 [C23] 7–12 [C26] 7–9 |
| 原 CL298 | 请按已批范围直接在 241 原域一次完成文末旧表补算。若已受理或执行，只回原号状态及结果，不再发令。[C05] 7 [C09] 168–175 |

## 二　DenseTNT WOMD｜选 E，停止把继续优化当作开工条件

**选定 118 的 E_full_01 对应实现进入差异复核，D 仅作备选。** 118 的 E 合成零档计算为 1116.82 秒 [C41]，沿用旧初始化折算预算为 43.59 小时 [C42]。合成三颗共用一库，停表早于正式回执写入。该结果供排程，241 的正式耗时与实际峰值仍以原端实收为准。[C01] 23–35 [C16] 268–279 [C39] 1–6

- **只审实际变化。** 以原精简实现为基准，覆盖 C、D、E 累积差异，重点核距离向量化、逐动作核对、计数缓存和 Top-1／六路批量计算。沿用已有等价证据，核未覆盖的非零植入、打断和恢复路径。保留 K1、四格交叉评分、同抽衰减、独算、107 组与原判据。B 自然结束后顺手比对。只有具体差异会改变选择时才补最小合成验证，不另排 241 同规模试跑。[C03] 32–53、63–67 [C08] 17–21 [C17][C18]
- **原 a02 保持 48 小时规则。** 取实际初始化 I、含正式回执的首组 G、预算决定、退出与交还。若 full107，原号继续。若预算 stop，只收计时。故障按实因保留，不能当作预算停或正控通过。[C06] 19、29 [C11] 155–170 [C12] 95–103 [C15] 69–115
- **精简新号提前备齐，条件满足一次送审。** 仅在原号因预算停且交清、E 差异核清、时段不挤占 HP07 时，合送新号、全扫、三颗私表各一次、资源与自动停续。沿用 64 小时条件方向，核对实际入口、预算常量和有效期，确保不残留停用入口或旧限额。按 `ceil(I + 267 × G / 2) + 7200 ≤ 230400` 秒和实时资源判定。首组计入 107 组，准入后才续余下 106 组。无需重做 B5 或切源。[C06] 29 [C08] 21 [C13] 19–32、48–56 [C14] 11–26、53–58
- **T1 同步备好。** 把现有调用、link18、LAYOUT、父端和接收器的实际版本核齐。正控科学验收通过，即合送 T1 及必要的私表用途。新号和真实读取仍须原定批准。[C09] 92、158 [C06] 19

## 三　241｜按真实交还排 HP07 和 MTR 训练校正

**HP07 优先占用首个合格时段。** 科研（10）受理，原留出端执行，CL253 供核，科研（11）协调。若原端确认无法承接，或确无有效调用通道，立即按已有替代案一次提出唯一转任，写清旧端解除、新端生效及实际入口。未批准前不代签、不双开。分开报告已承接、已登记、已开 H、三颗 CPU 通过和 GPU 前向实际进度。[C05] 5 [C07] 20–25 [C09] 50–68 [C19] 1–4

- K6 真退并交还后立即复测。MTR 06 完算后核 F/C 全量回读、退出、全窗与原 32 窗科学验收及实际放卡。HP07 无需等 K6 科学通过。现场按原核算核净主存至少 107,045,211,160 B 或更高要求、GPU0 空卡且可用显存至少 19,327,352,833 B、净盘至少 2 GiB，以及隔离、配额、凭据与连续时段有效。过期只刷新相应条件。[C06] 19–22 [C20] 40–87 [C21] 124–132、245–256 [C35] 72–76
- 登记至关闭排除新 K6。三颗 H 核验全过才接权重和 GPU，保留历史锚、原摆放、统一摆放、固定选择和全菜单重选的分项结果。此阶段不含 Q6 或正式多对象收益。[C08] 11–15
- **MTR 训练校正现在做无卡部分。** 沿用 MT-CL1308-a02 的 CPU 起源及 36,854 条名单。原端核当前 407 项白名单与 START 映射、隔离导入、构建、朝向、容量及阶段许可，07 保留 a0008。只核尚缺项，不重开已收货输入。约 56 分钟仅为预测代理，能完整跑完且不耽误 HP07 才插空，否则顺接其后。交逐颗实载、预测、独立配对和校正表收货证据。[C22] 13–19 [C23] 7–12 [C24] 1–4 [C25] 14–20 [C36] 30 [C08] 25
- 若 HP07 时段仍不确定，列明最早可复测条件，能用的空档直接用。新 K6 确实会推迟 HP07 时，仅合报一次两种顺序对正式出数和留出前向的具体影响。[C08] 40

## 四　139｜MTR WOMD 07 验收后由服务器接 08

**明确由科研（11）负责协调端的 `facts06` 和 `common`。无需再问谁编制。** 139 原认证操作端负责一次提交，`MT139_CL1324_custody` 保留唯一终收和 08 发令权。桌面不接管。[C07] 7、20–25 [C26] 7–9 [C29] 1–4

1. 现在落实接收事件的人。07 真实退出并复核后，取本次事件摘要与新挑战值，核相应人工科学判定和最新 06 事实。不得预填或沿用旧挑战。[C26] 7–9
2. **先判断共性风险，再生成放行件。** `docs139.py` 直接写入 `COMMON_CLEAR`。06 未验收不自动否决 08，也不能据此宣告共性风险已排除。沿用原判断，证据不齐继续等。无需增加审批层级。[C01] 17 [C10] 23–24 [C27] 20–42 [C28] 47–62
3. 资源方核实际时段，原端按 `science07 → common → facts06 → resource` 顺序一次送入。分别核提交、08 发令、启动和首个有效进度。07 完算不能报成三颗收齐。[C26] 7–9 [C29] 1–4
4. **主读准备不要等 08。** 把有权登记、读取并记录退出的父端与现有 `mtr_parent29` 收表件接好，复用合成验证。核正式 F 的菜单、查询与 NMS 六路、同支持、原过门、双基线八列、配对带和独算。C 只作敏感性对照。三账、训练校正、冻结及读权齐备即推进正式读取。[C08] 25–27 [C09] 111–117、160

## 五　AutoBot 旧表及同次补表｜有结果即交，不延误主读

原 CL298 在 241 原域 CPU 使用 `T5\cl1329_keyan11\arm_toff\launch_toff_241.sh`，请求 SHA-256 为 `6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d`。先核原号未使用，按原批示各顺读一次三颗 `ARM_GAINS.csv`。核摘要、5,858 场景顺序、折及可替换性，在同一批内存中核未舍入 W2 与 D_A。只交逐颗及等权 T_off、两项复现状态和行政回执。不打开其他结果、真值或标签，不重跑模型，不传逐窗行。状态不明仅查原号，失败不自动重读。[C05] 7 [C09] 168–175 [C30][C31][C32] 22–32、174–202 [C33] 14–41 [C34] 45–51 [C40]

沿用实际合法换对象标志 A，按原全体分母取 `D=L(N6)−L(S)`、`D_A=E[A·D]`、`T_off=E[(1−A)·|D|]`。用 `D_off=W2−D_A` 和 T_off 区分未出手时避开的损失与错过的改善。DenseTNT、MTR 正式读取如获准，同次传至最终补表。缺补充字段就该格留缺，原主量及支持有误仍按原规处理。不要因补表重读或推迟原主表。不得把出手贡献解释成纯对象身份的因果效应。[C08] 46–59、90、98 [C09] 158–160

## 六　服务器自主执行与回报

**05:07 本机核查只作可选观察。** 即使关机、VPN 断开或 SSH 超时，也不影响原服务器计算、回读、预算停续和留证。以后不新增依赖本机唤醒的关键步骤。已有入口直接沿用，跨网必要的在线密文交接一次完成后由服务器接管。人工科学判断照原职责落实，失联不视为成功或失败，恢复后查原号，严禁重复签发。[C01] 39 [C05] 8 [C06] 19–29 [C08] 102

按最近回执，06 的验收交卡机会约在 12/19 清晨，139 的 07 约 12/20 完算，08 同速顺排约 12/23–24 收齐，另计交接和正式读取。用更新的有效回执替换这些推算，分别报预计完算、验收和正式出数。不要把日期当作停止线。[C01] 41–42 [C10] 18–21

**下一轮只交一份简短 Markdown，直接回我。** 首行给新增正式数字、区间和原判。暂未取得时，写明距第三模型还缺什么、谁在办、预计何时完成。随后仅报 E 复核与 K6 决定、HP07 受理及开件、MTR 校正和 08 实际接续、T_off 实收。附原件路径、关键行和摘要。可在现有权限内解决的工程问题自行处理，例外集中一次提出。其他主线照旧，不另制 PDF，不等整轮才交已出的正式数字。[C05] 10–11 [C06] 23–25 [C08] 102–104

## 附录　原件索引与原权限边界

本件采用 CL635 核对纪律 v4、文档校验 v6。沿用[原核对条款](../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) [C38]。以下只列本次补充涉及的材料和原 CL298 的专用途径。既有作业、只读状态入口及角色权限仍按原令。241 三表与运行目录仅限原 CL298，协调端只收已批准汇总和行政回执。

```access
READ | pc | T5\cl_mainline_review_timing_20261219\REVIEW_TIMING.md
READ | pc | T5\cl_mainline_review_timing_20261219\CLAIMS_REVIEW_TIMING.txt
READ | pc | T5\cl_mainline_review_timing_20261219\verify.txt
READ | pc | T5\cl1329_keyan11\k6sim
READ | pc | T5\cl1329_keyan11\mt139\docs139.py
READ | pc | T5\cl1329_keyan11\da29\r2
READ | pc | T5\cl1329_keyan11\arm_toff
WRITE | pc | T5\cl1329_keyan11
READ | 118 | /home/thsxw/k11_k6sim/runs
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261006/ARM_GAINS.csv
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261007/ARM_GAINS.csv
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/20261008/ARM_GAINS.csv
WRITE | 241 | /home/thsxw/cl436_womd_reader/cl1329_arm_toff241
RUN | 241 | T5\cl1329_keyan11\arm_toff\launch_toff_241.sh
RUN | 241 | T5\cl1329_keyan11\arm_toff\status_toff_241.sh
```

```claims
C01 | sha | T5\cl_mainline_review_timing_20261219\REVIEW_TIMING.md | 9060729a71897dc410ff0720c627a88259486c71ddf6882c032ff493ea307048
C02 | sha | T5\cl_mainline_review_timing_20261219\CLAIMS_REVIEW_TIMING.txt | 241c4d33d72a2d511e3ac72d08ab4cb02de98783bd55d0158a8e6bde6b1bd1be
C03 | sha | T5\cl1329_keyan11\REPORT_TIMING_SUCCESSION_KEYAN11_20261219.md | 88a5d3e5a6c9682ef7102de5816ef3af18b0139047dbe834b2a2e6ef6ae18920
C04 | sha | T5\cl1329_keyan11\CLAIMS_REPORT_TIMING_SUCCESSION_KEYAN11_20261219.txt | e8292a532d01e2bf1a8149539e4600b65e4dac6e4616bb08e3f853a4fb0e5651
C05 | sha | T5\cl1329_keyan11\OWNER_20261218_2315.txt | 6b3fff5a196ff482cbab980d89391504683be7becb08bbb988473aabd0957e2c
C06 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C07 | sha | T5\cl1329_keyan11\TAKEOVER_KEYAN11_20261218.md | 69743323c3251086b982fbc47141d38c36c0e10fa888fed0338f13a28e916c5c
C08 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C09 | sha | T5\cl1329_keyan11\REPORT_DA_TOFF_KEYAN11_20261218_r2.md | 051478771324f7d95f6233606d0c764780ee4446cd327756efa532f9cf834d5d
C10 | sha | T5\cl_mainline_review_timing_20261219\verify.txt | 53c42ef4c933b49c2e72f2e289923c08827cc9d06882dd65d20c3e6c007418f1
C11 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C12 | sha | T5\cl1327_keyan10\dense\runtime24.py | 317423118dbf1f84c4b077c879571263c223c86c207e4c590186ee72af7dbf2a
C13 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C14 | sha | T5\cl1327_keyan10\dense\budget21_r2.py | 0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319
C15 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C16 | sha | T5\cl1329_keyan11\k6sim\k6synth_01.py | e64452c3dde818a45b35b10df3e0cd8c792f255656cc7b155edcbe546e086080
C17 | sha | T5\cl1329_keyan11\k6sim\treeC\make_treeE_01.py | 97b8e649f04a516be5a14fe3d709976e1e8dd0109a8be0413206d22d643ae5dd
C18 | sha | T5\cl1329_keyan11\k6sim\treeC\files_E01\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C19 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C20 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C21 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C24 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C25 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\CUSTODY_R2.md | 34b8dbc01659fb205aa99997ac175cafe7b92ab1d636a2f0cab4d8e9a18d51f3
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\custody.py | 51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8
C28 | sha | T5\cl1329_keyan11\mt139\docs139.py | c98e55a300d397bf60ec4e2f1c00717ef0fb08abe1e30cca84ec669034d41d74
C29 | sha | T5\cl1324_keyan10\PC_OFF_139.txt | 7639f749fd33b5b675a95daf12c958a4ece309bc41e30ce3c94120b26d171735
C30 | sha | T5\cl1329_keyan11\arm_toff\launch_toff_241.sh | 6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d
C31 | sha | T5\cl1329_keyan11\arm_toff\REQUEST_PINS_TOFF.json | 47a0f96df40afcd993bebf407d5e2fdace95aba42c413dae05f68afff7445774
C32 | sha | T5\cl1329_keyan11\arm_toff\arm241_toff_r2.py | ced0e16b7c1f7770d962d5ad4a6c0f1ebf7d6f0b397c481e4fd0c0974e5ad6bb
C33 | sha | T5\cl1329_keyan11\arm_toff\toff29_r2.py | 689f5c71c40b1a485e58d273f2423dc9fd54f95619f9b07f219ad90fce478020
C34 | sha | T5\cl1329_keyan11\arm_toff\pc_toff_request.py | dc9fbb5b3537c94a36942bce5624699e29c4981af517dbd7db0c71178b901fa1
C35 | sha | T5\cl1310_keyan10\run86_share.sh | 69f93b3457eade70d5f98a93401fe072d396dcaada5af5e27dab34efa20a8163
C36 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C37 | sha | T5\cl_mainline_review_timing_20261219\roles.txt | d459d5138b70faaf54324f122f99b217801ecbd73d32a0dfdaca655fa47b5a77
C38 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C39 | sha | T5\cl1329_keyan11\k6sim\treeC\runE01.sh | 9f9c426ca4b59071b5219ea255c9b281ba747a8acbeab65f3cf70508af65058c
C40 | sha | T5\cl1329_keyan11\arm_toff\status_toff_241.sh | b2c2ae3df05568c5d17e70457e90a4e5ecf9af33adc6f20ddabd0e4ab8f28e6f
C41 | value | T5\cl_mainline_review_timing_20261219\verify.txt | 6 | ^E G ([0-9.]+) | 1116.82 | point | single
C42 | value | T5\cl_mainline_review_timing_20261219\verify.txt | 6 | quote s,h [0-9]+ ([0-9.]+) | 43.59 | point | single
```
