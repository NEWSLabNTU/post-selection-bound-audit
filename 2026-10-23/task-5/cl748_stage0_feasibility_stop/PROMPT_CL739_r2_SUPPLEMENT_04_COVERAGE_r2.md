# CL739 r2 补充 04 r2（取代未发的 r1）：阶段 0 判两项策略的第二族都不可行之后——覆盖界的复算与“同一录制任意两窗”一版（无标签）

级别 1 - 写错的代价是论文用来回应对立解释的覆盖界算错或口径不清；恢复途径是无标签、可重算，审查方用自己的脚本对照。
Action: run [同 CL739 r2，底为 v1.2 部署包 C04]
写于 2026-11-28 22:57，审查方（读交接 CL744 [C01] 后的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `WALK_SUPP07_QUANTITIES.md` [C03] 的 Claude Code 会话。r1 没有发出，作废：它第 1 节第 3 项把等效样本的方向写反了（审查方的错，更正见 [C11]）；本版改了第 3 项，并加第 7 项（数据结构表）。

发送条件：负责人把本补充发给你，即批准你照做。子代理与工作流可用，结论由你保存的脚本复核后才进交付。

## 0 现在的状态（先读）

- 你的阶段 0 一页说明 [C05] 已由审查方重算：P_del 与 G_direct 的第二族都不可行（签字页 [C06]，负责人 22:40 裁定 [C07]）。**第二族的任何运行都不做**。
- 第一族各阶段照常准备；v1.3 的最终冻结仍等补充 07（它的结构已改：覆盖界为主读数，协方差只留排位作次要，不要比值与名义带，见 [C07]）。补充 03 走查里与比值、名义带有关的实现不要做。
- 起始时间用 `anchor_us` 的口径，审查方确认，不必重算。

## 1 要算的量（全部无标签：只用特征表、对象编号表与评估窗口结构）

总体：两窗（或各窗）都有派生表的可替换窗口，按推导 v1.2 第 2 节第 1、2 项的口径 [C08]。级别：槽位条目（窗口, 槽位对象）、候选条目（窗口, 候选对象）、动作对条目（窗口, 槽位对象, 候选对象）。

1. **相邻版**：条目总数；在相邻窗口里有同一身份（同一角色）的条目数与份额（精确计数，一个条目只算一次）；另报 2 × 成对数 ÷ 条目数这一上界，应与审查方的 3.52%、0.94%、0.27% 相同 [C09]。
2. **同一录制任意两窗版**：在同一段录制的另一个可替换窗口里有同一身份（同一角色）的条目数与份额。这是最宽的上界。
3. **等效样本**（取代 r1 的写法）：对每个级别，在“同一身份在其出现的各窗口里收益完全相关、不同身份之间独立”的假定下，精确算等效样本 n_corr = (Σ w)² ÷ Σ_k (身份 k 的权重和)²；另算条目之间都独立时的 n_ind = (Σ w)² ÷ Σ w²；报两者与 n_corr ÷ n_ind。身份为（录制, 对象, 角色），动作对为（录制, 槽位对象, 候选对象）。权重 w 用第 4 项的训练权重，另报一版等权。再报每个身份占几个条目的分布（1、2、3、…个条目的身份各有多少）。任意两窗版用全部同录制的窗口；相邻版只把相邻窗口里的同一身份连起来（相邻链上的条目算一个身份）。
4. **训练权重**：每个条目的权重取训练时的权重（`core.py` 训练表的权重，窗口份额再分给本窗的条目 [C10]）；第 1、2 项的份额也各报一个加权版。
5. **时间间隔**：相邻对的间隔分布（最小、四分位、最大），分三个总体：全部相邻对、两窗都有派生表的相邻对、有共同槽位对象的相邻对；任意两窗版另报“有共同对象的两窗”的间隔分布。
6. **身份是否跨窗口持续**：从代码与缓存元数据说明 `slot_ids`、`cand_ids` 是什么（是否为同一日志内持续的轨迹编号），并给一个无标签的证据（例如出现在两个及以上窗口的身份个数）。若编号只在单个窗口内有效，覆盖界就失去意义：这时停下报告。
7. **数据结构表**（负责人 22:56 第 4 条 [C11]）：另出一页 `records/DATA_STRUCTURE_DEV_EVAL.md`，无标签，以后设计任何对照前先读：城市、车日、录制、评估窗口、可替换窗口的个数；每个车日几段录制、每段录制几个窗口（分布）；窗口间隔（三个总体，同第 5 项）；每窗槽位数、候选数 L_w 的分布；三个级别的条目数；第 1–3 项的覆盖与等效样本摘要；对象编号的来源与持续性（第 6 项）。每个数注明来源文件。

## 2 交付

- 脚本（路径与 SHA-256）、原始输出、`records/COVERAGE_STAGE0_REAL.md`（每个数注明来源文件与总体）、`records/DATA_STRUCTURE_DEV_EVAL.md`。
- 停下。

## 3 约束

- 不读任何收益或标签表；不做第二族运行；不改 v1.3 已有代码的行为（新脚本放在 `tools/` 之类你自己的目录）。
- 与审查方的相邻版上界不一致时，先查原因再报，不改口径去凑。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\WALK_SUPP07_QUANTITIES.md | 17e1ca9452126b16e03475bc8df010d3a2ef4ee0ec608174c4f0d782abd515fb
C04 | exec | T5\cl224_policy_label_variants\remote\deploy_v1_2_cl224.tar | 5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\STAGE0_REAL_NOTE.md | fa4b51195e748e615f1bf301c2584728ef26517044162f32daf2b41646950574
C06 | sha | T5\cl748_stage0_feasibility_stop\FEASIBILITY_PAGE_STAGE0_FAMILY2.md | 0b65f82e435a6e1c51ebb70173581d5525c10d9003a376a4e17a2a5227c6f02d
C07 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2240_stage0_stop.md | 21a308aff27ece44aad41173b5c2b94e90357ef4cfd360c21f4b144a2a5a11dd
C08 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C09 | sha | T5\cl748_stage0_feasibility_stop\check_stage0_coverage_run1.txt | eb3db104c6c9ea4a0fcc225d6bef3587b7615c8657853c80795f1ea108145c3b
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\core.py | 460 | contains "share = dev.win_share[dev.repl_eval[wins]]"
C11 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2256_signature_and_corrections.md | 51bd3b11cb5dbb0793646be9ae2bdd4f2543c0e42c6bf84cd1c9498168f1cc49
```
