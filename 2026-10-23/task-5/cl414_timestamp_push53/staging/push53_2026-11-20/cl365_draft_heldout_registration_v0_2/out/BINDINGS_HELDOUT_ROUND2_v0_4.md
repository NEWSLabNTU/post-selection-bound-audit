# nuPlan 第二轮登记 v0.4 · 条目与原文绑定

条号对应登记正文。裁定栏中的“10:47 记录”第 19 行采纳 CL389 第 2 节建议栏；个别项目另有逐条指示。定义按所列行号限用。旧条款沿用 v0.3 已核原文，新增规则的行号并入相应条目。末栏是示例摘句，各项的完整证据见中栏。

| 本稿简称 | 文件（相对 T5） |
|---|---|
| 10:47 记录 | `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` |
| CL389 | `cl389_reading_rounds_29_31\READING_ROUNDS_29_31.md` |
| CL370 | `cl370_gate_cl365_v0_3\GATE_RECORD_CL365_DRAFT_v0_3.md` |
| 22:46 记录 | `cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2246_erratum03_confirmed.md` |
| F29 | `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND29.md` |
| C29 | `cl387_external_view_rounds_29_31\response_codex\RESPONSE_ROUND29.md` |
| F30 | `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND30.md` |
| C30 | `cl387_external_view_rounds_29_31\response_codex\RESPONSE_ROUND30.md` |
| Stage 2 | `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` |
| 策略登记 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` |
| CL392 派发 | `cl392_draft_heldout_registration_v0_4\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_4.md` |

同名回答按目录区分。8.2 只采用第 30 轮已裁定的暴露边际比较和联合计数；方法建议与用户裁定措辞有差别时，按 10:47 记录。

## 0. 状态、定位与版本沿革

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **0.1** 草稿状态 | `DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149`<br>`ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7–10`<br>`RULINGS_2026-11-19_2115_round27.md:39–41`<br>`RULINGS_2026-11-19_2126_matching_unit.md:58`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`<br>`CL392 派发:1–13` | “v0.2 写于看过 dev 上第一轮（CL231）与 CL243–CL290 全部结果之后。”<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149` |
| **0.2** 选择与裁定时间 | `response_fable52/RESPONSE_ROUND26.md:25`<br>`PACKET_ROUND26.md:79–83`<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:19`（末段，选对照规则）<br>`RULINGS_2026-11-19_1304_reasks_and_must_verification.md:12–14`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23–28`<br>`10:47 记录:19、25`<br>`CL389:50`<br>`F29:353–367`<br>`Stage 2:218–225`<br>`cl259_run.py:11`<br>`cl259_core.py:29`<br>`DESIGN_CL290_v0_1.md:59–60`<br>`DESIGN_CL290_v0_1.md:59` | “主对照仍是 N6：按第 31 次推送（`449a4a89d4c29d7b831d0f3c63273cf3a061fb73`，早于 CL259 的结果）留档的规则定出，不因 M1 与它分不出而更换。”<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:19` |
| **0.3** v0.1 的沿革 | `ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:39–54`<br>`response_fable52/RESPONSE_ROUND26.md:37–42`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:24–28`<br>`ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48–55` | “第二轮草稿原来的主终点（挑战者对原生的总收益）与次要终点（挑战者 − G_direct）作废。”<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:26` |
| **0.4** CL290 的事先去留规则与结果 | `DESIGN_CL290_v0_1.md:66–67`<br>`DESIGN_CL290_v0_1.md:83`<br>`REPORT_CL290_PART1.md:44–45`<br>`PACKET_ROUND26.md:117–119`<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:16–19` | “E2 带下端 > 0 时一次前向臂换成 T1；E1 为甲、乙或戊时带 T2，为丙或丁时不带。”<br>`DESIGN_CL290_v0_1.md:83` |
| **0.5** 事后设计标记 | `RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15`<br>`RULINGS_2026-11-19_2115_round27.md:17–21`<br>`RULINGS_2026-11-19_2115_round27.md:37–41` | “全部标为"看过 dev 收益之后设计的次要描述"”<br>`RULINGS_2026-11-19_2115_round27.md:20` |

## 1. 总体、数据边界与解封顺序

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **1.1** 分析总体与切分 | `PACKET_ROUND27.md:27`<br>`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:24–28`<br>`SPLIT_REGISTRATION_V2_REPORT.md:49–50`<br>`SPLIT_REGISTRATION_V2_REPORT.md:55–57`<br>`response_fable52/RESPONSE_ROUND26.md:54`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–238`<br>`SPLIT_REGISTRATION_V2_REPORT.md:33,39–40`<br>`ERRATUM_03_heldout_one_recording_per_day.md:12–17` | “\| confirmation \| 243 \| 243 \|”<br>`SPLIT_REGISTRATION_V2_REPORT.md:33` |
| **1.2** 配对与权重 | `PACKET_ROUND27.md:11–13`<br>`PACKET_ROUND27.md:17–19`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:77–83`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–237`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:35–43`<br>`response_fable52/RESPONSE_ROUND26.md:34`<br>`SPLIT_REGISTRATION_V2_REPORT.md:33,39–40`<br>`ERRATUM_03_heldout_one_recording_per_day.md:17` | “所以留出集每个车日恰好一个录制。”<br>`ERRATUM_03_heldout_one_recording_per_day.md:17` |
| **1.3** 估计对象与适用范围 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–239`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:248`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238`<br>`Stage 2:234、237–238` | “以观测到的有效日集合为条件，在这个集合上取日等权均值”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235` |
| **1.4** 操作性参照 Δ | `PACKET_ROUND27.md:13`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409`<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44`<br>`10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238`<br>`Stage 2:409` | “Δ = 3.1852250056378315 mm”<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44` |
| **1.5** 数据边界与先后 | `RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:10`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`<br>`PACKET_ROUND27.md:29`<br>`RULINGS_2026-11-19_2126_matching_unit.md:52–55`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:27–28`<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:217–221`<br>`10:47 记录:19、30`<br>`CL389:42`<br>`F29:117–135`<br>`策略登记:149（第 7 型）`<br>`10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209`<br>`CL389:57`<br>`F29:555–566`<br>`cl259_core.py:243–255`<br>`cl240_core.py:19、101–118`<br>`cl259_run.py:100–106`<br>`DESIGN_CL290_v0_1.md:60` | “confirmation 上的动作先全部生成并封存，再连接标签”<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209` |

## 2. 冻结的策略与参照

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **2.1** C-med（P10） | `SPEC_CL244_v1_0.md:12–18`<br>`REPORT_CL244.md:88`<br>`cl259_run.py:211–228`<br>`PACKET_ROUND27.md:17`<br>`10:47 记录:19、30、55`<br>`CL389:44`<br>`F29:185–196、198–213、220`<br>`C29:63`<br>`策略登记:40、145–154、164、209`<br>`cl259_run.py:100–103、211–233`<br>`cl243_core.py:43–61`<br>`cl244_core.py:22–25`<br>`cl259_run.py:211–229` | “训练日可替换窗口 e 的逐时刻、逐分量中位数”<br>`REPORT_CL244.md:88` |
| **2.2** N6(F0) | `SPEC_CL259_v1_2.md:52–57`<br>`PACKET_ROUND27.md:17–19`<br>`REPORT_CL290_PART1.md:7`<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:16` | “内积为 0、或该层没有训练窗口时不出手。”<br>`SPEC_CL259_v1_2.md:55` |
| **2.3** S(F0) | `SPEC_CL253_v1_1.md:73–79`<br>`SPEC_CL259_v1_2.md:30`<br>`SPEC_CL259_v1_2.md:77`<br>`cl259_core.py:157–172`<br>`cl259_run.py:383–388`<br>`cl259_run.py:404–406`<br>`PACKET_ROUND27.md:17–19` | “S(F0) 取第 1 节复现的 CL253 臂（λ 网格到 2.0，不是 S⁺）。”<br>`SPEC_CL259_v1_2.md:77` |
| **2.4** 最终拟合 | `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23–28`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`response_fable52/RESPONSE_ROUND26.md:33`<br>`response_fable52/RESPONSE_ROUND26.md:44–48`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:43`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:159–162`<br>`10:47 记录:19、30、55`<br>`CL389:44`<br>`F29:185–196、198–213、220`<br>`C29:63`<br>`策略登记:40、145–154、164、209`<br>`cl259_run.py:100–103、211–233`<br>`cl243_core.py:43–61`<br>`cl244_core.py:22–25` | “C-med, N6 and S refit on all 40 development days and frozen, using no confirmation labels.”<br>`response_fable52/RESPONSE_ROUND26.md:33` |
| **2.5** 原有参照 | `POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102–111`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:27` | “H_cv、G_direct、P_del 只作描述”<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:27` |

## 3. 终点层级与可写的句子

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **3.1** 终点与读数 | `RULINGS_2026-11-18_2152_endpoints_after_cl290.md:16`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23–28`<br>`response_fable52/RESPONSE_ROUND26.md:31–42`<br>`response_fable52/RESPONSE_ROUND26.md:39`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`PACKET_ROUND27.md:25`<br>`PACKET_ROUND26.md:23`<br>`10:47 记录:19、24`<br>`CL389:49`<br>`F29:337–343` | “retain S's single confirmation run regardless of whether development U exceeds Δ”<br>`response_codex/RESPONSE_ROUND26.md:11` |
| **3.2** 并存的原四参数族 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216–225`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:27`<br>`response_fable52/RESPONSE_ROUND26.md:41`<br>`RULINGS_2026-11-19_2115_round27.md:39` | “the frozen four-parameter Stage 2 family and its wording rules, untouched”<br>`response_fable52/RESPONSE_ROUND26.md:41` |
| **3.3** 主终点、关键次要终点的英文主句（待用户逐字确认） | `10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238`<br>`Stage 2:234、237–238` | “Across the {D} eligible held-out vehicle-days”<br>`F29:288` |
| **3.4** 带的附句及四种情形（待用户逐字确认） | `10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238`<br>`10:47 记录:19、30`<br>`CL389:53`<br>`F29:454–470`<br>`Stage 2:218–223、237、259`<br>`Stage 2:219–223、234、238` | “Values are printed with their sign to three decimals, and comparisons use unrounded values.”<br>`F29:304` |

## 4. 带与措辞

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **4.1** 关闭版主结果 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:198–201`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–215`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25`<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44` | “严格 U > Δ 写"点估计超过"，其余有限值写"点估计未超过"”<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44` |
| **4.2** 带的范围与算法 | `VERIFY_AUDIT_MUSTS.md:306`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216–225`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:246–247`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:176`<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:13`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25`<br>`PACKET_ROUND27.md:13` | “只用于 confirmation 上四个确认性参数。”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:225` |
| **4.3** 双向聚类计算 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:224–226`<br>`PACKET_ROUND26.md:101–103`<br>`10:47 记录:19、30`<br>`CL389:53`<br>`F29:454–470`<br>`Stage 2:218–223、237、259`<br>`Stage 2:218、237` | “V ≤ 0 时取三项中最大的一项，并报告发生次数。”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218` |
| **4.4** 正文与摘要的四种措辞 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219–223`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25`<br>`10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238`<br>`10:47 记录:19、25`<br>`CL389:50`<br>`F29:353–367`<br>`Stage 2:218–225`<br>`cl259_run.py:11`<br>`cl259_core.py:29`<br>`DESIGN_CL290_v0_1.md:59–60`<br>`10:47 记录:19、29`<br>`CL389:58`<br>`F29:581–587`<br>`Stage 2:218–223`<br>`Stage 2:219–223`<br>`F29:37`<br>`C29:109、183` | “文字结论以较宽的一条为准。”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219` |
| **4.5** 带不可用 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218`<br>`response_fable52/RESPONSE_ROUND26.md:43`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`10:47 记录:19、30`<br>`CL389:53`<br>`F29:454–470`<br>`Stage 2:218–223、237、259` | “某个城市层的有效日数 ≤ 1 时，登记代码判该区间不可用，如实报告，不合并层、不填零。”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237` |

## 5. 描述臂与两个描述读法

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **5.1** M1 与 M2 | `RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`<br>`DESIGN_CL290_v0_1.md:57–60`<br>`SUPPLEMENT_01_CL290_PART1.md:16–19`<br>`CODE_FREEZE_CL290_PART1.md:36`<br>`SPEC_CL259_v1_2.md:18,65`<br>`10:47 记录:19、30`<br>`CL389:57`<br>`F29:555–566`<br>`cl259_core.py:243–255`<br>`cl240_core.py:19、101–118`<br>`cl259_run.py:100–106`<br>`DESIGN_CL290_v0_1.md:60`<br>`cl240_core.py:101–118` | “M2 取供体在同一 (a, α*) 下的 `BASEB` 元素，重新过 N6 的门，只做外折”<br>`SUPPLEMENT_01_CL290_PART1.md:19` |
| **5.2** N6-1se 的候选及选择 | `RULINGS_2026-11-18_2250_three_confirmations.md:18`<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`<br>`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195–199`<br>`cl298_core.py:91–95`<br>`10:47 记录:19、21`<br>`CL389:41`<br>`F29:79–95、101–105`<br>`策略登记:145–154、164`<br>`策略登记:145、154、164` | “取内层留出收益 U ≥ U* − SE 的那些当中出手率最低的一个（含全不出手）”<br>`RULINGS_2026-11-18_2250_three_confirmations.md:18` |
| **5.3** N6-1se 的 SE 与移植边界 | `RULINGS_2026-11-18_2250_three_confirmations.md:18`<br>`RULINGS_2026-11-18_2250_three_confirmations.md:30`<br>`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195–201`<br>`cl298_core.py:73–88`<br>`cl298_core.py:388–398`<br>`SPEC_CL298_v0_2.md:134–135`<br>`REPORT_CL298.md:268`<br>`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`<br>`10:47 记录:19、21`<br>`CL389:41`<br>`F29:79–95、101–105`<br>`策略登记:145–154、164` | “N6-1se 在 B 中按规格不计算，没有 nuPlan 参照。”<br>`REPORT_CL298.md:268` |
| **5.4** 两个描述对照 | `RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`<br>`DESIGN_CL290_v0_1.md:81`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:29–31`<br>`PACKET_ROUND26.md:123`<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:177–179`<br>`10:47 记录:19、21`<br>`CL389:41`<br>`F29:79–95、101–105`<br>`策略登记:145–154、164`<br>`10:47 记录:19、25`<br>`CL389:50`<br>`F29:353–367`<br>`Stage 2:218–225`<br>`cl259_run.py:11`<br>`cl259_core.py:29`<br>`DESIGN_CL290_v0_1.md:59–60` | “Which bands should select the two descriptive sentences on WOMD?”<br>`PACKET_ROUND26.md:123` |

## 6. 难度挑窗参照、A-S 与分层

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **6.1** P_diff 的单次拟合 | `RULINGS_2026-11-19_2115_round27.md:21`<br>`RULINGS_2026-11-19_2115_round27.md:40`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:27–30`<br>`PACKET_ROUND27.md:35`<br>`POLICY_ADDENDUM_05_DRAFT_v0_1.md:15–19`<br>`PACKET_ROUND27.md:11` | “每个系统在全部 40 个 dev 天上拟合 P_diff 一次”<br>`RULINGS_2026-11-19_2115_round27.md:40` |
| **6.2** P_diff 的拟合与读取边界 | `PACKET_ROUND27.md:35`<br>`PACKET_ROUND27.md:72`<br>`POLICY_ADDENDUM_05_DRAFT_v0_1.md:16–19`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:92`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124–134`<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7–9`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:27–30` | “取"不裁剪"。”<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:9` |
| **6.3** 盲选的候选池与动作 | `RULINGS_2026-11-19_2126_matching_unit.md:48–51`<br>`RULINGS_2026-11-19_2143_erratum02_items_adopted.md:16`<br>`SPEC_CL259_v1_2.md:55`<br>`SPEC_CL259_v1_2.md:69–77`<br>`cl259_run.py:92–93`<br>`cl259_core.py:157–172`<br>`cl259_core.py:193–205`<br>`cl259_run.py:373–388`<br>`cl259_run.py:404–405`<br>`cl243_core.py:72–75` | “on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]”<br>`cl259_run.py:387` |
| **6.4** 系统级整批匹配（标题对照） | `RULINGS_2026-11-19_2126_matching_unit.md:26–30`<br>`RULINGS_2026-11-19_2126_matching_unit.md:42–47`<br>`RULINGS_2026-11-19_2126_matching_unit.md:52–55` | “n 为该策略在该系统留出批中的出手数。”<br>`RULINGS_2026-11-19_2126_matching_unit.md:28` |
| **6.5** 录制内匹配（分解对照） | `RULINGS_2026-11-19_2126_matching_unit.md:31–35`<br>`RULINGS_2026-11-19_2126_matching_unit.md:41–44`<br>`RULINGS_2026-11-19_2126_matching_unit.md:53`<br>`response_codex/RESPONSE_ROUND27.md:5`<br>`SPLIT_REGISTRATION_V2_REPORT.md:33,39–40`<br>`ERRATUM_03_heldout_one_recording_per_day.md:23–31,33–38`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–37`<br>`10:47 记录:19、29`<br>`CL389:58`<br>`F29:581–587`<br>`Stage 2:218–223`<br>`CL370:56–59`<br>`22:46 记录:16–21` | “在留出集上与录制内匹配相同，无单独含义”<br>`22:46 记录:19` |
| **6.6** 报告计数与封存 | `RULINGS_2026-11-19_2126_matching_unit.md:43–55`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:261`<br>`RULINGS_2026-11-19_2143_erratum02_items_adopted.md:18`<br>`PACKET_ROUND27.md:48`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:29–30`<br>`10:47 记录:19、27`<br>`CL389:54`<br>`F29:484–496`<br>`C29:197–199（条件零投影率）`<br>`C29:197–199` | “即策略已出手的窗口中参照未选中的比例。只报数，不设阈值。”<br>`RULINGS_2026-11-19_2126_matching_unit.md:47` |
| **6.7** A-S 与取舍 | `RULINGS_2026-11-19_2139_erratum01_items_adopted.md:33`<br>`response_fable52/RESPONSE_ROUND27.md:7–14`<br>`RULINGS_2026-11-19_2115_round27.md:32–36`<br>`RULINGS_2026-11-19_2115_round27.md:43` | “在 S 自己出手的窗口上，取全部合法替换的精确均值。”<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:33` |
| **6.8** 五个参照对照 | `RULINGS_2026-11-19_2126_matching_unit.md:34–40`<br>`RULINGS_2026-11-19_2126_matching_unit.md:56`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–39`<br>`response_codex/RESPONSE_ROUND27.md:7`<br>`response_fable52/RESPONSE_ROUND27.md:24` | “用两条名义 98.75% 带（日级重抽带与车辆 ID / 日期双向聚类带）和宽带规则”<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:35` |
| **6.9** 分层 | `RULINGS_2026-11-19_2115_round27.md:37–39`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:19`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–37`<br>`PACKET_ROUND27.md:11`<br>`PACKET_ROUND27.md:60`<br>`response_fable52/RESPONSE_ROUND27.md:15–18`<br>`10:47 记录:19、30`<br>`CL389:42`<br>`F29:117–135`<br>`策略登记:149（第 7 型）`<br>`CL389:43`<br>`F29:30–36、157–166`<br>`Stage 2:323（B5 的先例）`<br>`10:47 记录:19、22`<br>`CL389:46`<br>`F29:263–271`<br>`F29:30–36`<br>`CL389:48`<br>`F29:316–322`<br>`10:47 记录:19、26`<br>`CL389:51`<br>`F29:386–400、403–405` | “主分层仍是 P_diff 五分位 × L 档。”<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:19` |

## 7. B1–B3

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **7.1** B1：调整后的跨种子 headroom 相关 | `POLICY_ADDENDUM_05_DRAFT_v0_1.md:46–49`<br>`PACKET_ROUND27.md:54`<br>`RULINGS_2026-11-19_2115_round27.md:19–20`<br>`response_fable52/RESPONSE_ROUND27.md:20`<br>`RULINGS_2026-11-19_2115_round27.md:38`<br>`10:47 记录:19、30`<br>`CL389:45`<br>`F29:231–244`<br>`10:47 记录:19、28`<br>`CL389:55`<br>`F29:510–515`<br>`F29:30–36`<br>`PACKET_ROUND27.md:54` | “与未控制的值（0.851 / 0.830 / 0.823）并列。”<br>`POLICY_ADDENDUM_05_DRAFT_v0_1.md:49` |
| **7.2** B2：N6、S 的出手与难度 | `RULINGS_2026-11-19_2139_erratum01_items_adopted.md:20–26`<br>`POLICY_ADDENDUM_05_DRAFT_v0_1.md:51`<br>`response_codex/RESPONSE_ROUND27.md:4`<br>`response_fable52/RESPONSE_ROUND27.md:21`<br>`10:47 记录:19、26`<br>`CL389:51`<br>`F29:386–400、403–405`<br>`F29:30–36、157–166` | “分数两种：实际原生 J 与 P_diff 分数”<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:22` |
| **7.3** B3：两种边际关系 | `POLICY_ADDENDUM_05_DRAFT_v0_1.md:53–55`<br>`PACKET_ROUND27.md:33`<br>`PACKET_ROUND27.md:56`<br>`RULINGS_2026-11-19_2115_round27.md:38–39` | “Spearman(H_w, J_w(S0)) 与 Spearman(H_w, L_w)。”<br>`POLICY_ADDENDUM_05_DRAFT_v0_1.md:53` |

## 8. 暴露检验的前置条件与解封后的报告顺序

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **8.1** 解封前的暴露工作 | `RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4–10`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:28`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:47–48`<br>`PACKET_ROUND27.md:7`<br>`response_fable52/RESPONSE_ROUND26.md:44–48`<br>`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140–145`<br>`RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md:4,9`<br>`10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209`<br>`10:47 记录:19、30–33、38`<br>`CL389:56、65、72`<br>`F29:529–539`<br>`C30:124`<br>`F30:193（仅联合计数与原有日期表）`<br>`Stage 2:240–241`<br>`10:47 记录:31–33、38` | “暴露检验第三层（选择器暴露）降为可选。”<br>`RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md:9` |
| **8.2** 一次读取后的报告次序 | `EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140–145`<br>`PACKET_ROUND26.md:111–115`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`response_fable52/RESPONSE_ROUND26.md:49`<br>`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:13`<br>`REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md:14,126`<br>`10:47 记录:19、30–33、38`<br>`CL389:56、65、72`<br>`F29:529–539`<br>`C30:124`<br>`F30:193（仅联合计数与原有日期表）`<br>`Stage 2:240–241`<br>`F30:193`<br>`10:47 记录:31–33、38` | “四个边际二分，只报点值，不给带”<br>`10:47 记录:38` |

## 9. 解封前须冻结、须完成的清单（含状态）

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **9.1** 已完成｜上位规则与可追溯基准 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70–75`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:145–149`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–225`<br>`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44` | “它自己抽出的测速名单与按 V1.2 §4.3 规则生成的名单逐行相同。”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:148` |
| **9.2** 已完成｜第二轮角色和带的范围已裁定 | `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23–28`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:33–37`<br>`RULINGS_2026-11-19_2115_round27.md:39–41`<br>`response_fable52/RESPONSE_ROUND26.md:44–48`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:216`<br>`10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209` | “经独立复审后冻结。”<br>`RULINGS_2026-11-19_2115_round27.md:41` |
| **9.3** 未核｜全 dev 策略与分析代码封存 | `POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`<br>`response_codex/RESPONSE_ROUND26.md:11`<br>`response_fable52/RESPONSE_ROUND26.md:44–45`<br>`CODE_FREEZE_CL259.md:19–20`<br>`cl259_run.py:371–391` | “全部在 confirmation 的任何输入被读取之前封存。”<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209` |
| **9.4** 未核｜P_diff 与匹配程序封存 | `RULINGS_2026-11-19_2139_erratum01_items_adopted.md:27–30`<br>`RULINGS_2026-11-19_2126_matching_unit.md:48–55`<br>`response_fable52/RESPONSE_ROUND27.md:22–24`<br>`response_codex/RESPONSE_ROUND27.md:7`<br>`PACKET_ROUND27.md:29`<br>`10:47 记录:19、30`<br>`CL389:42`<br>`F29:117–135`<br>`策略登记:149（第 7 型）`<br>`CL389:43`<br>`F29:30–36、157–166`<br>`Stage 2:323（B5 的先例）`<br>`10:47 记录:19、26`<br>`CL389:51`<br>`F29:386–400、403–405` | “拟合结果在解封前封存。”<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:30` |
| **9.5** 未完成｜所列暴露设计的冻结；未核｜dev 工作完成状态 | `EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:1`<br>`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140–145`<br>`RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:10`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:47–48`<br>`PACKET_ROUND27.md:7`<br>`response_fable52/RESPONSE_ROUND26.md:46–47`<br>`10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209`<br>`10:47 记录:19、30–33、38`<br>`CL389:56、65、72`<br>`F29:529–539`<br>`C30:124`<br>`F30:193（仅联合计数与原有日期表）`<br>`Stage 2:240–241`<br>`10:47 记录:31–33、38` | “设计先送独立复审再冻结”<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:48` |
| **9.6** 未核｜模型方案锁定 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:88`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:424` | “方案须在 AutoBot 的 confirmation 结果揭盲前锁定”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:424` |
| **9.7** 未核｜D2 及必要诊断审定 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:74`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:90`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427`<br>`response_codex/RESPONSE_ROUND26.md:11` | “训练后，7b 及 confirmation 开放前”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427` |
| **9.8** 已完成／未核｜次要非自车登记 | `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:49`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:428`<br>`PACKET_ROUND27.md:7` | “照已冻结的登记。”<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:49` |
| **9.9** 未核｜7b 预算、账本和批准 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:430`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`<br>`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`<br>`PACKET_ROUND26.md:113–115`<br>`10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209` | “confirmation 的账本保留内容、预算与其余安排”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:430` |
| **9.10** 规则已定／未执行｜confirmation 的 H5 构建与合格窗口 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:109–125`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:128`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–237`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`<br>`10:47 记录:19、30`<br>`CL389:59`<br>`F29:602–627`<br>`Stage 2:75、109–128、145–149、234–238、440`<br>`REPORT_CL133.md:35`<br>`base_dataset_provenance_cl133.py:1000–1018`<br>`CL82_REPORT.md:65、273`<br>`eligibility_v1_0_1.py:217–253`<br>`cl78_window_counts_v2.py:238–256`<br>`11.21 所列写入器、资格函数和窗口键代码，完整 SHA 见末表` | “凡是要按原生方式重算新 H5 记录的工具，都绑定 651d3030”<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:125` |

## 10. 披露清单

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **10.1** 时间与选择 | `DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149–152`<br>`response_fable52/RESPONSE_ROUND26.md:25`<br>`RULINGS_2026-11-19_1304_reasks_and_must_verification.md:12–14`<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23–28`<br>`RULINGS_2026-11-19_2115_round27.md:39` | “不改变留出集的主终点与关键次要终点”<br>`RULINGS_2026-11-19_2115_round27.md:39` |
| **10.2** N6 收益集中 | `PACKET_ROUND27.md:21`<br>`response_fable52/RESPONSE_ROUND26.md:55` | “keeping the aggregation denominator fixed, reduced +5.118 mm to +0.264 mm.”<br>`PACKET_ROUND27.md:21` |
| **10.3** 只留出录制 | `PACKET_ROUND27.md:27`<br>`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:24–28`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:238`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:248` | “Of the 86 dates, 44 occurred in predictor training and 29 in development.”<br>`PACKET_ROUND27.md:27` |
| **10.4** 未做的实验和分解 | `PACKET_ROUND27.md:68`<br>`RULINGS_2026-11-19_2115_round27.md:15–23`<br>`RULINGS_2026-11-19_2115_round27.md:27–32`<br>`RULINGS_2026-11-19_2143_erratum02_items_adopted.md:17` | “无论在 dev 上还是在留出集上都不做，在论文中披露。”<br>`RULINGS_2026-11-19_2115_round27.md:32` |
| **10.5** 名义带的限制 | `RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25–27`<br>`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–37`<br>`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:214–225`<br>`10:47 记录:19、25`<br>`CL389:50`<br>`F29:353–367`<br>`Stage 2:218–225`<br>`cl259_run.py:11`<br>`cl259_core.py:29`<br>`DESIGN_CL290_v0_1.md:59–60`<br>`10:47 记录:19、29`<br>`CL389:58`<br>`F29:581–587`<br>`Stage 2:218–223` | “名义、对这些对比未验证”<br>`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25` |

## 11. 第 29 轮裁定与实施条款

| 草稿条目 | 来源 file:line | 原文短摘（所出行） |
|---|---|---|
| **11.1** O1 训练集双门校准表 | `10:47 记录:19、20`<br>`CL389:40`<br>`F29:51–61` | “No ruling authorizes a new nuPlan arm; WOMD's W3 does not.”<br>`F29:52` |
| **11.2** O2 已核清 | `cl259_run.py:387`<br>`cl259_run.py:404–405`<br>`cl259_core.py:193–195`<br>`RULINGS_2026-11-19_2126_matching_unit.md:48–50`<br>`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:229` | “np.isfinite(s_[te]) & (s_[te] > ch['tau'])”<br>`cl259_run.py:387` |
| **11.3** O3 N6-1se 的单位、选择与配对点值 | `10:47 记录:19、21`<br>`CL389:41`<br>`F29:79–95、101–105`<br>`策略登记:145–154、164` | “SE. s is the standard deviation of the m day means with denominator m − 1; SE = s/√m, in mm.”<br>`F29:83` |
| **11.4** O4 五分位的来源、归格与封存 | `10:47 记录:19、30`<br>`CL389:42`<br>`F29:117–135`<br>`策略登记:149（第 7 型）` | “If cutoffs coincide, the quintiles between them are empty and shown as empty, not re-split.”<br>`F29:123` |
| **11.5** O5 两张难度表的显示门槛 | `10:47 记录:19、30`<br>`CL389:43`<br>`F29:30–36、157–166`<br>`Stage 2:323（B5 的先例）` | “No merges of any kind, whether of adjacent quintiles or of L bands.”<br>`F29:162` |
| **11.6** O6 全 dev 五折终拟合及其读取边界 | `10:47 记录:19、30、55`<br>`CL389:44`<br>`F29:185–196、198–213、220`<br>`C29:63`<br>`策略登记:40、145–154、164、209`<br>`cl259_run.py:100–103、211–233`<br>`cl243_core.py:43–61`<br>`cl244_core.py:22–25` | “The selected parameter values themselves. They leak performance: a threshold of +∞ reveals that no acting row had U above the abstention row's zero.”<br>`F29:211` |
| **11.7** O7 B1 的同窗秩回归 | `10:47 记录:19、30`<br>`CL389:45`<br>`F29:231–244` | “Minimum n. With p retained columns, the adjusted correlation needs n ≥ p + 2. n = p + 2 computes; fewer gives NA.”<br>`F29:243` |
| **11.8** O8 锚点自车速度三档表 | `10:47 记录:19、22`<br>`CL389:46`<br>`F29:263–271`<br>`F29:30–36` | “Missing v0. Non-finite v0 goes to an "unavailable" row with counts only.”<br>`F29:265` |
| **11.9** O9 主终点和关键次要终点的论文句 | `10:47 记录:19、23、53`<br>`CL389:47`<br>`F29:287–306`<br>`Stage 2:219–223、234、237–238` | “Values are printed with their sign to three decimals, and comparisons use unrounded values.”<br>`F29:304` |
| **11.10** O10 P_diff 在留出集的排序精度 | `10:47 记录:19、30`<br>`CL389:48`<br>`F29:316–322`<br>`F29:30–36` | “Undefined. A constant variable gives NA.”<br>`F29:320` |
| **11.11** O11 三臂对原生 S0 的总收益 | `10:47 记录:19、24`<br>`CL389:49`<br>`F29:337–343` | “Choice: A — show C-med − S0, N6 − S0 and S − S0. Points only: per system and mean, with counts. No band, no four-case reading, no comparison with Δ.”<br>`F29:337` |
| **11.12** O12 N6 − M1 与 M2 − C-med 的固定读法 | `10:47 记录:19、25`<br>`CL389:50`<br>`F29:353–367`<br>`Stage 2:218–225`<br>`cl259_run.py:11`<br>`cl259_core.py:29`<br>`DESIGN_CL290_v0_1.md:59–60` | “Bands. Computed on paired daily differences. For the three-system mean, average the daily contributions before resampling.”<br>`F29:359` |
| **11.13** O13 难度 × L 格内的量与分母 | `10:47 记录:19、26`<br>`CL389:51`<br>`F29:386–400、403–405`<br>`F29:30–36、157–166` | “Three-system value. The arithmetic mean of same-labelled cells, NA if any system is NA or suppressed. Note that quintile membership differs by system.”<br>`F29:398` |
| **11.14** O14 独立冻结及 7b 凭据清单 | `10:47 记录:19、30、38`<br>`CL389:52、72`<br>`F29:420–444`<br>`Stage 2:424–430、440`<br>`策略登记:207–209` | “Neither the freeze nor any filename is unlock approval.”<br>`F29:444` |
| **11.15** O15 缺带、退化与不可计算 | `10:47 记录:19、30`<br>`CL389:53`<br>`F29:454–470`<br>`Stage 2:218–223、237、259` | “Both missing. Point and both reasons only.”<br>`F29:463` |
| **11.16** O16 候选池与强制弃权的分母 | `10:47 记录:19、27`<br>`CL389:54`<br>`F29:484–496`<br>`C29:197–199（条件零投影率）` | “Zero projection. The bin is non-empty and the projection is exactly 0.0 in float64, including −0.0, with no tolerance.”<br>`F29:488` |
| **11.17** O17 B1 的两组未调整参照 | `10:47 记录:19、28`<br>`CL389:55`<br>`F29:510–515`<br>`F29:30–36`<br>`PACKET_ROUND27.md:54` | “No differences. No difference is computed between the columns.”<br>`F29:513` |
| **11.18** O18 四个暴露指标的边际报告 | `10:47 记录:19、30–33、38`<br>`CL389:56、65、72`<br>`F29:529–539`<br>`C30:124`<br>`F30:193（仅联合计数与原有日期表）`<br>`Stage 2:240–241` | “Order. The full eligible set is reported first.”<br>`F29:530` |
| **11.19** O19 M2 的跨车日供体选择 | `10:47 记录:19、30`<br>`CL389:57`<br>`F29:555–566`<br>`cl259_core.py:243–255`<br>`cl240_core.py:19、101–118`<br>`cl259_run.py:100–106`<br>`DESIGN_CL290_v0_1.md:60` | “Reuse. Donors may be reused. Report the number of distinct donors and the maximum uses.”<br>`F29:562` |
| **11.20** O20 车日间分配差别 | `10:47 记录:19、29`<br>`CL389:58`<br>`F29:581–587`<br>`Stage 2:218–223` | “Unavailable band. O15 applies.”<br>`F29:585` |
| **11.21** O21 整份 H5 重建与逐键对账 | `10:47 记录:19、30`<br>`CL389:59`<br>`F29:602–627`<br>`Stage 2:75、109–128、145–149、234–238、440`<br>`REPORT_CL133.md:35`<br>`base_dataset_provenance_cl133.py:1000–1018`<br>`CL82_REPORT.md:65、273`<br>`eligibility_v1_0_1.py:217–253`<br>`cl78_window_counts_v2.py:238–256` | “No key is duplicated or missing.”<br>`F29:619` |

## 来源文件与 SHA-256

T5 为 `D:\Codex\2026-10-23\task-5`。下表 1–70 为 v0.3 绑定表原有摘要，保留原相对路径及 NL 绝对路径。本轮重算的 §1 输入、派发与补查源码见后表。

| 序 | 本地文件 | 实测 SHA-256 |
|---:|---|---|
| 1 | `cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md` | `5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf` |
| 2 | `cl236_followup_registration_drafts\RULINGS_2026-11-17_0031_backup_repo_and_three_items.md` | `214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d` |
| 3 | `cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` | `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4` |
| 4 | `cl265_womd_addendum04\RULINGS_2026-11-18_2250_three_confirmations.md` | `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9` |
| 5 | `cl323_verify_audit_musts\RULINGS_2026-11-19_1304_reasks_and_must_verification.md` | `09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0` |
| 6 | `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` | `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e` |
| 7 | `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` | `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301` |
| 8 | `cl363_rulings_round27\RULINGS_2026-11-19_2115_round27.md` | `7546d378aba821f25c72028255e966d3536e0e68376802cb7648a10299eea5ec` |
| 9 | `cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2126_matching_unit.md` | `5ef13900fe31b9885b4974bf925c0fe8d3d00f0b05b4ec98a87779dfba9d3257` |
| 10 | `cl364_rulings_round27_matching_unit\ERRATUM_01_rulings_2115_2126_reviewer_additions.md` | `a7f491c5e910b4b0b7c79c35650168dbd2c21cce7d01bd3147ed8a94ca81be97` |
| 11 | `cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2139_erratum01_items_adopted.md` | `bb3ce7673283cc42e7afd8a6abbe835c48f9a19338376ce1fd589632dffcdf85` |
| 12 | `cl364_rulings_round27_matching_unit\ERRATUM_02_more_reviewer_additions.md` | `40c9153830fcae468907e87906efecc7caba33af6f7a590af171116365267464` |
| 13 | `cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2143_erratum02_items_adopted.md` | `04a1edcb9269cfb80d0e834e059089f06de96d7d93628f0183fd4ee376796c91` |
| 14 | `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| 15 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| 16 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md` | `1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712` |
| 17 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md` | `6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef` |
| 18 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md` | `91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f` |
| 19 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` | `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc` |
| 20 | `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md` | `87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac` |
| 21 | `cl244_correction_cheap_spi_ensemble\SPEC_CL244_v1_0.md` | `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef` |
| 22 | `cl244_correction_cheap_spi_ensemble\REPORT_CL244.md` | `69b7c0576744bed5f03262f6dcd5af02649049b993cef60de90aec848b099a49` |
| 23 | `cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_1.md` | `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154` |
| 24 | `cl253_swap_information_final_and_cg_f1\REPORT_CL253.md` | `45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540` |
| 25 | `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` | `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254` |
| 26 | `cl259_direction_prior_selection_controls\AMENDMENT_01_CL259.md` | `bffa1dc5f0a60a5ed559d3180f6ace9e697dfc6edba8987ef5e3c5ce09d9e6eb` |
| 27 | `cl259_direction_prior_selection_controls\AMENDMENT_02_CL259.md` | `2f69d45d3096773cc091b16a7b294f9e5510710c2de4ddb969080f4b2cd2ef69` |
| 28 | `cl259_direction_prior_selection_controls\CODE_FREEZE_CL259.md` | `e6cfbd9bad1329f9ea07665b65f5ec4f3986f9256f7b0d081638ad36ef6129a2` |
| 29 | `cl259_direction_prior_selection_controls\REPORT_CL259.md` | `0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37` |
| 30 | `cl290_own_swap_override\DESIGN_CL290_v0_1.md` | `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665` |
| 31 | `cl290_own_swap_override\SPEC_CL290_PART1_v0_1.md` | `5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6` |
| 32 | `cl290_own_swap_override\SUPPLEMENT_01_CL290_PART1.md` | `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd` |
| 33 | `cl290_own_swap_override\part1\CODE_FREEZE_CL290_PART1.md` | `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3` |
| 34 | `cl290_own_swap_override\part1\REPORT_CL290_PART1.md` | `16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0` |
| 35 | `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` | `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9` |
| 36 | `cl298_womd_one_forward_port\SPEC_CL298_v0_2.md` | `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487` |
| 37 | `cl298_womd_one_forward_port\CODE_FREEZE_CL298_v3.md` | `83e952e98ef3cd8101a5f37bf1e2ae476c0937d364daeafa73c3c844fdf5b33c` |
| 38 | `cl298_womd_one_forward_port\REPORT_CL298.md` | `8371a071a31dc48d6e95e2ec8e7a0d7753a69eeeac871bb89c2830ded4194739` |
| 39 | `cl254_training_split_bias\SPEC_CL254_v1_1.md` | `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb` |
| 40 | `cl254_training_split_bias\REPORT_CL254.md` | `b0e80f726d0e209629aeb7a31ce1ad296714a2082088a37d76d08a8f9621651d` |
| 41 | `cl335_external_view_round26\PACKET_ROUND26.md` | `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0` |
| 42 | `cl335_external_view_round26\response_codex\RESPONSE_ROUND26.md` | `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb` |
| 43 | `cl335_external_view_round26\response_fable52\RESPONSE_ROUND26.md` | `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0` |
| 44 | `cl362_external_view_round27\PACKET_ROUND27.md` | `9022640097e2ebb1e580eef1ca77b32843aab6a50507ac3f1159be9d372c31e1` |
| 45 | `cl362_external_view_round27\response_codex\RESPONSE_ROUND27.md` | `f6dfa05b0152bd584f35b5263a1f78acb86ee1dd4ce83aedd458a9b5cef85372` |
| 46 | `cl362_external_view_round27\response_fable52\RESPONSE_ROUND27.md` | `7ae5ba48de47cb9fb645d2e52bff873d8f42422f1d45ec0dd0d0d4473ce0e48c` |
| 47 | `cl234_prereg_drafts_before_cl231_results\POLICY_ADDENDUM_05_DRAFT_v0_1.md` | `5a819ce91b11107e15048525559ae12adc1e4b32e6012eb3c99346580017a540` |
| 48 | `cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` | `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493` |
| 49 | `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` | `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c` |
| 50 | `cl365_draft_heldout_registration_v0_2\inputs\INDEX_SNAPSHOT_2026-11-19_2147.md` | `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457` |
| 51 | `cl365_draft_heldout_registration_v0_2\inputs\LEDGER_SNAPSHOT_2026-11-19_2147.md` | `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319` |
| 52 | `cl259_direction_prior_selection_controls\code\cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| 53 | `cl259_direction_prior_selection_controls\code\cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` |
| 54 | `cl259_direction_prior_selection_controls\code\cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` |
| 55 | `cl259_direction_prior_selection_controls\code\cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` |
| 56 | `cl259_direction_prior_selection_controls\code\cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` |
| 57 | `cl259_direction_prior_selection_controls\code\cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` |
| 58 | `cl259_direction_prior_selection_controls\code\cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` |
| 59 | `cl259_direction_prior_selection_controls\code\cl247_core.py` | `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db` |
| 60 | `cl259_direction_prior_selection_controls\code\cl248_core.py` | `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de` |
| 61 | `cl259_direction_prior_selection_controls\code\cl248_run.py` | `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9` |
| 62 | `cl259_direction_prior_selection_controls\code\cl253_core.py` | `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2` |
| 63 | `cl259_direction_prior_selection_controls\code\cl253_run.py` | `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f` |
| 64 | `cl259_direction_prior_selection_controls\code\cl259_core.py` | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` |
| 65 | `cl259_direction_prior_selection_controls\code\cl259_run.py` | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` |
| 66 | `cl298_womd_one_forward_port\exec\code\cl298_core.py` | `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6` |
| 67 | `cl365_draft_heldout_registration_v0_2\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md` | `88099186c9071d7d91811678457c23748390ad836500e91419439cf8f306ca71` |
| 68 | `cl364_rulings_round27_matching_unit\ERRATUM_03_heldout_one_recording_per_day.md` | `3f9d143e7a83235aa09a410ec2cd9d4daf3f0dd35a1a61f92812d7426e21d5d8` |
| 69 | `cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md` | `0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff` |
| 70 | `cl367_review_exposure_test_design_v0_3\out\REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md` | `8d4c31ee4a56d440ae56f42ea8fdda2bd941a2d58fe3f1d8fb3692a24f70bbf9` |

## 本轮派发、直接输入及补查文件（本机重算）

| 路径（以 T5 为根，盘符开头者为绝对路径） | SHA-256 |
|---|---|
| `cl392_draft_heldout_registration_v0_4\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_4.md` | `8bb95ef8eda13557500451e0d4b8ac5e88c3f39c1cfef6f7f848b522ba913e63` |
| `cl365_draft_heldout_registration_v0_2\out\HELDOUT_ROUND2_REGISTRATION_v0_3_DRAFT.md` | `142013f3510e29b976893e76c874c63b1b7c810fa6a9382d3d7d02bb02699f12` |
| `cl365_draft_heldout_registration_v0_2\out\BINDINGS_HELDOUT_ROUND2_v0_3.md` | `fe0ce669173a9b849231f536e5711685f6ba49567b845ae2b710660888cc007e` |
| `cl365_draft_heldout_registration_v0_2\out\OPEN_ITEMS_HELDOUT_ROUND2_v0_3.md` | `4ee5e4e52098e5bda6a88359edd35ba1c56355d64e409f1efd30da5450762496` |
| `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` | `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23` |
| `cl389_reading_rounds_29_31\READING_ROUNDS_29_31.md` | `6d02433045af209aebec1ef83af1250ef3cbc324091f3a53aee282868ed0b575` |
| `cl370_gate_cl365_v0_3\GATE_RECORD_CL365_DRAFT_v0_3.md` | `bc445dc35782c3f16dada260f44e4b5c43f68167d2ae1717de911263371a61c9` |
| `cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2246_erratum03_confirmed.md` | `e318789315f576e34185998815819887110177ef59782a0f4f1a39cc2a39f86d` |
| `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND29.md` | `48d9240e7c61cb718c8a9a84a8edef97e22b969bb5215034ff9e6ea743e8c92e` |
| `cl387_external_view_rounds_29_31\response_codex\RESPONSE_ROUND29.md` | `feb73c5dce42448facadf67f920c5f5e7ea6e2a3111b5f18913214a540595ff3` |
| `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND30.md` | `88307c53c8386388eff638a228a6ffc3095158f550c4bf4f5b0a842e49bded3d` |
| `cl387_external_view_rounds_29_31\response_codex\RESPONSE_ROUND30.md` | `36d0ec111620d2ad0f0ff931da73e8301257c1802d5b80419819fb910a0f12e8` |
| `cl259_direction_prior_selection_controls\code\cl259_core.py` | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` |
| `cl365_draft_heldout_registration_v0_2\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md` | `88099186c9071d7d91811678457c23748390ad836500e91419439cf8f306ca71` |
| `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| `cl259_direction_prior_selection_controls\CODE_FREEZE_CL259.md` | `e6cfbd9bad1329f9ea07665b65f5ec4f3986f9256f7b0d081638ad36ef6129a2` |
| `cl290_own_swap_override\DESIGN_CL290_v0_1.md` | `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665` |
| `cl259_direction_prior_selection_controls\code\cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `cl259_direction_prior_selection_controls\code\cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` |
| `cl259_direction_prior_selection_controls\code\cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` |
| `cl259_direction_prior_selection_controls\code\cl259_run.py` | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` |
| `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py` | `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` |
| `cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py` | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` |
| `cl86_training_gate_prep\sevena\cl78_window_counts_v2.py` | `c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9` |
| `cl82_dev_v1_evidence\CL82_REPORT.md` | `3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656` |
| `cl133_dev_to_241_and_783\REPORT_CL133.md` | `8d1bbe7858178109c48bfffeadc0242116b5c7b6c417f31341a67490f3ca419b` |
