# nuPlan 留出录制第二轮登记 v0.6 · 来源绑定

对应 `HELDOUT_ROUND2_REGISTRATION_v0_6_DRAFT.md`，落盘 SHA-256 为 `984a0d35c3da2377975a8d626cd366bcd09a6957cdecd078b46bf91ed2984808`。下表的正文行号从 1 起计，派发各条以编号 1–12 对应。

## 本轮条文依据

| 派发项 | v0.6 条款及行号 | 原文依据 |
|---|---|---|
| 1 · θ 的四个 mm 均值 | §1.6，33–35 | 派发 37；解决核对 29、76；Stage 2 70–73、234–247、259–263；Policy 115–119、182、185 |
| 2 · 各项输出的支持 | §1.6，31–52；§4.2，99 | 派发 38；解决核对 31、74–80；Policy 175–177、补充 01 13–17；v0.5 §§6.3–6.8、7.1–7.3、11.3–11.5、11.7–11.8、11.10、11.13、11.16–11.20 |
| 3 · 冻结日级实现的调用 | §4.2、4.5，99–107、115；§11.14，295 | 派发 39–42；解决核对 33、84–89；CL408 把关 45、58–59、65；stat_inference.py 23–28、50–59、84–91、131–219、225–260、266–311；Stage 2 247 |
| 4 · 四情形中的①和④ | §3.2、3.4，72、86、88–91；§4.4，113；§11.15，302 | 派发 43；解决核对 35、103–110；CL408 把关 46、60–61、65；Stage 2 218–223；stat_inference.py 252–260 |
| 5 · 未定义的 N6-1se | §1.6，32、36、38；§2.4、5.2–5.3、9.3，64、121–123、171；§11.3、11.6、11.14，205–209、221–224、288 | 派发 44；解决核对 37、117–119；CL408 把关 47；F29 79–95、101–105；Policy 147–152 |
| 6 · 固定英文的占位与表注 | §3.3–3.4，74、84；§11.12、11.15，268、302–310 | 派发 48；解决核对 39、93–101、114–115；CL408 把关 48；v0.5 64–83、244–252、286–290 |
| 7 · 接标签前的停止条件 | §1.6、2.1，42、56–58 | 派发 49；解决核对 41；CL408 把关 49；11:36 记录 18、31；12:19 记录 19；v0.5 117–119、195、292 |
| 8 · M2 按系统建图 | §1.5–1.6、2.1、5.1，25、40、42、56、119；§11.14、11.19，296、322–333 | 派发 53；解决核对 45–51；CL408 把关 50；12:19 记录 24–30；12:42 记录 12、17；F29 555–566；cl259_run.py 100–106、cl259_core.py 243–255、cl240_core.py 101–118 |
| 9 · Q4 的两族回退 | §1.6、3.2、4.2–4.5，33、72、99–115；§10.5、11.15，197、302–310 | 派发 57；12:54 记录 20–29；解决核对 55–68；CL408 把关 51–52、62–65；Stage 2 216–225；stat_inference.py 192–211 |
| 10 · 12:19 已裁定各项 | §2.1、6.3、8.2，58、135、161–163；§11.4、11.12、11.16、11.18，211、252、266、312、316–318 | 派发 61；12:19 记录 19；问题单 7–8、11、14–19、28；解决核对 5、19 |
| 11 · 暴露设计引用 | §1.1、8.2、9.5、10.3，17、161、175、193 | 派发 62；暴露设计 v0.6〈事实与分析域〉、〈范围与分块〉、〈判读、封存触发与终局〉、〈第四层：获批 7b 后的留出分层〉 |
| 12 · 版本与状态 | 文题、§0.1，1、5 | 派发 63；解决核对 27–41、131；CL408 把关 43–52 |

§1.6 表中第 31–35 行由解决核对第 76 行指派，第 36–40 行对应第 77 行，第 41–42 行对应第 78 行，第 43–47 行对应第 79 行，第 48–52 行对应第 80 行。第 52 行为表下的合成与显示规则。

## 继承的绑定

其余条款按相同节号回查 v0.5 绑定表〈正文条号与既有出处〉及其文件表。旧版提出的待裁定建议以本轮条文依据所列裁定为准。§11.21 提到的 7a 窗口计数代码见 v0.5 绑定表第 139 行。本轮未重核沿用条款的全部历史原件。

## 文件与可复核摘要

相对路径以 `D:\Codex\2026-10-23\task-5` 为根。派发、八份指定文稿及冻结统计实现均在动笔前按提供的 SHA-256 核对；辅助文件列本机摘要。暴露设计的草稿摘要定位本次引用，最终冻结版本与 SHA-256 由 7b 绑定。

| 文件 | 位置 | SHA-256 |
|---|---|---|
| CL408 派发 | `cl408_gate_exposure_v0_6_heldout_resolution\DISPATCH_CODEX_REVISE_HELDOUT_REGISTRATION_v0_6.md` | `025a1ac526678b7e0c6a039717110f022f2d718049350b88837dacae15a6ea42` |
| v0.5 正文 | `cl365_draft_heldout_registration_v0_2\out\HELDOUT_ROUND2_REGISTRATION_v0_5_DRAFT.md` | `9480c45f3110dc32ce0a0234a9d61a5d2e31caf98ac3da820890b5fcd1637977` |
| 解决核对（CL404） | `cl404_gate_exposure_resolution\RESOLUTION_HELDOUT_REGISTRATION_v0_5.md` | `4e847850ce5fb404fdacb96d1dc8f8b1a94a558563316b63293797ac13424e3f` |
| CL408 把关 | `cl408_gate_exposure_v0_6_heldout_resolution\GATE_RECORD_EXPOSURE_v0_6_AND_HELDOUT_RESOLUTION.md` | `acf5e55335dd29888a965613e213f7fbcc2019b160eae63cdfd500e5709ba556` |
| 12:54 记录 | `cl405_rulings_1254\RULINGS_2026-11-20_1254_Q4_Q10_Q11.md` | `1e4c682d551bdaaaa7d33992f8e3e5922276bb5a457b62e517ce77d170f546f3` |
| 12:42 记录 | `cl402_gate_womd_v0_13\RULINGS_2026-11-20_1242_two_items.md` | `27e1336ae54efd9d03b2960dc828640a4238e4af95837f875fc69b1b664b045a` |
| 12:19 记录 | `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` | `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15` |
| 问题单 | `cl398_gate_three_reviews\QUESTIONS_FOR_LEAD_2026-11-20_1204.md` | `07486342044f709265206f614b607b368f7fc151e6183b65b8e8cc38507c03d6` |
| 暴露设计 v0.6 草稿 | `cl393_draft_exposure_design_v0_4\out\EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md` | `1e3a11ff6b0b1f31f435c1ff1a4d07574f5658fcb1a4e45f56fafacdce0def6c` |
| 冻结日级实现 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` |
| v0.5 绑定 | `cl365_draft_heldout_registration_v0_2\out\BINDINGS_HELDOUT_ROUND2_v0_5.md` | `94dd44bf330887155b80159875bd7db2b3ae64f4595606a2dc4ceeb85938d53c` |
| v0.5 改动 | `cl365_draft_heldout_registration_v0_2\out\CHANGES_v0_4_to_v0_5.md` | `f1c1de85c0f6309d22ae198e58e429bb0255dcb6edddebe6e9e6cef77cdeabd7` |
| v0.5 待确认 | `cl365_draft_heldout_registration_v0_2\out\PENDING_CONFIRMATIONS_v0_5.md` | `fe6cae5c01e8b0a09de504406c147cc4879877765ba33426e92acf1ee948eac6` |
| Stage 2 | `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| Policy | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| Policy 补充 01 | `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md` | `1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712` |
| F29 | `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND29.md` | `48d9240e7c61cb718c8a9a84a8edef97e22b969bb5215034ff9e6ea743e8c92e` |
| 11:36 记录 | `cl396_rulings_six_items_and_gate_cl250_seed3\RULINGS_2026-11-20_1136_six_items.md` | `5e3a161a4e0c3e12dfac4d987f6c383582c2e966bcd00c1e952d0e6b7a2b1c5b` |
| 10:47 记录 | `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` | `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23` |
| cl259_run.py | `cl259_direction_prior_selection_controls\code\cl259_run.py` | `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291` |
| cl259_core.py | `cl259_direction_prior_selection_controls\code\cl259_core.py` | `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` |
| cl240_core.py | `cl259_direction_prior_selection_controls\code\cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
