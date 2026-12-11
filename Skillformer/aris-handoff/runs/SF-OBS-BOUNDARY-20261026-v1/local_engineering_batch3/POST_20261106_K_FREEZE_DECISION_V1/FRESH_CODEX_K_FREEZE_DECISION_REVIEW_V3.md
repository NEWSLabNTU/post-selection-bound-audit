FRESH_CODEX_K_FREEZE_DECISION_REVIEW_V3

结论：**PASS。SCOPE_COMPLETE=yes；BLOCKING_COUNT=0。** V2 的 B1 已通过新的结构证据链关闭，B2 保持关闭；现有报告满足方案 B 的 GO 条件。支持将 V3 的代理决定登记为 **K_E=4、K_M=2、K_N=2，注册最小候选退路**。这不支持“分区稳定”的科学结论，也不构成新增执行授权。

审查日期：2026-11-06。独立审查者：OpenAI Codex 子代理 `/root/k_freeze_v3_decision_review`，`fork_turns=none`。请求模型为 `gpt-6-astra`、推理强度 `high`；工具未提供可独立核验的实际 served-model/effort 回执，故实际值未确认。被审决定署名 Anthropic Claude Opus 5.5。本次是 fresh Codex 对 Claude 决定文本的独立跨模型审查；相对于 Codex 工程实现仍按 same-family provisional 记录，不升级为已确认的工程跨家族验收。

本次仅阅读本地治理文件、源代码、已保存报告及汇总元数据，运行指定合成脚本，并进行保存数值的算术与一致性核验。未读取真实输入数组，未重算 K，未连接服务器或网络，未调用外部模型、使用 GPU、修改文件、policy 或 hold，未准备或启动 A4。

**1. 被审对象及哈希核验**

审查目录为：

`D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_FREEZE_DECISION_V1`

以下 SHA-256 均独立计算并匹配：

| 文件 | SHA-256 |
|---|---|
| `CLAUDE_K_FREEZE_DELEGATED_DECISION_V3.md` | `5b48b98617edf8380ac299648728443c82f05bf266cb5df8cdae109b11f5f407` |
| `m58_structural_check_v1.py` | `7221ea37d6d1478ab269a616a991694c24902c23f60f432c47038e068ae6d402` |
| `FRESH_CODEX_K_FREEZE_DECISION_REVIEW_V2.md` | `e429efcf47dfd8f4632fa2814ee6d4b708de2c21df946c3625b8603ed72c09fe` |

独立读取的既有报告为：

`D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\KBS1\k_bracket_real_v2_read\ATTEMPT1\report.json`

其 SHA-256 为 `2a4b376213d005d11bbf47cbce0dae32c8d1aa5e893b56a8617a5e291c7695ba`。保存的 completion exit code 为 0。

实际执行 spec 的 SHA-256 为 `8dd3c3e2f3eb1f75ce10cd012041bfea8d549046d4b71744c58afcf6fb742821`，与报告绑定一致。已把实际代码与该 spec、报告的 `R03_code_sha256`、`feature_source` 交叉核对：

| 模块 | SHA-256 |
|---|---|
| `formal_nuplan_processor_v3.py` | `45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c` |
| `formal_nuplan_source_v3.py` | `8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c` |
| `formal_data_store_v5.py` | `d5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b` |
| `formal_data_load_v5.py` | `877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac` |
| `interface_observations.py` | `e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5` |
| `formal_k_select_v3.py` | `3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc` |
| `formal_k_math_v2.py` | `536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5` |
| 实际 operational-fix `formal_k_bracket_v1.py` | `d775d1327c5d025137958c61808d95e982961ab3b264c6230313b4d84a4494e9` |
| `k_select_input_stream_v2.py` | `271f09d3fb7b22027086cf39ade6fe1cb1594a9eb14ba78279f9e265ed02dc35` |
| `k_select_worker_v4.py` | `b620c436f9a637ac665a92376d6ec3603b5e6d240228a070b8af8b1602549d28` |

核验对象包括实际 operational-fix 执行链，没有把仅同名的旧版 bracket 当作本次执行代码。证据范围是已保存的执行记录与源码验证机制；本轮没有重新读取服务器产物或原始数组。

**2. 指定合成脚本：通过**

解释器：

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`

实际版本为 Python 3.9.13、NumPy 2.0.2。先核验脚本 SHA，再以 `-I -B` 执行该脚本，并传入实际文件：

`D:\Codex\Skillformer\aris-handoff\implementation\s2_observations\interface_observations.py`

脚本在执行源码前再次核验该文件 SHA。实际退出码为 **0**，stdout 为：

```text
numpy 2.0.2 cases 1200 non-bitwise-c 0 empty-map M58 0.0
min std if one D0 record had M58=0: 0.023379399215032664
```

这支持当前绑定实现及 `L=1..60` 范围内的结构结论；合成测试不被当作真实数据抽查或 K 重算。

**3. V3 §2(a)–(c)：结构恒定性成立**

(a) 的生产与读取链成立。处理器每条车道固定生成 20 个点，零基列 26 写入 `1..20`；source 验证 `(lanes,20,32)` 并生成全真地图 mask。v5 store 按实际 `lane_count` 保存、补零和截断，读取验证 padding 为零；允许空地图。实际 K 输入流经过 receipt、manifest、代码绑定与数组 SHA 验证，再调用同一 unpack/validate 路径。`q="full"` 保留地图 mask；S2 将地图转为 float64 后计算 masked mean/std。因而 M[58] 的可能值为非空地图的结构标准差 c，或者空地图的 0。

(b) 在实际注册范围 `1≤L≤60` 内成立。共有 `20L≤1200` 个整数值，和为 `210L`、均值为 10.5；偏差为半整数，平方为四分之一整数，平方和为 `665L`，除以 `20L` 得 33.25。上述中间量在 float64 下均精确可表示，规模也远低于精确整数上限。因此这里的求和顺序不会改变结果；在当前 IEEE float64 实现中，最后开方得到同一 c：

```text
c = 5.766281297335398
c.hex() = 0x1.710ac0b5e5e32p+2
```

V3 所称“任何 L”应按生产链的 `1..60` 上限理解，不应扩展为无限大小数组或任意未来实现的保证。

(c) 的排除结论成立，但应连同保存的 mean 一起理解，不能遗漏“全部为空”的逻辑分支。保存报告确认 D0 有 60,830 条记录，且：

```text
mean[58]  = 5.7662812973316475
scale[58] = 3.750777466393629e-12
```

若零值与 c 混合，理想总体标准差至少约 0.0233794；若全部为零，保存 mean 应为 0，且 `_fit_normalizer` 会将零 scale 替换为 1，均与实际报告矛盾。

还可直接使用实际 std 实现作更稳健的检查：若至少一条值为 0，该记录相对保存 mean 的平方偏差单项约为 33.25；其余平方项非负，因此计算结果不可能小至 `3.75e-12`。对应单项下界约为：

```text
mean[58] / sqrt(60830) = 0.0233795913873623
```

正常 float64 舍入无法消除这十余个数量级的差距。因此，在已核对来源链和产物完整性的条件下，D0 的 M[58] 全部等于 c；这次结论不再依赖 V2 的错误逆推。

**4. V3 §2(d)：实际浮点中心与距离贡献核验通过**

“所有输入值相同”一般不足以保证浮点均值逐位不变。本轮没有仅凭这句话接受 §2(d)，而是进一步核验当前保存参数：

| 数值 | float64 十六进制表示 |
|---|---|
| c | `0x1.710ac0b5e5e32p+2` |
| 保存 mean | `0x1.710ac0b5e4db3p+2` |
| 保存 scale | `0x1.07f0000000000p-38` |
| c − mean | `0x1.07f0000000000p-38` |
| `(c − mean) / scale` | `0x1.0000000000000p+0` |

因此，每条 D0 记录在该坐标的标准化值不是任意浮点常数，而是**精确的 1.0**。

实际 `formal_k_math_v2.py`：

- k-means++ 初始中心直接取 D0 行，因此该坐标初始为 1；
- 非空 cluster 的更新使用 `members.mean(axis=0)`。该坐标至多求和 60,830 个 1，整数和精确，除以相同整数条数精确得到 1；
- 空 cluster 保留原中心，因此也不会改变这一坐标；
- 初始化距离与 `nearest` 都直接计算差的平方。因此该坐标的项确实为 `(1−1)²=0`。

报告保存的 8 个所选 M 中心的第 58 坐标也全部为 1.0，与上述论证一致。此论证覆盖各候选、各 seed 和各次更新，不仅依赖所选中心的检查。

**这关闭了 V2 的 B1。** 正确推理顺序是：先由结构和保存统计排除 0，证明所有值为 c；再用 `c−mean=scale` 得到精确标准化值 1。V2 从等式反推输入恒定的错误仍然被撤回。

“零影响”限于该绑定实现中这一坐标对 D0 拟合距离的贡献。它不自动证明删除特征列、改变归约布局或任意重写算法后所有浮点计算都逐位相同；V3 无须靠这种更强承诺成立。

**5. D0-only ARI 与方案 B GO：独立确认**

实际 bracket 的 `_dual_level` 对每个候选及父 cell 只拟合 D0，proxy 与完整 A 分配到同一次拟合的中心。ARI 由 D0 的 seeds 0–4 标签计算；A 只贡献占用。M/N 的 D0 父 cell 也由上层 D0 标签推进。

本轮对照注册规则与方案 B 用户决定，检查保存报告的全部 10 个候选、两个人口共 244 个 cell 计数。计数总和、`>=30` cell 数、占用比例及 `−3..+3` 分项一致，全部近阈值分项为 0；两个人口的 D0 候选审计相同，注册结果与诊断内注册分支一致。

| 层 | K | 父 cell 等权 ARI | `>=30` cell / 全部 cell |
|---|---:|---:|---:|
| E | 4 | 0.4159140253 | 4/4 |
| E | 6 | 0.5366676520 | 6/6 |
| E | 8 | 0.6708983613 | 8/8 |
| E | 12 | 0.7499962048 | 12/12 |
| E | 16 | 0.6363354307 | 16/16 |
| M | 2 | 0.7955534897 | 8/8 |
| M | 3 | 0.5869895725 | 12/12 |
| M | 4 | 0.6721907107 | 16/16 |
| N | 2 | 0.6581897586 | 14/16 |
| N | 3 | 0.6006845921 | 22/24 |

所有候选均有效，但全部 ARI 小于 0.8。两个人口三层均按已注册退路选择 `(4,2,2)`。在这些已固定的 D0 拟合结果下，A 占用变化不能使任何候选越过稳定性门槛。

完整 A 为 17,620 条，proxy 为 17,245 条；17,620 条保存的 proxy 判定中，eligible 恰为 17,245 条。没有新增或共享 invalid reason，`first_divergent_or_invalid_level=null`。

独立核验 missing-ego-pose 固定报告 SHA 为 `136f21fa076eaee4ea951248bc46a5b01b29a9dfd0736717c934007328544013`，内容为 `missing_count=0`、`status=CLEAR`。

保存报告保持 `registered_K_rule_unchanged=true`、`actual_K_frozen=false`、`all_parents_stable_claimed=false`、`A_future_read=false`、`B_access=false`。因此现有报告的方案 B 工程 GO 成立；V2 的 B2 保持关闭。

**6. V3 §6 披露与剩余边界**

V2 要求的披露已补齐：完整候选表及固定报告引用、所选 N K=2 的 14/16=87.5% 占用不足、三层均未达到稳定性门槛、E K=4 的 seed 0/1 ARI 约 0.036、不声称 cell 稳定、旧 17,501 近似量及与 17,620 相差 119 条无法逐条重建、read2 的 28,209 条 reason-only 差异，以及旧决定和审查保留。

其中，119 是 **17,620 与旧近似 17,501** 的差，当前完整人口与 proxy 的差是 375。V3 的披露应始终保留这一对应关系，不能把 119 解释成两个人口的差。

第 3 节将空地图的巨大标准化偏差作为下游条件风险，未声称已观测到 A/B 分配失败，处理也留待另行决定。此项继续作为未决工程问题；本 PASS 不关闭它，也不授权统计 A 空地图或修改归一化器。

建议冻结记录引用本审查第 3–4 节的有限精度论证，尤其保留“标准化值精确为 1、中心整数求和精确”的关键事实。这是对现有证据的明确记录，不需要修改 K 代码、重新读取真实数组或重算 K。

**最终判定：PASS，0 个阻断项。** 可按用户已给出的委托及条件式指令登记 V3 的退路冻结决定。审查者本轮未写入冻结记录，也未改变 `read2-final-20261105-hold` 或任何执行授权；冻结后的披露义务和下游未决工程项继续保留。
