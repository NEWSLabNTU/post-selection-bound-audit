# 给科研（11）的补充指令｜243 收齐 NDPNet 零幅结果，与 MTR 并行查因

Tier 3 - 误判会影响冻结证据与正式读取资格。保留原账、反例和原判据，只暂停受影响的科学步骤。
Action: none
Kind: supplement

**DenseTNT 争取第三个模型正式数字的顺序不变。** 请 NDPNet 原执行端先用 243 的已有回执完成收货，MTR 原端同步查因。科研（11）继续主抓 DenseTNT。两项查因都不作为 DenseTNT 新号、正控或 T1 的前置条件。保留 NDPNet 三颗原账，不全量重建。[C01][C30][C31] [上一版指令](../cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md)第 19–55 行仍有效。[C02]

## 一、先收齐 243 已跑完的四组，停止沿用在跑进度

243 原批次只有 N1 的 06、07、08 和 N2 的 06，四组各 48 片。按服务器钟面，N2 于 12 月 17 日 23:51:07、N1 于 12 月 19 日 03:56:26 结束，两个作业均退出 0。核查时 GPU 上另有其他账号进程。原队列已跑完，无需为占卡续开实验。[C04] 23–42 [C05] 17–40 [C06] 10–13 [C07] 8–13

**请核对以下收货基数。** 坐标差取六路同位置、全 60 帧的最大单坐标绝对差，计数单位为行。前 30 帧另列。将有动作行的窗口数与全窗覆盖分开报。[C09] 19–30、46–66 [C10] 7–24 [C23] 1–6

| 组别 | 有动作的窗数 | 行数 | 超 100 μm | 超 1 mm | 首选变化 | 全长最大差（mm，约） | 原始回执 |
|---|---:|---:|---:|---:|---:|---:|---|
| N1 06 | 3,247 | 2,996,460 | 43 | 0 | 0 | 0.285635 [C50] | [C05] 27–28 |
| N1 07 | 3,247 | 2,996,460 | 9 | 0 | 0 | 0.111861 [C51] | [C05] 29–30 |
| N1 08 | 3,247 | 2,996,460 | 90 | 0 | 12 | 0.142530 [C52] | [C05] 31–34 |
| N2 06 | 5,858 | 3,150,786 | 194 | 4 | 10 | 4.954807 [C53] | [C05] 38–50 |

- **一次对账即可。** 复用原分片、检查和总检回执，把成功尝试、实际代码版本、种子与权重身份、分片覆盖、应有键与行数、检查退出和最终退出对上。已有总检覆盖的项目直接引用。键集合相符与生产顺序相符分开写，按键排序的查询不能证明原生产顺序。缺项写“未查到”及查过的文件。只交汇总、原件路径、行号和 SHA。[C06] 12 [C09] 33–63 [C10] 7–24 [C14] 2、7、9、12、72 [C49]
- **分开记录运行完成与科学判定。** N1 对同窗 S0，R 要求六路全长不超 1 mm 且首选相同。06、07 满足这两项，三颗均须解释超过 100 μm 的差异，08 因首选变化未通过 R。N2 按原批同键逐位核对，06 已有反例，V 不通过。前 30 帧最大差约 0.743734 mm [C54]，虽无超 1 mm 的行，仍有非零差。另列分数差和首选差。检查器的 `bitwise_equal` 只计数值相等行，不能作为字节相同的正证。原程序记录超线后继续，退出 0 不撤销反例。[C08] 19–20 [C09] 63–66 [C11] 168–176 [C13] 175–188 [C22] 18–22 [C32][C33][C35][C37][C38]

## 二、先从现有结果区分首选改变与轨迹漂移

**NDPNet 原端优先回答下面两个问题。** 先用现成汇总和已准用的检查记录。逐行记录只含键、差值和首选是否相同等字段，缺前二分数间距时不要拿整片最大差代替。无需为确认下列计数再做前向。[C09] 63–76 [C48]

1. **N1 08 的 12 次变化为什么集中在一窗？** 全在 s18 同一窗，该片全长最大差约 0.022893 mm [C55]。先看该窗总行数、变与不变各多少。若能从已有证据取到，比较原 S0 和该窗零幅各行的赢家、前二分数差及模态顺序。分清各行稳定地偏离 S0，还是同窗重复行彼此也会跳变。N1 复用原对象名单，每次前向一张图，不能把 12 行当作 12 个独立场景，也不能套用 MTR 的批摆放解释。[C05] 31–34 [C12] 117–135、324–345、493–505 [C23] 6、8 [C39][C40][C41][C47]
2. **N2 06 的两类异常是否同窗？** 按分片计数推断，10 行首选变化涉及 9 窗，4 行全长超线涉及另 2 窗。s17 有 3 行超线、无首选变化。唯一同时出现两类异常的 s40 各 1 行，却有 2 个异常窗。检查器按两事件的并集逐窗计数，故这两行分属不同窗。请先核分片互斥、终收版本和计数，成立即可采用这一推断。4 行超线均发生在后 30 帧，不能据此推断首选变化对前 30 帧无影响。[C05] 38–50 [C09] 63–66 [C10] 7–22 [C23] 5–7 [C34][C36][C46]

**MTR 原端同时查，沿用自己的判据。** 06 全窗 F 对 C 的首选超线 12 行、换首选 3 行，至少 9 行未换首选仍超线。分别核 64 路同编号漂移、NMS 六路重排或换集合、首选切换。对切换行核两臂前二概率间距和逐查询最大概率差。若 F 间距大于该差两倍，先查配对或记录完整性。保留 F 正式账与 C 对照，用原证据推进 N4 读前核对、训练校正和 139 接续。受影响的 MTR 科学读取仍按原条款等查因。两模型分列，不能合并异常率或认定同一成因。[C02] 47–55 [C17] 53 [C18] 32–44 [C19] 293–298 [C20] 20 [C43][C44]

**共用查因顺序。** 先排除键、输入、权重、模态编号和并列规则不一致，再看同一行的分数间距与分数扰动，最后核实际加载的 Torch、NumPy、CUDA、精度、确定性、批位置及并发时段。对齐模态后，近并列只说明小扰动足以改变排序。若有已获准的首选轨迹差，另报换首选后前 30 帧实际相差多少。不要从同编号最大差推算策略收益或把共卡、断点直接写成原因。历史环境缺证继续标未知。[C02] 19–25 [C09] 29–30 [C12] 337–345 [C16] 9–13

## 三、必要时才做最小无标签复放

仅当旧证据无法区分两种会改变后续处置的解释时再考虑复放。优先在原域补核已有无标签产物。若需要新增访问或前向，原端一次列清要区分的解释、最少对象、原环境、成本、停止条件和两种结果分别改变什么，合并送裁定。CL1249 与 CL1265 的旧许可没有覆盖新增实验。[C01][C06] 10–13 [C07] 13

- 首选变化优先取 N1 08 的 s18 异常窗，轨迹漂移优先取 N2 06 的 s17 代表键。只选能回答当前问题的例子，尽量用同窗稳定行或同条件未触发行作对照。先复现原条件，再只改变一个待检因素。MTR 另按原 F 批上下文和 C 单行方式保留必要同行。能区分解释即停，未复现照报，原反例保留。不得反复试跑到出现通过结果。[C02] 19–25、49–51 [C05] 34、43
- 不自行换机、换库、改精度、改容差或改正式批次。不启正幅，不扩 N2 种子，不读标签或真值。保留原 R、V 和噪声暂停。无噪声 T1 独立准备，历史进程环境缺证仍在。若发现主账键、次序或赢家确有错误，只沿实际依赖追查受影响的结果。[C06] 10–13 [C08] 19–20 [C15] 101、106 [C16] 9–20 [C42]

## 四、DenseTNT 不等本件

HP07-a02 已在 241 开 H。保持原受理分工，等真实关闭交还再启获准的 K6 新号。期间科研（11）照常收 118 修订 E 的差异、单侧故障和计时证据，核实际入口与 T1 的一致性，齐备即合送新号，**不要等 243 的查因报告**。沿用原预算及服务器自主接续。243 整机主存不足 61 GiB，低于 241 既有作业单项 70 GiB 要求，不将正式 K6 临时搬去 243。[C02] 27–45 [C03] 5–15 [C04] 32 [C21] 12、35、135 [C45]

若原端人员冲突，先做 DenseTNT。243 结论并进下一次正常 Markdown 总报，用一小节写清收齐范围、R/V 判定、可排除的解释和剩余问题。未完成的查因下轮续报，无需另做一套材料。第三个模型一有正式数字立即交点值、区间和原判。[C01][C02] 73–78

---

采用 CL635 核对纪律 v4 与工具 v6。本件以 r2 为准，初稿末段漏标来源，已补正。原端按既有权限处理，协调端接收许可范围内的汇总。现场证据采用 12 月 19 日已留存的[243 分片与日志摘录](../cl_mainline_review_243_20261219/SERVER_243_121346.txt)及[本机汇总复算](RECHECK_243.txt)。本次未读研究件、逐窗数据、真值或标签，未派发新作业。[C01][C04][C05][C23]

```access
READ | pc | T5\cl_mainline_supp_243_20261219
READ | pc | T5\cl_mainline_review_243_20261219
READ | pc | T5\cl_mainline_next_keyan11_k6_20261219
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11
READ | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/job_N1.log
READ | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/job_N2_06.log
```

```claims
C01 | sha | T5\cl_mainline_supp_243_20261219\OWNER_MESSAGE_243.txt | ad597f98ffd95990c5b61c481ad999f2a66f45755e1970d1d44632d4a67253b6
C02 | sha | T5\cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md | a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
C03 | sha | T5\cl1329_keyan10\HP07_A02_START29.md | c6ff79b247aafbf19627d03bc76425504c5b706dcc3f35d816d926deee65c81a
C04 | sha | T5\cl_mainline_review_243_20261219\SERVER_243_121328.txt | 88e3b45fb9507db247a4de57b693b1ffdde76d30f875389f48255ccff6d8d69c
C05 | sha | T5\cl_mainline_review_243_20261219\SERVER_243_121346.txt | 9479a787103b006e87826882a6c471fb070e048b39fba9a95947eb7e40445384
C06 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C07 | sha | T5\cl1265_ndpnet06_243_zero_parallel\APPROVAL_CL1265_NDPNET06_243_CONCURRENT_ZERO_r2.md | 14b63c77c58da0ee8242f391f980c686930e91eadde839b73bdd2e0704fba051
C08 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 6f0978815f8611759ba1fe358a603b001611214a856e7c68a63035275b27e77c
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 4e1e7d238b96765765ec0dca13055a2462582df2b319325594626d12faac97a4
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\deployed.tsv | cb3c407518040255edfc5526ab4bb2bb03116cf4cb33e44c0ee8d9d462c0ad91
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C16 | sha | T5\cl1303_keyan10_mainlines\womd\REPORT_NDP.md | 3d9cb2d63f25fcc07d128550172fe69c8f96362dca8445ad7d79e86536ab7fb7
C17 | sha | T5\cl_mainline_review_k6_20261219\live241.txt | 9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02
C18 | sha | T5\cl_mainline_review_k6_20261219\REVIEW_CL1329_K6_MTR.md | df81612410924ead6c0506216ca2db8971b873d60160923690a0545a3dccf75b
C19 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C20 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C21 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C22 | sha | T5\cl1265_ndpnet06_243_zero_parallel\GATE_CL1265A_243_START_AND_HOLD.md | 4d44ecfdba8db06ba19c24a824892e0d2280757f3e16e2ae99cdaf41f85d843e
C23 | sha | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 2c938f236cb98dc774fb41ab3325dfea46f443e3828b3c2c8dc97f9179518612
C30 | ruling | T5\cl_mainline_supp_243_20261219\OWNER_MESSAGE_243.txt | 1 | contains "我也不建议全量重建。"
C31 | ruling | T5\cl_mainline_supp_243_20261219\OWNER_MESSAGE_243.txt | 1 | contains "不要耽搁DenseTNT第三个模型的正式出数。"
C32 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "Top-1 不同即失败"
C33 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 64 | contains "g['failing_windows'] += int("
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 63 | contains "res['bitwise_equal']"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 18 | contains "set(z['window'][(z['max_m'] > 1e-3)"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 173 | contains "log('GATE_R_HIT'"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\parallel_runner.py | 179 | contains "log('GATE_R_HIT'"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | 135 | contains "base, None, None"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | 338 | contains "self.Batch.from_data_list([graph])"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | 501 | contains "scores.argmax()"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "it has no noise-product prerequisite"
C43 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "until the cause is found"
C44 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 20 | contains "exceeds twice that largest difference"
C45 | line | T5\cl1327_keyan10\dense\authority24.py | 135 | contains "required=dict(ram=70*GB"
C46 | line | T5\cl_mainline_review_243_20261219\SERVER_243_121346.txt | 46 | contains "GATE_R_HIT N2_20261006_s40_"
C47 | line | T5\cl_mainline_review_243_20261219\SERVER_243_121346.txt | 34 | contains "GATE_R_HIT N1_20261008_s18_"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 76 | contains "same_first_choice=np.concatenate"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 51 | contains "ORDER BY key"
C50 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 2 | max60_mm (\S+)  | 0.285635 | point | single
C51 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 3 | max60_mm (\S+)  | 0.111861 | point | single
C52 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 4 | max60_mm (\S+)  | 0.142530 | point | single
C53 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 5 | max60_mm (\S+)  | 4.954807 | point | single
C54 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 5 | max30_mm (\S+)  | 0.743734 | point | single
C55 | value | T5\cl_mainline_supp_243_20261219\RECHECK_243.txt | 6 | max60_mm (\S+)  | 0.022893 | point | single
```
