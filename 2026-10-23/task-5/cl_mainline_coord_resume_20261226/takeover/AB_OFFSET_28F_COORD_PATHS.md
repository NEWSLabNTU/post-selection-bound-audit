# 28F AutoBot WOMD 评分偏移来源

Tier 1 - 将动作类型错配到评分行会改变等量替换对照。以正式源码的同一评分行写出关系为依据，保留实际采用前的同运行绑定缺项。
Action: none

**结论。** 已有独立于原动作身份文件的正式写出规则。dev35 每窗原生 S0 是第一个评分行，全部合法替换是同窗 `original/actions.csv` 有序动作行中 `a_type == 2` 的行。在同一正式种子的两份写出绑定成立时，窗 `w` 的第 `j` 个动作直接对应 NPZ 中 `offsets[pos(w)] + j`。本轮核了规则和本机版本。逐颗实装及同次产物绑定未核，此结论只供统筹评估该等价读法。[C01][C02][C03][C04][C05][C06][C07]

1. C61 的 `t2_01.py:147–163` 只给总量 `1 + n_occ + 14 * L_w`，带可换标志。C730 的 `b2_item4b_01.py:370–392,399–407` 按场景切片，由 `ident[w]` 给出有序类型，用其挑出替换评分。`S_F0_action_row` 仅关联该次实际选择。长度、上界和单个已选动作均不足以确定完整筛选掩码。[C08][C09][C10]
2. 原写端链。`cl131/scoring.py:79–121` 以原账本序号 `j` 顺序填 `J[j]` 并追加同序动作身份和评分。`womdr/scoring.py:26–55` 原序取分、强制唯一 S0 居首，`100–106,126–128` 分别投影同一个评分对象的有类型动作行和 Top-1 ADE。`womdr/seed_main.py:238–252,265–270,315–332` 在同一个 `final` 场景顺序内构建两份输出，并从实际每窗评分长度累计偏移。`womdr/writers.py:207–232` 保持交给写端的行序和数组序。[C02][C03][C04][C05]
3. 可复用的同版绑定。沿现有获准行政证据，将每颗实际加载的 dev35 成员和 `cl131_scoring.py` 绑定到正式配置及代码清单。`seed_main.py:35–45` 核所配字节及实际导入路径，`346–347` 将完成状态绑定到种子产品清单。实际采用时，同一颗完成态和同一清单须同时绑定上述动作表和评分库，按完整场景键、切片边界和行序逐窗核对，逐行 `J_top1_mm` 可与切片的 `top1_ade` 交叉验证。读取实物或改用来源的授权不由本回执给出。本机 dev35 归档成员审查可复用，逐颗实际绑定及行级对应仍待证。[C02][C03][C04][C05][C06][C07]

## 第零步、前提和范围

28F 派发及相邻回执摘要符合来件，回执记录同一已填时摘要，末行为 `RESULT: PASS`。第 07 版两份技能摘要与登记一致，核对纪律 v4 摘要相符。第零步未见原派发理由与已读普通依据矛盾。C755 只取本项节录和范围字段。[C01][C11][C12][C13][C14]

- 前提 C02–C07 对应结论及第 2、3 项。C08–C10 对应第 1 项。第 3 项所需实际产物绑定未取证。
- 范围与工具 C01、C11–C14。补定位背景是本人 dev34 普通代码、规格及本机准备审查。逐项工具调用及扫描见 `records/command_scan_28f.txt`。[C15]
- 首次文件定位命令因 PowerShell 的 `foreach` 管道语法在解析处停止。首错证据为工具输出 `a4a593`。唯一修订先收集再格式化同一组结果，脚本前后摘要一致。说明、首错摘要、修订脚本和实得输出均在 `records`。[C15][C16][C17][C18]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AB_WOMD_OFFSET_28F.md | 6b67d22df6e4629dcb0b862fe975b2e268b753b2e95d1a02b0a3f4fe54a9a34a
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\scoring.py | 2b121c92a1979045b66646522fa6f2170fd6d62a777d334ac5ed7e196c850ea3
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
C06 | sha | T5\cl893_autobot_rehearsal_result_review\GATE_CL436_FORMAL_EVO_LOCAL.md | c8cc8cdeb92da30103f1592800cea87b24f4098768c1fbd0e87248932f44e25d
C07 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C08 | sha | T5\cl1329_keyan11\ruler_1225\t2_01.py | 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
C09 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AB_WOMD_OFFSET_28F.txt | a86fc2bb9a8c3438fe9ac566d1581eb54fe613603746e8e11f930a21150087c4
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ab_scope_28f.json | f2561276837973daf72c92a6f5f8a8a996a882d35f40d3f9d2fdf06213aba9c2
C13 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C14 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ab_offset_28f\records\command_scan_28f.txt | f3ad8d4f57de12d31dc10d5386d3c435bf67d6136454ad5262959aba0af1f290
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ab_offset_28f\records\locate_offset_sources_first_28f.txt | fce122894e772089be9be8c045556b946e49c94045bd7c508e3ffa69494cb0f7
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ab_offset_28f\records\locate_offset_sources_28f.ps1 | d6bd91e4393cdb1aef9ddf3d7146b25ce085a97ec542a2a8857c51e2056c0b9a
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ab_offset_28f\records\locate_offset_sources_28f.txt | a8ca45a0155e8d09956ad4664abecea388ddde5e28b25dc25f371a18a9ecf41c
```
