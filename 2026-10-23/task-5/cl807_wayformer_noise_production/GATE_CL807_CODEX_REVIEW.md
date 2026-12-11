# CL807 Codex 审查（REVISE，六条 MUST）核对记录

Tier 2 - 核错的代价是派发 r3 带着不能失败的门、或缺 R/S 版本身份进入约 1.5 亿次噪声前向的建码与演练；恢复途径是 r3 先送 Codex 确认、负责人发送前可改，本记录不放行任何运行。
Action: none
写于 2026-11-30 20:15，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，提交检查 v5）。被核：审查答复 [C03]，针对生产派发 r2 [C01] 与审查派发 r2 [C02]。

## 0 这份工作服务的论文句子

Wayformer 的噪声对照（N1/N1b/N2，主读数 S、次要读数 R）与 AutoBot 用同一估计量写“收益空间对输入扰动是否稳定”的那几句；所以本轮只管两件事：噪声前向的输入与身份是否就是登记的那些，各门在性质为假时是否必然失败。

## 1 读了什么

- 全文：交接 r2、ENVIRONMENT、审查答复 [C03]、派发 r2 [C01]、审查派发 r2 [C02]、规格 v0.3（240 行）、`cl286_gates.py` [C10]、`cl286_gpu.py` [C11]、`cl286_forward.py`、`cl286_constructed.py`、`cl286_analysis.py`、`cl286_rinv.py`、`tests/cl286_reference.py`、修订 04 r5、wfledger 的 adapter/history/ledger/scoring/storage/packing、CL788 的 `production_ledger_r3.py`、`production_ledger_r6.py`、`model.py`。
- 部分（行号区间）：计划 136 与 255–282；CL784 走查第 4–6 节；`cl168_cross.py` 1–60、140–360；`cl152_desc.py` 30–120、277–294；`rank_rates_s06.py` 30–48、69–95、106–204、205–364。
- 原会话交接列为未读、本会话已补读：`cl286_gates.py` 120–659、`cl286_gpu.py` 40–544、wfledger `adapter.py`、`scoring.py`；规格第 6–9 节。
- 本机重算：20261006 正式头记的 `code_sha256` 等于本机 wfledger 包按 `ledger.code_sha256` 规则重算的摘要 [C40][C41]，即正式账本就是这份 wfledger 代码写的。

## 2 逐条核对（项目｜出处｜结果）

| 项目 | 出处 | 结果 |
|---|---|---|
| M1a 规格把伪真值与构造两部分都放在 GPU 前 | 规格第 62、82 行 [C12][C13] | 属实 |
| M1a 冻结入口两部分都过才返回通过 | gates 第 626、630 行 [C14][C15] | 属实 |
| M1a 计划只要求冻结代码前通过 | 计划第 276 行 [C16] | 属实；计划没有写 GPU 前 |
| M1a AutoBot 的代码冻结本来就在正幅封存之后 | 规格第 64 行 [C17] | 属实 |
| M1a 构造部分的迁移子项依赖模型专用 CL168 | `cl168_cross.py` 第 46、170 行 [C18][C19]；CL784 走查第 74 行 [C20] | 属实；K=14 写死且只读 CL151 格式 CSV，Wayformer 版不存在 |
| M1a 正幅前向不调用打分代码 | gpu 第 395 行 [C21]（`cmd_pos` 载入模型后直接进 `run_noise`/`run_n2`） | 属实 |
| M1b 派发 r2 第 23 行与第 38 行自相矛盾（全部门在任何正幅前 vs 演练含正幅） | 派发 r2 [C01] | 属实，r2 的错 |
| M1b `rv` 拒收子集，演练回执不能当生产回执 | gpu 第 352 行 [C22] | 属实 |
| M2 K 的 N2 期望标记按 R 槽位建，S 会被误拒 | gates 第 361、472 行 [C23][C24] | 属实（Echo 宽度 15 也写死） |
| M2 N1/N1b 标记在 ego 行，S 不动 ego | gates 第 392 行 [C25]；修订 04 第 27 行 [C26] | 属实，Codex 结论对 |
| M3 标记码、分片目录不含版本 | gates 第 346 行 [C27]；gpu 第 380 行 [C28] | 属实 |
| M3 续跑只认缓存摘要与行数，头里无版本时同目录先 R 后 S 会整窗跳过 | forward 第 286、197 行 [C29][C30] | 属实（条件：同目录、头相同） |
| M3 封存要 30 份 | gpu 第 517 行 [C31] | 属实；两版应为 60 份逻辑份额 |
| M3 物理共用只限整批逐位相同 | 修订 04 第 33 行 [C32] | 属实 |
| M4 旧调用传 5 个参数取 2 个数组；Wayformer 适配器收一个字典、返回 3 个数组、内部做一次 softmax | forward 第 165 行 [C33]；adapter 第 95、119、122 行 [C34][C35][C36] | 属实 |
| M4 旧 N2 走 CL131 `run_window`；Wayformer 的动作引擎是 `build_action` + `predict_window` | forward 第 341 行 [C37]；`production_ledger_r3.py` 第 20 行 [C38] | 属实 |
| M4 Wayformer 输入摘要是（ID、四字段、地图）复合摘要 | history 第 200 行 [C39] | 属实；四字段摘要不能与它直接比 |
| M4 补充：适配器只送入 `obj_trajs`、`obj_trajs_mask`、地图，不消费 pos 与 last_pos | adapter 第 77 行 [C42] | 属实；只比预测会漏掉这两个字段 |
| M5 K 调用分析模块的 `aligned_mask` | gates 第 37、420 行 [C43][C44] | 属实 |
| M5 `aligned_mask` 对 k 是通用式，k=31 时 N1b 前缀自动为 992 | analysis 第 54 行 [C45]；计划第 264 行 [C46] | 属实（Codex 未提，影响补救方式） |
| M5 构造夹具 q=500 在 448 外、992 内 | constructed 第 124 行 [C47] | 属实 |
| M5 派发 r2 没点名打分函数；Wayformer 打分函数存在 | scoring 第 70 行 [C48] | 属实；它在正式头 `code_sha256` 覆盖的包内 [C40] |
| M5 K 与计数门写死 AutoBot 数 | gates 第 556 行 [C49] | 属实 |
| M6 `cmd_pos` 不读门回执、`seal` 固定 3 颗全部幅度 30 份 | gpu 第 395、517 行 [C21][C31] | 属实 |
| M6 秩检查的期限是每颗开发标签读取前 | 修订 04 第 20 行 [C50] | 属实，不新增噪声前的期限 |
| §3 N1b 每窗 31L 行、961L 个角 | forward 第 70 行 [C51] | 属实；与 r2“31L 次且每次 31 个方向”同义 |
| 新发现 A 窗序号的 window_id 形式没写定 | 计划第 272 行 [C52]；history 第 38 行 [C53] | 计划只说 window_id；Wayformer 的 window_id 是键的摘要，与 AutoBot 的字符串不同 |
| 新发现 A 修订 04 §4 已登记的份额是按摘要排序编号算的 | `rank_rates_s06.py` 第 118、338 行 [C54][C55]，逐窗表 [C56] | 属实；生产必须用同一编号 |
| 新发现 B S≠R 等价于登记脚本的“名次违反” | `rank_rates_s06.py` 第 171 行 [C57]；修订 04 第 27 行 [C26] | 属实（相邻严格大于、无效记 1e10、只看占用槽，与稳定排序的定义相同） |

## 3 每条的立场（采纳、改写后采纳或反驳；各给一个被否的备选）

1. **M1 前半（第七闸构造部分的位置）——部分反驳，作为待裁项。** 事实成立：规格把两部分放在 GPU 前，冻结入口把两部分绑在一起 [C12][C15]。但构造部分检验的是打分、汇总与判读代码，正幅前向不调用这些代码 [C21]；计划对 Wayformer 只要求“冻结代码前”通过 [C16]；AutoBot 自己的代码冻结也在封存之后 [C17]。构造部分里依赖模型专用新代码的子项（CL168 迁移规则、S/R 两版与 T′、S′ 的比值、判读）现在还没有 Wayformer 版 [C18][C20]。r3 的做法：本派发做伪真值部分和两个已有依赖的构造子项（Wayformer 打分函数上的打分路径子项、共享选择函数上的 32/992 子项），Codex 举的“全零打分器”反例由打分路径子项的 +3000/−1000 收益案例拦住；其余构造子项随真值阶段代码一起建、在噪声代码冻结与任何噪声真值读取之前必须通过；第七闸在此之前记“未通过”。长跑能否在这些子项通过前开始，是相对规格第 62–64 行的阶段次序偏离，交负责人裁（见第 4 节）。被否的备选：照 Codex 现在就建 Wayformer 的 CL152/CL168/分析绑定再放 GPU——它不提高任何正幅预测的可信度，却把三份模型专用程序的建码放到噪声长跑的关键路径上。
2. **M1 后半（演练回执与生产回执分开、三颗依赖）——采纳。** r2 第 23 行与第 38 行确实矛盾 [C04][C05]。r3：回执带范围（演练/生产、种子、窗集），生产放行只认该颗的全量回执；各颗门在该颗正式账本经审查方接受后跑，跨种子身份核对在三份账本齐后、封存前做。被否：等三颗账本都齐再一次跑全部门——第三颗训练未结束，会让第一颗的门也空等。
3. **M2——采纳。** 写成性质：S 的期望标记顺序由独立实现从 R 的动作后 ID 表与锚帧距离自行排序得到，不取生产给出的顺序；标记不碰锚帧坐标；32 槽全宽。被否：两边都用生产排序结果——共同的错序会通过。
4. **M3——采纳，并补一条机制。** 版本进入头、分片侧信息、索引行、续跑判定、K 标记与封存清单；封存按 60 份逻辑份额核；物理共用要求该批每行两版输入摘要相同并逐批记录。补充：版本写进头后，旧头比对 [C30] 会在同目录混写时停下，而不是跳过。被否：只分目录——整份互换仍能通过同标记与同头。
5. **M4——改写后采纳。** 派发只写性质：R 由 Wayformer 动作引擎在平移后的源数组上构造，S 在其后重排；零幅与正式账本的语义相等用复合输入摘要、动作键、批切分和三个输出数组逐位核；P、T、V 都覆盖四个字段（因为适配器不消费 pos 与 last_pos [C42]）。具体翻译方式交执行方。被否：只比预测数组——漏掉模型不读的两个字段。
6. **M5——采纳，补救方式改写。** `aligned_mask` 本来就是 k 的通用式 [C45]，所以不需要写新的选择函数；r3 要求把它作为共享选择函数按摘要绑定，K 与日后的 Wayformer 读数器都导入同一份字节。构造夹具改为 31 槽的里外见证（N1 抽次 31/32、N1b 抽次 991/992）。打分函数点名为 wfledger 的 `score_window`，真值阶段若换实现则第七闸重跑。被否：门内自带一份选择函数——读数器可以留着 448。
7. **M6——采纳，限定范围。** 演练走将来的父进程、在独立目的地、按预先绑定的小清单；正幅前核门回执并演练缺回执、缺一版两种拒绝；演练封存核确切清单；分支夹具覆盖 L=0、N2 只有原生与删除、未满槽与空槽、B10 无信息顺序、已提交版本续跑 [N01]。B10 与全账本秩检查放在每颗开发标签读取前，不挡噪声前向。被否：用全量正幅跑一次来覆盖这些分支——代价约等于长跑。
8. **第 3 节与第 4 节逐门表——采纳其具体项**（T 在每窗首尾核生产所持 S0、S 检查在适配器边界核实际成批的 S、秩检查核完整动作集合）；其余是确认，不改。
9. **审查方补充（Codex 未提）。** A：窗序号按 Wayformer 正式账本的 `window_id`（键摘要）的 UTF-8 字节序编号，与登记份额所用编号一致 [C54][C55]。B：生产代码逐窗、逐方法、逐幅度数出的“S 与 R 不同”的输入数必须等于已登记份额背后的逐窗表 [C56] 的 `rank_violations` 列；窗编号、实验号、幅度序号、抽取次序或排序并列规则任一出错都会使它失败。

## 4 待负责人（一项）

**长跑放行是否等第七闸构造部分的其余子项。**
- 我的决定与方法：不等。本派发先过伪真值部分与两个构造子项；其余构造子项（CL168 迁移、比值与 NA 规则、判读）随真值阶段的 Wayformer 分析、CL152、CL168 绑定一起建，必须在噪声代码冻结与任何噪声真值读取之前通过；放行记录写明这是相对规格第 62–64 行阶段次序的偏离 [C12][C17]。
- 理由：这些子项检验的代码不参与正幅前向 [C21]；计划只要求冻结前通过 [C16]；AutoBot 的冻结也在封存后 [C17]；失败时停在冻结前，不读真值，丢不掉任何访问。
- 主要风险与会改变我判断的证据：若真值阶段的打分或读数实现需要正幅输出里当前不存的字段，长跑就得补跑。现在 N1/N1b 按规格存 xy30，N2 存 full；若负责人或 Codex 指出某个登记读数需要别的字段，我改为等。
- 备选（不选）：照 Codex 现在建全部构造依赖再放长跑；理由见第 3 节第 1 条。

## 5 审查方的错（r2 的作者是原会话，按同一会话的责任记）

- r2 列的“四处”不全：漏了 K 的位置期望、R/S 版本身份、动作引擎与摘要契约、门对分析与打分代码的依赖；这是绑定代码未读完就下“只换常数”约束的同一类错，交接已记 TALLY。
- r2 没写定窗序号用哪种 window_id，Codex 也没提；本会话补读登记脚本后补上。
- r2 第 23 行与第 38 行自相矛盾 [C04][C05]；打分函数只写“账本包的打分代码”。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 7744765d41ed1335a168edf5e33327e0950c8d3a5e1e23c8c6a38ccb004d9433
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_CODEX_REVIEW_r2.md | 9667f7bc5dbef2cd93c52c74512baf8ea7040feb833ebe86dd1aa960a1e08768
C03 | sha | T5\cl807_wayformer_noise_production\REVIEW_CL807_CODEX.md | 982296c73ce095921813b4bd51bb1cdff177d4972aa3801dcdac3d4aaebad30a
C04 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 23 | contains "门（全部在任何正幅 GPU 前向之前通过）"
C05 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 38 | contains "N1、N1b 每种各取一个正幅、N2 取 0.1 m，两版都前向并写盘"
N01 | nocode | 对 r3 演练覆盖范围的要求，不是对现有代码的断言
C10 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C11 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C12 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 62 | contains "P、T、U、K、伪真值。实测数据只需正式缓存"
C13 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 82 | contains "两部分均通过才在"
C14 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 626 | contains "con = CC.run_all("
C15 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 630 | contains "'passed': real_ok and con['passed']"
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "冻结代码前 P/T/U/K/R/V、构造轨迹及伪真值须通过"
C17 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 64 | contains "封存后签署代码冻结记录"
C18 | line | T5\cl168_cross_seed_s2_s3\cl168_cross.py | 46 | contains "K = 14"
C19 | line | T5\cl168_cross_seed_s2_s3\cl168_cross.py | 170 | contains "(L_w >= 1 and n_occ != K)"
C20 | line | T5\cl471_wayformer_training\REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 74 | contains "`cl168_cross.py:35–47,170–191` 固定两个种子的输入摘要、K=14 和 m"
C21 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 395 | contains "stats = F.run_noise(CACHE, LEDGER[seed], out_dir, ad, seed, method, ai, B, windows=wids, log=log)"
C22 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 352 | contains "per[s]['windows_file'] is None for s in SEEDS"
C23 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 361 | contains "t[:, 0, 0:15, 0] = obj_trajs[:, :, 0, 0]"
C24 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 472 | contains "ids = R.ref_post_ids(slot_ids, cand_ids, kind, o, i)"
C25 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 392 | contains "rows['obj_trajs'][j, 0, 0, 0:4] = (code, info['w'], q // 4096, q % 4096)"
C26 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 27 | contains "agents at equal distance in the stored precision, and agents invalid at the anchor frame, keep their order in R(x); empty slots last"
C27 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 346 | contains "return float(SEEDS.index(seed) * 100 + F.EXP[method] * 10 + a)"
C28 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 380 | contains "return os.path.join(data, method, seed, str(a_idx))"
C29 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 286 | contains "if r is not None and r.get('cache_npz_sha256') == crow['npz_sha256'] and r.get('n_rows') == k * Lw:"
C30 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 197 | contains "if sha256_json(load_json(hp)) != sha256_json(header):"
C31 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 517 | contains "'passed': nfail == 0 and rows_ok and len(res) == 30}"
C32 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 33 | contains "for a batch whose inputs are identical bit for bit, and for no other batch"
C33 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 165 | contains "t, p = adapter.forward(*args)"
C34 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 95 | contains "def forward(self, fields):"
C35 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 119 | contains "probability = torch.softmax(logits, dim=-1).to(torch.float32).cpu().numpy()"
C36 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 122 | contains "return trajectory, probability, top1"
C37 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 341 | contains "out, side = L.run_window(adapter, meta, arrays2, batch_size, store)"
C38 | line | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r3.py | 20 | contains "group = [build_action(window, action) for action in actions[first:last]]"
C39 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 200 | contains "return digest(canonical((ids, array_sha(arrays), map_sha or array_sha(window.maps))))"
C40 | output | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | regex "code_sha256":"2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2" | exactly 1
C41 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 23 | contains "sources = [(path.name, file_sha(path)) for path in sorted(base.glob('*.py'))]"
C42 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 77 | contains "dtypes = {'obj_trajs': torch.float32, 'obj_trajs_mask': torch.bool,"
C43 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 37 | contains "import cl286_analysis as AN"
C44 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 420 | contains "m = AN.aligned_mask(method, k, Lw)"
C45 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_analysis.py | 54 | contains "return q < k * n"
C46 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 264 | contains "N1b 取头 992 次"
C47 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 124 | contains "g2[500] = 9.0"
C48 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 70 | contains "def score_window(meta, prediction, gt):"
C49 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 556 | contains "'replaceable': 2455, 'L_ge_32': 1445, 'aligned_rows_per_method': 647360"
C50 | line | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | 20 | contains "before its development label access"
C51 | line | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 70 | contains "return k * Lw * k"
C52 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "窗序号按全部评估 window_id 的 UTF-8 字节序从零编号"
C53 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 38 | contains "return digest(canonical(self.key))"
C54 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 118 | contains "return sorted(index_rows, key=lambda row: row['window_id'].encode('utf-8'))"
C55 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 338 | contains "for w_idx, row in enumerate(rows):"
C56 | sha | T5\cl788_wayformer_ledger_stage_b\records\s06_rank_rates_01\RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C57 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 171 | contains "return (distance[..., :-1] > distance[..., 1:]).any(axis=-1)"
```
