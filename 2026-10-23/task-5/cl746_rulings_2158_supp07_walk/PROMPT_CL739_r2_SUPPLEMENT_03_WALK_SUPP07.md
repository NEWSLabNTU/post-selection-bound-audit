# CL739 r2 补充 03：为补充说明 07 走查——相邻窗口收益协方差能否全部由登记的运行算出（只读代码，不实现）

级别 1 - 写错的代价是补充 07 写进一项要多读一次真实收益表、或登记运行里根本算不出的量；恢复途径是本走查先于 07 草稿，07 冻结与推送早于任何真实收益读取。
Action: read-only
写于 2026-11-28 22:02，审查方（读交接 CL744 [C01] 后的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `ACCEPTANCE_PLAN_CL739_SUPP02.md` [C03] 的 Claude Code 会话。写入目标：只新建 `T5\cl739_v1_3_and_stage0_dispatch\records\WALK_SUPP07_QUANTITIES.md`。可能的花费：本机读代码；不连服务器也能做，要核服务器上的版本时只读。

发送条件：负责人把本补充发给你，即批准你照做。子代理与工作流可用；代理的结论要由你保存的脚本或 file:line 复核后才进交付，交付附代理工具调用的范围记录。

## 0 先说两件事

1. **第 63 次推送已核实**：`T5\cl740_family2_construction_amendment\PUSH63_DONE.md` [C04] 已写，旁边的 CLAIMS 回执是 PASS。按 r2 第 3 节第 5 条，阶段 0 现在可以在真实无标签输入上算保持率；这一步照 r2 做，与本走查并行，不受本补充影响。
2. **v1.3 的最终冻结要等补充 07**：负责人 21:58 定了做补充 07，且 07 的冻结与推送要早于任何真实收益读取 [C05]。07 若成立，它的量要由 v1.3 实现，所以 v1.3 冻结记录候选可以继续写，但不要定稿、不要提交冻结。

## 1 服务的论文句子

论文要能写：第一族（窗内独立置换）去掉了多少对象级的相邻窗口延续；第二族补回了其中多少（实测比值）。这些读数不进任何判据，也不改第二族可行性的判法。

## 2 要走查的量（定义是候选，只为走查用；正式定义在 07 里写）

对每个系统 s（三个）与每项策略：

- **表**：P_del 用删除表 Top-1（`Gdel[s, 0, ·]`，每个可替换窗口 14 个槽位）；G_direct 用替换表 Top-1（`D[s, 0, ·]`，每个可替换窗口 14·L_w 个 (槽位, 候选)）。只用背景，不加植入。
- **窗内中心化**：每个可替换窗口减去该窗口全部条目的均值（Gdel 为 14 个槽位，D 为 14·L_w 个）。
- **成对**：P_del 为阶段 0 槽位角色的成对（同一对象在相邻两个窗口都在槽位）；G_direct 为动作对一级（槽位对象 o 在两个窗口都在槽位，且候选对象 i 在两个窗口都在候选；即推导 v1.2 第 2 节第 5 项的联合口径 [C06]）。
- **量**：C = 全部成对上“两个窗口里该对象（或动作对）的替身所拿的中心化收益之积”的平均，成对等权。C_real 用恒等替身（真实表本身）；C_1,j 用第一族抽次 j 的替身；C_2,j 用第二族抽次 j 的替身；j = 1…19，不论 B 取几、不论第二族可行与否（替身只由置换定，无标签）。

## 3 要回答的问题（每条给 file:line 或保存的脚本输出）

1. 哪一个登记的运行里，未置换的真实收益表（D 与 Gdel，三个系统）在内存里，且与真实表逐字节相同？请从入口走到 `derive` 之后的那一行，分别对 G_direct 与 P_del 的恒等运行说明（我看到的是 `run_planted.py` 里抽次 0 只许第一族零档 [C07]，`planted.derive` 把 D 与 Gdel 都建出来 [C08]，并已在抽次 0 上计算背景窗内标准差 [C09]；请以你走查的全路径为准，我只看了这几行）。
2. 第 2 节的 C_real、C_1,j、C_2,j（j = 1…19，两项策略，三个系统）能否全部在该运行里，从那份内存中的表与无标签的置换算出：不另开标签表、不另加运行、不改该运行已登记的任何输出。说明要加什么（函数、大约行数）、时间与内存的估计（标明是估计）、输出写到哪里，以及怎样保证阶段 3 结束前不被读。
3. D 的 14·L_w 个条目与 Gdel 的 14 个槽位在可替换窗口上是否都有定义（`derive` 的有限性检查之外，有没有掩码或不合法的替换）？从代码或特征回答，不读标签。
4. 补充说明 05、06 冻结版或 v1.3 代码里，有没有与“在恒等运行里加算这些量”相冲突的条文或实现（例如读数穷尽的写法、恒等运行的逐字节核对、输出清单）？逐条列出。
5. 在合成输入上（以及阶段 0 在真实无标签输入上跑过之后），两项策略各有多少成对进入 C（无标签计数）。

## 4 停止与边界

- 任何一个量只能靠再读一次真实收益表、另加运行，或改动已登记运行的输出才能算：停下报告，不找变通（负责人 21:58 第 4 条 [C05]）。
- 只读代码与写走查文件；不实现、不改 v1.3 代码、不跑任何读真实收益表的命令。
- 不明白第 2 节的定义或不确定是否越界：先停下问。
- 交付走查文件，然后停下（阶段 0 的工作照 r2 继续）。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\ACCEPTANCE_PLAN_CL739_SUPP02.md | 82b0ac21637134870f287177767ecacd3ea148c4ef2493d5b64b4fd057697ffb
C04 | sha | T5\cl740_family2_construction_amendment\PUSH63_DONE.md | d2efe6e5a7087a034636d54ad540877dfe372252de13fd432be4c1554463a2bd
C05 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2158_supp07.md | 2161cb09e211a835d8497c70560ddf336b71ec36bb9d8e29955b612682140d3f
C06 | line | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | 28 | contains "G_direct 的动作对一级的联合保持率"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\run_planted.py | 216 | contains "draw 0 is the identity run: family 1, level 0 only"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\planted.py | 334 | contains "return {'header': lab['header'], 'D': D, 'Gdel': G"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\run_planted.py | 355 | contains "background within-window SD"
```
