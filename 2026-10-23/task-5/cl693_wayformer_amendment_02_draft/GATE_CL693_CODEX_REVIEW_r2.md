# CL693 把关记录：修订 02 草稿 r2 的跨家族复审，修订草稿 r3，与“把跨模型的话做强”的两点（r2）

级别 1 - 写错的代价是修订条文带着会写出假句子的缺口去签字，或把一句站不住的强话写进登记；恢复途径是签字前对最后候选稿再复审一次。
Action: none
写于 2026-11-28 11:18，skills 发布 `T5\cl635_skills_release_active`。输入：复审文件 [C01]、被审的草稿 r2 [C02]、AutoBot 策略阶段报告 [C03]、策略阶段登记 [C04]、Wayformer 计划 [C05]。写入目标：本文件、草稿 r3 [C06]、一个读数脚本及输出 [C07]。下游：负责人定第 3 节的提案；之后出最后候选稿、复审、签字、推时间戳。可能的花费：无。

## 1 复审意见的判断

复审文件与报告的摘要本机重算与所报相同；复审全文读完，报告里的枚举脚本与输出没有逐行读。

| 意见 | 核对 | 立场 | 没选的做法 |
|---|---|---|---|
| 必改：一方 θ1 的带在 0 之上、另一方没有状态时，草稿既要点名又说不写句子；点值非有限时符号栏没有可填的选项 | 属实，r2 两处条文互相冲突 | 采纳：没有状态时先退出五格；θ1 的点名句对有状态的一方照写，另一方写不可用及登记的原因；符号栏加“不可用” | 没有状态时连点名句也不写；那样新模型 θ1 明显为正而 AutoBot 缺带时这件事不进正文 |
| 必改：端点恰等于 0 或 Δ 时，句子里的 across 会把“触到”写成“跨过” | 属实 | 采纳：统一写“含”，并写明端点相等算含 | 无 |
| 必改：“五项策略都没有超过 Δ”只在阳性对照做完且未通过时成立；必需拟合失败记未完成时推不出 | 属实，计划的阳性对照一行分了未完成与未通过 [C08] | 采纳：这句限定为做完且未通过的模型；AutoBot 一方直接写未通过 | 无 |
| 必改：披露段断言原登记按点值符号分类，而原表没有定义方向 | 属实，与草稿第 1 节自己的话矛盾 | 采纳：改为原表未定义方向，字面的符号比较并列展示 | 无 |
| 可改：第 3 格“大小不同”若指毫米数不同有反例（点值相同、各自的 Δ 不同） | 属实 | 采纳：改为相对各自的 Δ 大小不同 | 保留原句；会写出假话 |
| 可改：五格前写明双方都有状态；同侧条件加括号；“约一半”的条件写全；时点一条注明两道截止线出自计划 | 属实 | 采纳 | 无 |
| 81 种双方有状态的组合各落一格，无遗漏无重叠 | 取其脚本结果，我没有另行枚举 | 接受 | 无 |

四条必改都是会让某种状态下的固定句子写成假话或写不出的缺口，没有一条改变裁定的规则。草稿 r3 [C06] 已全部改入。

## 2 AutoBot 的带是否整体在 Δ 之下（负责人转来的第 1 点）

已核实，脚本从报告读出 [C07]：
- 四个 θ：三系统平均的带与十二条单系统带，上端都在 Δ 之下（设计页 r8 的脚本输出，旧主会话 10:51 条也核过）。
- 与论文主张更贴近的量是各登记策略的兑现收益 U，四个 θ 里只有 θ1 是 U。阳性对照所用的四项策略，三系统平均的 U 带上端都在 Δ 之下：G_direct [C09]、H_cv [C10]、P_del [C11]、R_swap [C12]；离 Δ 最近的是 H_cv，差 0.487 mm。
- 逐系统不是都在 Δ 之下：十二条单系统的 U 带里有三条的上端到了 Δ 或以上 [C13]。

## 3 提案（待负责人定）

我先前写“第一轮 θ 的跨模型比较分量很轻”就停下了，没有去找一句两方都分得开的话，这是我的差错：读法收紧之后该问的是哪个量在两方都分得开。

1. 在修订 02 里加一句固定的位置句，量取登记策略的兑现收益 U，按三系统平均的名义带对各自 Δ 的状态写：两方四项策略的带都在各自 Δ 之下时，写“两个模型里四项登记策略的兑现收益，名义带都在各自的 Δ 之下”；否则逐项照实写。各系统的值与带并列印出，并写明 AutoBot 有三条单系统带到了 Δ。理由：这是带分得开的陈述，说的正是“没有兑现到 Δ”，比方向句贴近主张。风险：Δ 在登记里是操作性参照，不是实际效应的门槛，这句话不能读成等价或可忽略；它与阳性对照用的是同一批策略：阳性对照没过说的是点值都没有超过 Δ，带在 Δ 之下是比它更强的陈述，但不是另一批证据，分量仍取决于第 2 条。
2. 让“没兑现”有分量，要有一项在同一套窗口、同一种带下确实超过 Δ 的读数。已核实的现状：登记的阳性对照取五项第一轮策略里 U 的最大值 [C14]，Wayformer 照同一策略族在本系统上重拟 [C08]；这个族在 AutoBot 上最大 0.53 mm。第二轮的臂（校准参照、一次前向规则、带先验的选择）是吸取弱选择器教训之后的构造，已登记在 Wayformer 的留出集读数里。候选做法（假设，未定）：把第二轮臂在开发集嵌套折上的读数登记为每个模型的灵敏度对照，与 Δ 比。它是否可行取决于终拟合的封存次序，这部分登记我还没有读，读完再给四段式的决定。

## 4 没有读的

复审报告里的枚举脚本与输出；留出登记与盲终拟合规格里讲开发集折内读数何时可见的各节；第二轮各臂的规格。

```claims
C01 | sha | T5\cl693_wayformer_amendment_02_draft\REVIEW_CL693_AMENDMENT_02.md | be858d1d51a1967f21b22da0e69e15b16cb57215910fd80003554126dbd3369a
C02 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r2.md | 431babeae31d0da7730d8cb8b27055ec7973c34177f367f7c690c16278194c84
C03 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C04 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | e45ab812dbf2e40458c657afeb77360fb85a91047d3e630c29604de46cb880a7
C07 | sha | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | 3cb19816f63457ab1ecb8e33fe9be4452bd3509459b67f970f480663ebc42513
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 36 | contains "必需拟合失败记未完成"
C09 | output | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | regex G_direct .*mean3_upper_minus_DELTA=-2\.278 mean3_below_DELTA=True | exactly 1
C10 | output | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | regex H_cv .*mean3_upper_minus_DELTA=-0\.487 mean3_below_DELTA=True | exactly 1
C11 | output | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | regex P_del .*mean3_upper_minus_DELTA=-3\.009 mean3_below_DELTA=True | exactly 1
C12 | output | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | regex R_swap .*mean3_upper_minus_DELTA=-3\.793 mean3_below_DELTA=True | exactly 1
C13 | output | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | regex SYSTEM_BANDS_REACHING_DELTA total=3 of 12 | exactly 1
C14 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 194 | contains "严格大于冻结的 Δ 才通过"
```
