# CL739 r2：策略流程代码 v1.3（补充说明 05 经补充说明 06 修改后的实现）与阶段 0（无标签）——写代码、合成演练、在真实无标签输入上算阶段 0；本派发不读任何真实收益

级别 1 - 写错的代价是 v1.3 的某条实现与冻结条文不符，或阶段 0 的数口径不对、第二族可行性判错，要多一轮；恢复途径是审查方逐行把关、按阶段 0 的计数独立重算，代码冻结前再做一次 GPT 一侧的最终差异审阅，真实读取另有运行派发。
Action: run [v1.2 部署包为底的新代码与阶段 0 脚本，见 C07]
写于 2026-11-28 20:53，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C25]。执行方：Claude Code，新会话。不使用多代理工作流、子代理或 workflow skill。本版取代 CL739 r1 [C27] 与其补充 01 [C28]，两份都没有发出，作废。

`T5` = `D:\Codex\2026-10-23\task-5\`。本机只写 `T5\cl739_v1_3_and_stage0_dispatch\`（另照先例追加 ssh_log）；241 上只写新建目录 `/home/thsxw/cl131/planted_signal_cl739/`（开工前 `test -e` 不存在）。

## 0 依据（先逐个核 SHA，不符就停）

| 文件 | 用途 |
|---|---|
| 补充说明 05 冻结版 `T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md` [C01] | **本派发实现的条文，全文读**；第 2–5 节与第 7 节逐条落实 |
| 补充说明 06 草稿 v0.2 `T5\cl740_family2_construction_amendment\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06_DRAFT_v0_2.md` [C26] | 第二族的新构造、第二族随机流、可行性按策略分开；**全文读**；它改的条文以它为准 |
| 第二族可行性的推导 v1.2 `T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md` [C02] | 阶段 0 保持率的计数口径（第 2 节）与判定式（第 4 节），全文读 |
| 负责人 19:53 裁定 [C15] | 冻结与先后 |
| 设计页 r6 [C03] | 背景；不是实现依据 |
| 走查 [C04] 与证据清单 [C05] | 标“未写”“待 v1.3”的各行就是本派发要补的 |
| v1.2 冻结记录 [C06] 与 v1.2 部署包 [C07] | v1.3 的底；“真实运行的前提与必须遵守的事项”一节照旧适用 |
| `T5\cl162_policy_pipeline_code\REPORT_CL162.md`、`T5\cl224_policy_label_variants\REPORT_CL224.md`、`T5\cl231_policy_stage_real_run\REPORT_CL231.md` | 合成规模运行方式（T8）、变体实现、首轮真实运行的命令 [C12] |
| 机时依据 [C13] 与上限组数 [C14] | B 的决定所用的名义工作量与组数，由脚本从原文件读，不手抄 |
| `T5\cl637_reviewer_tools_v4\scan_session.py` [C18] | 交付时的会话扫描与前提基础清单 |

## 1 第 0 步

1. 确认本派发旁边的 CLAIMS 回执以 `RESULT: PASS` 结尾、记的是你收到的字节的摘要；否则停。
2. 对我下面每一条理由，指出与之矛盾的文件或观察到的状态；有文件或原始输出支持的矛盾就停下报告，只是看法不同则不停。
3. 读完第 0 节标“全文读”的文件与 v1.2 的 `labels.py`、`core.py`、`run_pipeline.py`、`report.py`、`features_v1.py`，再动手。看不懂的条文停下问，不要猜。

## 2 第 1 步：服务器前提（只读，一次报齐）

241 能连；v1.2 部署目录与部署包 [C07] 一致；特征目录 `/home/thsxw/cl131/policy_pipeline_v1_0/features` 的 `MANIFEST.json` 逐文件摘要相符；v1.0 特征构建读的缓存（`features_v1.py` 从缓存元数据取槽位与候选编号 [C11]）的路径，以及 2,915 个评估窗口的槽位与候选对象编号都读得到；推导 v1.2 第 2 节第 1 项要的窗口起始时间取自哪个字段、哪个文件；空余磁盘；两张卡的占用与进程。**真实收益表所在目录（首轮命令里 `--labels` 指的那个 [C12]）本派发不打开、不列目录、不算摘要、不作参数。**

## 3 必须守住的科学约束（碰到任何一条就停下等裁定）

1. 不读任何真实收益（见第 2 节）。不造真实格式的解锁文件，测试用的只给合成表用。
2. 冻结条文的数值与规则不变：植入公式、窗内中心化、z 的标准化、A 与 a_k、Δ = 3.1852250056378315 mm、档位、门、符号规则、抽次与 B、判据与优先次序 [C01]；v1.2 的 P3、P5、P6、预算网格、12 点阈值网格、选择准则、折与派生种子不变。
3. `own` 与两个变体路径：在合成表上，v1.2 写的每个文件与 v1.3 逐字节相同，且不多出文件；新增的存盘只出现在派生入口 [C17]。
4. v1.2 的代码与部署目录不改；v1.3 放新目录。
5. **阶段 0 在真实无标签输入上运行之前**，核到 `T5\cl740_family2_construction_amendment\PUSH63_DONE.md` 已存在、旁边的 CLAIMS 回执是 PASS，且它写明补充说明 06 冻结版与推导 v1.2 的摘要。没有就只在合成输入上跑阶段 0，等。这是负责人 19:53 第 3 条的落实 [C15]；第 62 次推送不再是这一步的条件，审查方不写 PUSH62_DONE。
6. 阶段 0 的计数口径照推导 v1.2 第 2 节，判定照第 4 节的整数式（G_direct 与 P_del 各给结论）；口径有一处你认为写不通，停下问，不自选口径。

## 4 v1.3 要满足的性质

每条写：性质；它保护什么；什么情况下它的检查必须失败。怎么实现、怎么测由你定。

1. **派生入口**：真实收益只经读表入口与新解锁进入，派生在内存里做、不写盘；由真实表派生的不带合成标记、`delta_source` 不是 synthetic；由合成表派生的仍是合成。保护：冻结版第 1、7 节 [C17][C16]。必须失败：真实格式的合成测试表配 v1 格式解锁（只点名表头 [C10]）时，在读任何数组之前拒绝；派生数组被写成文件时测试失败。
2. **抽次 0 恒等**：两族抽次 0 的派生数组与输入逐字节相同（三个系统、Top-1 与删除表、另外两个指标）。必须失败：改动一个元素。
3. **第一族**：每个 (窗口, 抽次) 独立均匀的 14 槽位行置换与 L_w 候选列置换，三个系统共用，删除表用同一行映射；另外两个指标用同一映射、不加植入。必须失败：某个系统用了别的置换。
4. **第二族**：照补充说明 06 第 1 节——每个 (抽次, 录制, 角色) 对该录制里以该角色出现过的对象抽一个均匀随机置换，槽位与候选的置换相互独立，同一抽次里跨窗口、三个系统与删除表共用；窗口里对象 o 拿沿本角色置换从 o 往后第一个以同一角色在场的对象的收益；抽次 0 取恒等。保护：窗内联合分布与第一族相同，进出时延续损失小。必须失败：置换按窗口重抽；两个角色共用一个置换（两个槽位、两个候选时两边同时互换的频率是 7/24 而不是 1/4）；窗口删去一个对象后其余对象中有两个以上换了替身；对象集合不变的相邻窗口映射不同。
5. **植入、门与符号**：f、f_del 的公式与窗内中心化；z 照 `labels.py` 的窗口等权标准化；稀疏形式的门用可替换窗口上窗口等权、Hyndman–Fan 第 7 型的 90% 分位数，严格大于；负对照 σ_w 取 SHA-256("planted-sign-v1|" + window_id) 十六进制末位，偶数 +1、奇数 −1，系数为主形式 8 个 Δ 的 a。必须失败：门用“大于等于”；分位数换了算法。
6. **大小**：A(m) 是全部评估窗口零扩展、三级聚合的 max(max m, 0)；A(a·f) = a·A(f)；a_k = k·Δ ÷ A(f)；某条阶梯 A 不是正的有限数时该阶梯不跑并照实记录。必须失败：A = 0 的合成例子没有让该阶梯停下。
7. **派生标签到达三处**：训练目标、内层选择、外折打分都用派生标签 [C23]。必须失败：任何一处仍用原始标签（例如外折打分用原表）时，大幅植入的合成例子能测出来。
8. **只跑嵌套**：两项策略 G_direct 与 P_del，只跑五个外折的嵌套程序，不跑最终五折选择与 40 天拟合 [C24]。
9. **V 与 V_ref**：V 是所选动作在该面实际植入分量上的聚合（弃权记 0，与 U 同一权重）；V_ref 是同族同抽次零档拟合的动作在同一植入面上的 V。已知答案的合成例子。
10. **新存盘**：P_del 每个外折对 14 个槽位的分数（v1.2 只存 G_direct 的分数 [C08]）；每张第一族零档表上 R_swap 的逐窗值（报告代码算它 [C09]，逐窗值另存）。只在派生入口存。
11. **新解锁格式**：点名首轮真实表的表头 SHA、补充说明 05 冻结版的 SHA（[C01] 所记）、v1.3 冻结记录的 SHA、第二族可行性签字记录的 SHA；缺一项或任一项不符，派生入口拒绝 [C16]。必须失败：逐项改一个字段的合成测试。
12. **种子表**：第一族的随机流只由 (族, 抽次, 窗口) 定，第二族的只由 (族, 抽次, 录制, 角色) 定（补充说明 06 第 1 节），不随策略、系统、档、形式变；种子表写进冻结记录候选。
13. **驱动**：按冻结版第 3 节的阶段次序；B 的决定照第 3 节的外推式，名义工作量与上限组数由脚本读原文件 [C13][C14]；L₁ 与阶段 3 的组由驱动从阶段 1、2 的输出机器算出，重复规则照第 3 节；第二族的组按策略排，某项策略的可行性记录写“可行”才排它的组，条件性后续触发后也只跑可行策略的第二族零档；驱动的选择记录写文件，标准输出与进度行只含组号、时间、退出码，不含任何由收益算出的数；断线后能从下一个未完成的组续跑；每组输出目录新建（v1.2 已拒绝已存在目录 [C21]）；工程原因失败的同一抽次重跑进新目录、记原因、失败的输出保留。必须失败：进度行里出现 U 或 V。
14. **恒等核对**：恒等排列组的嵌套折外动作与各外折 (T*, τ*)，与首轮已存的同名文件的嵌套部分逐字节比较（首轮文件在本机 [C20]），规则照第 3 节。
15. **读数脚本**：冻结版第 4 节第 1–7 项与第 5 节全部判据；比较一律严格、相等不算；优先次序；NA 规则；全弃权抽次；没有 L₁；非单调；边界不一致；负对照失效的两款；第二族的捕获核对与“未判定”。每个分支一个已知答案的合成例子。
16. **阶段 0 脚本**：冻结版第 3 节阶段 0 一条的全部量，加推导 v1.2 第 2 节的计数（N_r、逐抽次与汇总的 S_1,r、S_2,r、κ_r、按第 4 节整数式给出的 G_direct 与 P_del 两项结论、联合保持率、各录制成对数，以及被取代的 05 原构造在同一批成对上的保持率）。不读收益。

## 5 演练

1. 每条性质的合成检查（你的验收计划，见第 6 节）。
2. **一次整链演练**：真实无标签输入（特征表与缓存里的对象编号）配真实形状的合成收益表，在一次性根目录里，由真实运行要用的同一个驱动按真实次序启动：阶段 0 → 恒等组 → 阶段 1 → B 的决定 → 阶段 2 → L₁ 与阶段 3 的排定 → 阶段 3 → 读数 → 条件性后续的判定。可缩小规模，但只用 v1.2 已有的 `--budgets` 与驱动的演练配置（抽次数、档位子集），并在输出里标明；植入强度要让某一档恢复，含负对照；注入一次 `FitStopped` 与一次工程失败（检验同一抽次重跑与续跑）。
3. **两组全配置**：在同一合成表上，经派生入口，G_direct 与 P_del 主形式各一组，不缩小，记墙钟时间与峰值内存。
4. 卡与 CPU 照首轮的共卡规则（`nvidia-smi` 先看；空闲至少 8 GiB 取较多者；不终止、不挤占任何进程，不动 MPS；有 MPS 守护进程即停；OOM 即停）。

## 6 验收计划（你写）

按研究规则：第 4 节每条性质一行，写检查脚本（路径与 SHA-256）、期望值及其来源（条文，或观察到的输出只用于格式）、一个必须通过的情形、一个改动单个字段后必须失败的情形；第一次运行之前记下计划的摘要。可另加至多三行“未列出的性质”，各写它防止什么损失，我来筛。你自己加的工具性测试失败不阻挡工作。

## 7 交付

`T5\cl739_v1_3_and_stage0_dispatch\` 下：`REPORT_CL739.md`（每步结果；含前提一节，基础清单由 `scan_session.py` 从本会话记录生成 [C18]，逐行标前提 / 背景 / 工具，前提行写它支撑报告的第几条陈述；“预料中但没有”的子清单；没有前提行的陈述列为孤儿）、`ACCEPTANCE_PLAN_CL739.md`、`FREEZE_RECORD_v1_3_CANDIDATE.md`（冻结版第 7 节所列每一项的 `file:line` 与合成证据；种子表；`own` 与变体逐字节相同的证据）、v1.3 代码包与 SHA 清单、阶段 0 输出（JSON 原件与一页说明；真实输入的那次在第 3 节第 5 条满足后才有）、演练摘要、`SHA256SUMS_CL739.txt`。权重与大数组留在 241。

## 8 停止条件与授权

- 停下报告：第 3 节任一条被触及；第 0 步发现有据的矛盾；任何命令里出现真实收益表的路径；PUSH63_DONE 不在时就要在真实输入上算保持率；不确定的路径、参数或逻辑。
- **检查失败时改代码，不改检查让它通过**；若认为检查本身写错，停下报告，不自己放宽。
- 环境与工程问题（依赖、路径、内存、断线、脚本错误）在第 3 节的约束之内自己修、重试、事后记录，不必等裁定。
- 241：密钥 SSH，`-o BatchMode=yes`；VPN 断线照 CL221 的规则重连；不用 sudo；不 kill 或修改任何其他进程；不向已存在的终端发送输入；不删除已有文件。长任务脱离 SSH 运行，可续跑。
- 本派发不批准任何真实读取。之后的次序（供你知道，不归你做）：补充说明 06 冻结与第 63 次推送 → 阶段 0 真实输入 → 审查方把关 → GPT 一侧最终差异审阅一次 → v1.3 冻结与推送 → 分策略的可行性签字 → 解锁 → 运行派发。

```claims
C01 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C02 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C26 | sha | T5\cl740_family2_construction_amendment\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06_DRAFT_v0_2.md | d61a8b9ef9bbf8431104cf7b812258443d7490132e9b1161822dcbcec601374f
C27 | sha | T5\cl739_v1_3_and_stage0_dispatch\PROMPT_CL739_v1_3_and_stage0.md | 4083f3209ac6b425b5df289207e0ff66e5ac76c99249798e21425d145dbc0822
C28 | sha | T5\cl739_v1_3_and_stage0_dispatch\PROMPT_CL739_SUPPLEMENT_01.md | b309fe431ffefa5926a2623b1cfc4c745a63b3c9d9a5ba37065217e0c2f57a21
C03 | sha | T5\cl734_cl733_final_check_gate_and_design_r6\DESIGN_PLANTED_SIGNAL_20261128_r6.md | 06b49e3d5d986c9fe873b6896bc7be6bd9861738c3fc7d2451ea54a2689ff1e5
C04 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C05 | sha | T5\cl736_planted_signal_prelaunch\EVIDENCE_PLANTED_SIGNAL_20261128.md | 0e13e1f012300decdfb829db4ba32033f4309aa092b73b7e51b2d2a0ce81e17b
C06 | sha | T5\cl224_policy_label_variants\FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C07 | exec | T5\cl224_policy_label_variants\remote\deploy_v1_2_cl224.tar | 5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc
C08 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 166 | contains "Esel_scores_s%d.npy"
C09 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 195 | contains "out['U'][e] = fsum_mean(D.tolist())"
C10 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 53 | contains "label_header_sha256"
C11 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 352 | contains "slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids']"
C12 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 47 | contains "--threads 4 --device cuda --delta 3.1852250056378315"
C13 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608 | exactly 1
C14 | output | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730_run1.txt | regex TOTAL_UPPER_19 g_sets=40 p_sets=30 | exactly 1
C15 | sha | T5\cl737_rulings_1953_freeze_addendum05\RULINGS_2026-11-28_1953_three_items.md | 1de7245292fd921b91bfdd917b6e716a6d5222066a7a23600963f03721a9953c
C16 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 81 | contains "没有它，派生入口拒绝运行"
C17 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 79 | contains "抽次 0 的派生数组与原数组逐字节相同"
C18 | sha | T5\cl637_reviewer_tools_v4\scan_session.py | 9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03
C20 | count | T5\cl231_policy_stage_real_run\results\runs\own\selection\P_del_s*.json | 3
C21 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 109 | contains "os.makedirs(a.out, exist_ok=False)"
C23 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 22 | contains "派生标签同时用于训练、内层选择与外折打分"
C24 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 21 | contains "不执行最终五折选择与 40 天拟合"
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
