# CL744 交接：植入信号灵敏度对照——补充说明 05/06 已冻结，第 63 次推送待复审后发出，v1.3 与阶段 0 在执行中

级别 1 - 写错的代价是新会话按错的状态把关推送复审、写 PUSH63_DONE 或把关阶段 0，多一轮或让阶段 0 在规则公开前算数；恢复途径是回到本文件点名的原文件重读，PUSH63_DONE 只在核过推送克隆之后写。
Action: none
写于 2026-11-28 21:33，审查方（写出 `cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md` 的审查会话），skills 发布 `T5\cl635_skills_release_active`。收件：新开的审查会话。原因：本会话已很长（经过一次压缩），负责人 21:31 建议新开会话，Codex 对 CL743 的答复直接发到新会话。

## 0 先做什么

1. 调用 research-core；读假设与推理台账末尾自 2026-11-28 19:38 起的各条，再读研究日志第 138、139 节，再读本文件。
2. 读第 2 节的裁定记录与第 3 节的文件，至少：05 冻结版 [C01]、06 冻结版 [C02]、推导 v1.2 [C03]、21:22 更正记录 [C04]、CL743 复审派发 [C05]、CL739 r2 [C06] 与其补充 01 [C07]。
3. 本机文件走设备桥；名字含 sealed 的文件夹不打开（本线的封存概率在那里，结果出来之前只给摘要）。

## 1 现在的状态

- **补充说明 05 冻结**（[C01]，负责人 19:53 签字），第 62 次推送已公开（提交 481a354b…，20:18:43，把关记录 [C08]）。审查方故意没写 PUSH62_DONE。
- **补充说明 06 冻结**（[C02]，负责人 21:11 签字）：第二族改为每个 (抽次, 录制, 角色) 一个独立的均匀置换、窗内取诱导双射；可行性按策略判（P_del 看槽位；G_direct 看槽位与候选）。推导 v1.2 [C03] 同时签字。两轮 Codex：CL740 REVISE（共用置换时联合分布不同，7/24 对 1/4）→ 改 v0.2 → CL741 CONFIRMED（把关记录 [C09][C10]）。冻结前增量走查与证据清单 [C11][C12]。
- **第 63 次推送没有发**：派发 [C13]（标题“CL742”，与另一会话的 `cl742_cl715_s21_stop_ruling` 撞号，按路径区分），清单 8 个文件。负责人 21:22 说“推送照发”，又决定先发一轮 Codex 复审 CL743 [C05]。
- **CL739 r2** [C06]（v1.3 代码 + 阶段 0，新 Claude Code 会话）负责人已派发；补充 01 [C07]（加报相邻窗口重合分布、用期望 S₂ 核对实现）待他发给同一会话。阶段 0 在真实无标签输入上的那次，要等 `T5\cl740_family2_construction_amendment\PUSH63_DONE.md`。

## 2 本会话里负责人的裁定（原话在各记录里）

- 19:53 [C14]：两份照确切字节签字、三项确认都同意；Wayformer 与 MTR 的第一轮策略拟合排在本对照读数之后；第二族可行性的推导形式在阶段 0 的数出来之前另写并留时间戳。
- 20:30（他的推导，记在 06 第 0 节）：05 原构造进出一次约三分之一换替身。
- 21:11 [C15]：06 v0.2 与推导 v1.2 照确切字节签字；CL739 r2 可发；界线约三成不是一半；阶段 0 若判 G_direct 不可行，先报数、停下讨论，不直接写成局限。
- 21:22 [C04]：推送照发；精确保持率 (n − e)/(n + e)（交并比），极限 1/3；21:11 记录不重冻，更正写在下一份文件；阶段 0 加报重合分布（若执行方认为是新增读数，先说明再定）。

## 3 待办（按次序）

1. **把关 CL743 的答复**（Codex 写 `T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md`，第一行三选一）。按 research-gatekeeping-discipline 第 1 节独立判断：哪些成立、哪些是工程枝节。若要改推送内容，改的是新文件与新清单，派发换新文件名；已签的 06 与推导 v1.2 不改字节，必要的更正进下一份文件。
2. 负责人发推送后，把关推送回报：在 `verify` 克隆里读 `git log -1`、逐行 `sha256sum -c`；通过后写 `PUSH63_DONE.md`（写明 06 冻结版与推导 v1.2 的摘要，过 commit_gate）。这是 CL739 r2 阶段 0 真实输入那次的条件。
3. 把关 CL739 r2 的交付（v1.3 代码、验收计划、冻结记录候选、合成演练、阶段 0 输出）：按推导 v1.2 第 4 节的整数式重算 κ；用补充 01 的期望 S₂ 核对实现；P_del 与 G_direct 分别写可行性签字页。**G_direct 若不可行：报数，停下与负责人讨论（21:11 第 4 条），不写成局限。**
4. v1.3 最终差异送 GPT 一侧一次；v1.3 冻结与下一次推送——这次推送要带上 21:22 更正记录 [C04]（负责人定的“下一份文件”）；然后签发新格式解锁（点名表头 SHA、05 与 06 冻结版、v1.3 冻结记录、分策略可行性签字页）；再写运行派发（同一抽次工程失败可记原因重跑；阶段 3 结束前不读读数，凭会话扫描证明）。
5. 运行前补 pre-launch-gate 的两份文件（运行用的完整 WALK 与 EVIDENCE，以 [C16][C17] 与增量 [C11][C12] 为底）。

## 4 把关阶段 0 时要记住的数学

- 第二族下同时在场对象替身相同的概率 = 两窗口该角色对象集合的交并比（精确，见 [C04] 更正一与枚举 [C18]）。所以 S₂ 的期望可以从重合分布精确算出，κ 过半大致等于“相邻窗口加权交并比过半”，换掉的比例约在 30% 以内（n = 10–30 时界线 0.30–0.32，极限 1/3）。
- 推导 v1.2 假设 (a) 说过头：第二族替身不同的成对总有一个刚进出的对象，c_diff 两族相同是可能偏的假设；只影响 κ 的解释，不影响判法（[C04] 更正二）。
- 判法只用保持率；1/2 界与按策略的规则已冻结，不因看到数而改。

## 5 本会话的错（新会话别再犯）

- r4 起只推了对象集合不变的情形，五个版本、四轮复审都沿用；“保住 X”的构造要先在一般扰动下推 X。
- 06 v0.1 只证每个角色的边际就写“窗内分布与第一族相同”；05 里写“键”的地方没找全。
- 回复里把界线说成“一半”，又用近似式给出 ln2/2；负责人给了精确式。
- 台账时间两次没看钟就写；提交检查的“本地摘要”参数一次误用了设备上文件自己的摘要。

```claims
C01 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C02 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C03 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C04 | sha | T5\cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md | 9fd9bf89ce57fd38a55b5947347f6d27e96f452f1b12c8944f96dc2b16c40982
C05 | sha | T5\cl743_rulings_2122_corrections_and_review\DISPATCH_CL743_CODEX_REVIEW_PUSH63_PACKAGE.md | 62c9c56ba8ad0a48de52df68eb1a014974ade88395328196ecac03a1f9535c8f
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\PROMPT_CL739_v1_3_and_stage0_r2.md | 90f464938bed345dc055695228ac4bcc84958d6e579bd05b0e97a73f7c09f7d0
C07 | sha | T5\cl743_rulings_2122_corrections_and_review\PROMPT_CL739_r2_SUPPLEMENT_01.md | c11a4306ac4cdf25e1faf3d167f7f0bc2506962a34814293ea3ac268338875bf
C08 | sha | T5\cl738_push62\GATE_CL738_PUSH62.md | d699f63f03fc015c07a3a872fd9d708ea77ccef57858a8e53b7b1c03581241c1
C09 | sha | T5\cl740_family2_construction_amendment\GATE_CL740_CODEX_CHECK.md | 72c1022d3bed6aa17484b271b2be568f7d5af79b5bd1499330ac7ba578b80562
C10 | sha | T5\cl740_family2_construction_amendment\GATE_CL741_CODEX_CONFIRM.md | 7713b197a755a1227dd3d125b384bcfe4a1373bcbc8d0afbbddf0d5dfa2cb7b7
C11 | sha | T5\cl740_family2_construction_amendment\WALK_ADDENDUM06_DELTA_20261128.md | 26b3a3e78d1750232cdbce2727a2d5e9586e52471a96930f2bee855941ab5448
C12 | sha | T5\cl740_family2_construction_amendment\EVIDENCE_ADDENDUM06_DELTA_20261128.md | 5a23622698431ccbd5b37ce58ddfcd3bc2a675643b7c9245c67f67e178c2f4b9
C13 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\PROMPT_CL742_timestamp_push63.md | d4ad71063b039b41c2455dcc2b70ea0dfa8183827e15a70916006132372ec7db
C14 | sha | T5\cl737_rulings_1953_freeze_addendum05\RULINGS_2026-11-28_1953_three_items.md | 1de7245292fd921b91bfdd917b6e716a6d5222066a7a23600963f03721a9953c
C15 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\RULINGS_2026-11-28_2111_four_items.md | 165a448d8952c8dd628c614dd92864d519f72d744a8531f367934c0ce1c9de01
C16 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C17 | sha | T5\cl736_planted_signal_prelaunch\EVIDENCE_PLANTED_SIGNAL_20261128.md | 0e13e1f012300decdfb829db4ba32033f4309aa092b73b7e51b2d2a0ce81e17b
C18 | sha | T5\cl743_rulings_2122_corrections_and_review\exact_retention_check_run1.txt | cad2c6f0ad91de4667d468818458642a0774cf5aa721cee05b01d61d5d92bb87
```
