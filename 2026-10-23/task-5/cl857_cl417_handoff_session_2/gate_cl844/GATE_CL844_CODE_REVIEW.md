# CL844 代码审查的独立把关与条文处置

级别 1 — 本件是可复核的静态审查处置，不批准一次性访问；若判断有误，可在正式走查与签字前改正。
Action: none
写于 2026-12-01 16:34，CL765 M_Y terminal originals handoff(2)。使用已同步的 research-core [C40]、CL635 核对纪律 v4 [C01]、提交检查 v5。输入为代码审查 [C37]、修订 r4 [C02]、裁定 r5 [C03] 与下列绑定原件；写入本 gate_cl844 新目录；下游为 CL770 实现派发、修订签字与真实放行走查；本件无服务器或 GPU 花费。

**决定：主要实现发现采纳，但不是原样盖章。** 旧 J 宽度触发、四处 SE、逐 Q 报告、有效回执后发布追加位、第二对启用均须在正式放行前补齐。代码审查把“未显式记录 float64”写错了一部分，已在第 06 项纠正。B7 原来只验收合成演练，不能把正式接入尚未完成反称旧验收失败。[C51][C54][C55][C56][C57][C58][C41][N01]

**条文决定：出最小修订 r5。** r4 的暂定行只写“仍在训练或验收中”，而 M4 明定未预训时触发后才开训；已触发但等待资源/启动的状态没有文字归属。旧稿还把“未启动”列在不可用中。r5 把该行改为“仍待启动、训练或验收完成，且尚未确定不可用”，并明确等待本身不等于不可用。已确定无合法完成路径，仍转不可用；完整性事故仍停报。这是有序表的真实条文缺口，不是为了代码缺口另造规则。[C77][C78][C79][C44][N01]

## 1 三列把关记录

路径缩写：B = `cl770_cl417_eval_implementation/cl770_resume_01/b_eval`；P = `cl826_cl417_pc_train_scoring`；A = `cl844_cl417_design_amendment_01`；均相对 T5。项目号是本记录编号；括号为被审报告位置。事实来自列出的源码；必要性、分类和处置是本次独立判断。[C37][N01]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 01 触发、oracle、测试（§1.1） | B/d5.py:107–123；d5_oracle.py:89–109；b7_stages.py:108–117；test_d5_oracle.py:137–167；ACCEPTANCE_D5_ORACLE.md:10 [C51][C52][C53][C54][C18] | 对；必要；实现。三指标已算但只用 J 宽度。J 窄且 H 排零是反例。同步生产、独立参考、调用者及验收说明；S3 仍以签字为准。[N01] |
| 02 M1 与逐 Q 终局（§1.2） | B/d5_reports.py:34–43,69–85；b7_stages.py:108–117 [C56][C54] | 对；必要；实现。返回数值不等于形成完整报告。主域逐 Q 排他句子与已登记敏感性须进入正式消费链。排队文字另归第 03 项。[N01] |
| 03 等待启动（§1.2 末句） | A/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md:60,73；冻结设计:196；CONFIRM_CL844_r3_CODEX.md:27 [C77][C78][C79][C44] | 对；必要；条文。r4 修掉遮蔽不可用的问题，却把“仍待训练完成”缩成“仍在训练”，漏了触发后排队。仅此出 r5；不延长不可用已确定后的等待。[N01] |
| 04 M2 有效车号与四支持（§1.3） | B/d5_reports.py:11–31,69–85 [C55][C56][C81] | 对；必要；实现。名册车号与有效贡献车号不等价；现函数没有 SE。首对原支持与共同支持首对不可互抄；共同支持第二对、逐日合并也各算；不能丢掉空块留一后缩 n。[N01] |
| 05 触发发布（§1.4） | B/b7_flow.py:102–108；b7_stages.py:111–117；封装源码:42–47（源码身份见 code_inputs.txt）[C57][C83][C54][C29] | 对；必要；实现。阶段 pass 既非追加也非不追加。须核验真实回执身份、结果与封存状态，再发布一个决定位；状态与科学决定分开，原因不外泄。[N01] |
| 06 回执字段（§1.4 第二段） | B/b7_stages.py:113–117，特别是 114 [C58] | **部分不对，改写采纳。** variance 字符串已经显式含 dtype=numpy.float64，不能声称“未显式记录 float64”。仍缺时间与真实两臂门回执链，也未表达三指标可用性；统一算术精度的声明和证据可在正式实现补齐。实现缺口成立，文字事实纠正。[N01] |
| 07 M4 正式衔接（§1.5） | B/b7_flow.py:12–16,50–117；b7_prepare.py:183–208；freeze_b7.py:7,20–24,39–45；release_provenance.py:1–34；REAL_RELEASE_BINDINGS.md:5,9 [C83][C90][C89][C85][C19] | 对；必要；实现。既有入口是首对合成演练，没有第二对全流程。不要要求工程上的特定阶段表或调度器；执行方自行选择能保持候选绑定、授权、验收次序和首对独立性的实现。[N01] |
| 08 “只公开一位”历史说法（§2） | B/b7_flow.py:108；源码封装:42–47；旧验收:24,29–33 [C57][C29][C41] | 应区分条文与实现；原文一位要求正确，当前代码只公开阶段状态，不能推定一位路径已走通。旧验收明确列未来接入，保留其合成范围。[N01] |
| 09 门/回执未齐（§2） | B/d5.py:107–116；d5_oracle.py:89–103；b7_stages.py:111；b7_flow.py:102 [C59][C52][C54][C83] | 对；必要；入口实现。all(空序列) 为真及默认封存真不可当门证据；父进程正常合成路径的 gate 保护不等于独立调用也安全。oracle 严格元组仍不替代实际回执。[N01] |
| 10 留一复用（§2） | B/d5_reports.py:19–31；P/run_02/cl826_score_train_r2.py:212 [C55][C86] | 对；必要；实现适用域。七车历史支持可以复用其点值；不推广为新 M2 的通用实现。[N01] |
| 11 CL826 第 46 行（§2） | P/GATE_CL826_TRAIN_POSITIVE_CONTROL.md:46；run_02/cl826_bound.py:64–101；cl826_score_train_r2.py:231–296 [C80][C64][C65][C91] | 对；必要；记录更正。名册、块、缓存、模式、输入、分片和导入包均可影响读数。独立重聚合不能替代身份审计；另件收窄，原件不覆盖。[N01] |
| 12 H5Truth/同句柄（§2） | P/run_02/cl826_capture_targets_r2.py:27–64,94–144；cl131_post_seed2_tools/tools/cl131/scoring.py:55–71 [C66][C67][C22][C25] | 在已读调用范围正确；不提新修改。保证路由句柄与外链文件身份，不夸大为所有外链源全程同一底层句柄；未声称重验远端执行。[N01] |
| 13 块映射、配对、台账（§2） | cl799_build_01/resume_supp01/check_membership_241.py:35–54,70–124；P/run_02/cl826_score_train_r2.py:35–55；capture:94–144 [C68][C21][C66] | 代码支撑成立；不同审计互不替代。此处确认静态检查能力，不重新签远端身份或原 actions 表。[N01] |
| 14 P6 与导入（§2） | P/run_02/verify_cl826_p6_supp01.py:52–81,103–130,164–175；run_01/verify_cl826_p6.py:139–149；score:264–296 [C82][C69][C65] | 对；判据严格正点/正带成立。run_02 本机同名依赖未在该位置找到，不能推断远端缺件；正式包加载身份由执行方在走查中闭合。此记录不撤销原 P6 结果。[N01] |
| 15 两个重算脚本与 SE（§3） | P/gate_recompute/recompute_cl826_d5.py:1–80；estimate_dev_halfwidth.py:19–50；A/codex/records/verify_review.py:41–47 [C27][C28][C70] | 对；必要；来源更正。recompute 没有刀切 SE，estimate 算观测日级 SE/情景；刀切来源是既存 verify_review，与下节绑定。[N01] |
| 16 覆盖（§3 数字表） | P/run_02/cl826_bound.py:75–90；score:207–212；recompute:26–37；recompute.stdout.txt 的 ROSTER/RAW_DIRECTION [C64][C86][C30] | 支持 X19/Y20、12940 窗、X5/Y2 车；静态生产者与既存已公开输出相符。[N01] |
| 17 J/e_X/e_Y/δ 与取整（§3） | score:208–219；recompute:50–72；verify_review:48–54；verification.txt [C86][C27][C32][C33] | 点和向外取两位端点支持裁定 r5。重聚合复用同一 band，不能称独立区间算法；独立 oracle 另在合成范围。[N01] |
| 18 较差日数（§3） | recompute:74–80；recompute.stdout.txt 的 RAW_DIRECTION [C87][C30] | 16/19、18/20 为原向日差的正值计数；保持三级权重，非原始逐窗胜负计数。[N01] |
| 19 留一范围（§3） | score:212；d5_reports:24–29；verify_review:41–47；CL826_OMIT_ONE_POINTS.csv [C86][C55][C70][C39] | 1.557253916 至 4.473632663，披露为 1.56–4.47；描述成立，不增加因果或覆盖资格。[N01] |
| 20 刀切 SE（§3） | verify_review:41–47；verification.txt；本轮 verify_gate_inputs.stdout.txt [C70][C33][C38] | 核实 2.0911245653870982 mm，既存输出九位吻合，三位为 2.091、两位为 2.09；并非与十进制 2.091 精确相等。七个有效车号留一均有两块，历史计算适用。[N01] |
| 21 观测日级 SE（§3） | estimate_dev_halfwidth.py:19–28；d5.py:21–40,63–67；estimate.stdout.txt [C71][C72][C31] | 1.518058346737906，公式 sqrt(sX²/nX+sY²/nY)/2 与 D5 观测 SE 同量；不是半宽/1.96，也未声称两个遍历序逐位相等。[N01] |
| 22 H/Hdel 带（§3） | metrics.py:63–76；score:207–212；recompute:39–47,66–72；verification.txt [C74][C86][C88][C33] | 数字支持；保留 Hdel 未独立对回远端 actions 的限制。函数公式正确不等于原动作身份本轮已重新核完。[N01] |
| 23 名义 95%（§3） | d5.py:66；d5_oracle.py:82–83 [C76][C10] | 两侧分位对应名义水平；不证明覆盖率，披露保持。[N01] |
| 24 半宽情景（§3） | estimate_dev_halfwidth.py:29–50；estimate.stdout.txt [C28][C31] | 对；只估 J 宽度情景，不是 S3 总追加率。裁定未引用概率，无需改其英文数字；不再据此下新资源决定。[N01] |
| 25 四模型身份（§4.1） | d5_reports.py:46–49,72–76；d5.py:79–83 [C60][C61] | 对；必要；实现。各对内部一致、共同 ID、日集合及计数相同仍不能排除跨对录制重映射。可在权威 metadata 入口证实四方一致，不强制重复实现同一检查。[N01] |
| 26 参考超差（§4.2） | metrics.py:99–112；check_local_b_contracts.py:42–43；b7_stages.py:72–94 [C62][C63][C07] | 对；必要；调用者约束。数值比较返回统计而非抛错本身不是函数错误；正式调用者须消费差异并挡后续。B3 失败须在新标签访问前停；每臂同臂失败须挡 T3。[C42][N01] |
| 27 科学 stdout（§4.3） | cl131 scoring.py:159–194；CL826 score:226–228；封装源码:75–94 [C73][C21][C29] | 对；必要；保留封存输出性质。训练授权日志不等于可公开 dev 日志；复用隔离方式由执行方决定并检查错误路径。[N01] |
| 28 单次/重启（§4 建议） | 封装源码:34–39,62,75–94；冻结稿:179,212 [C29][C04] | 限定采纳。防覆盖不等于跨新根防重复读取；事故保全停报是必要性质。没有目录 fsync 或自动恢复不单独成为否决项，也不要求为了此任务新建崩溃恢复系统。[N01] |
| 29 既有算术（§4 末段） | d5.py:17–70,77–104；metrics.py:48–75；d5_reports.py:77–84 [C84][C74][C75][C76] | 接受已读范围：共同有效窗、录制/日权重、Y 取负、D5 与逐日合并不倍增日数；不因新增触发重写估计量。[N01] |
| 30 范围、拒绝、回执（末节） | CODE_REVIEW:69–73；records/code_inputs.txt；CLAIMS_CODE_REVIEW_CL844_CODEX.txt 与 _2；本轮核对输出 [C37][C29][C38] | 35 条摘要全匹配。原拒绝是数字表表头的行号引用缺标签，非科学结果失败；最终 PASS 绑定指定审查字节。本轮全文对照指定实现和四说明，不以摘要一致代替代码判断。[N01] |

## 2 刀切来源闭合及交接纠正

**交接说错了。** 交接第 2 项称需要另存脚本，末段又称“2.09 mm 是一次性命令、未存脚本”；在这次交接之前，CL844 已保存计算者与输出。该补存任务作废，直接绑定既有来源；保留旧交接原件，不能把后补脚本冒充历史生产者。[C43][C32][C33][N01]

来源脚本 A/codex/records/verify_review.py；刀切输入 P/run_02/CL826_OMIT_ONE_POINTS.csv。脚本还读取派工/回执/绑定文档摘要、CL826 把关原件、既存 recompute.stdout 和 J_daily_tables，以完成其他校验；刀切分支只消费 CSV 中 metric=J 且 omit_kind=vehicle 的 e_mm。不是从日级 SE 或带宽逆推，也不是 d5_reports 自动产生的 SE。[C70][C32][C39][C33]

本轮保存后运行 verify_gate_inputs，先固定摘要，再独立按七个留一值复算；输出证明九位与旧输出一致，三位为 2.091，七次留一后的 X/Y 日数均非零。结果仅属固定拟合的描述性 SE，Y 只有两车，不用于门或新置信区间。[C45][C38][N01]

## 3 CL770 的既有裁定不可丢

旧把关曾建议删掉 B4 store/特征接入，但负责人随后明确改判：保留本臂 store 与切片、核 H/Hdel，禁止新策略输出/特征表；先保存评分与 store，convert 可离线重跑，访问已消费不返还。B3 与本臂对账两项都做。新实现派发继承该裁定，不能依据旧把关或代码尚缺而把它删掉。[C41][C42][N01]

## 4 阅读、角色关闭与限制

全文静态对照：B 的 12 个 Python 与四份 Markdown；CL826 指定四脚本、CL131 scoring、CL799 membership、两个重算脚本，以及 run_01 的实际 verdict 依赖；CL844 审查和三轮意见、当前修订/裁定、冻结设计、CL826 把关、旧 CL770 把关及其改判。数值采用同摘要已发布输出并独立复算上述 SE。定位与读过范围存 records/reading_inventory.jsonl，阅读命令因显示截断的部分已按范围补读；清单不等于验证结论。[C29][C37][C38][C41][C42][N01]

按本次静态审查角色关闭而未重新全文审计：未变化的 CL131 common/cache_build/ledger、ego_scorer/reference_predictors、真实 F3 CLI、CL169 store/CL173 convert 及 CL826 收尾封包工具。它们不是本件运行/放行对象；其真实接入、实际加载包与输入血缘保留给 CL770 正式放行的前提表，不在本件获得运行正确性结论。受保护标签与封存判断目录未打开，未连接服务器；远端动作原件、部署与当前资源不可由本轮认证。[C37][C42][N01]

我的纠错：记录交接的“未存脚本”错误，撤回重复补存；记录审查 float64 说法过宽；记录 CL826 “不进入读数”过宽。本轮阅读工具出现终端编码错误后改 UTF-8，并有不存在 README 的查找失败，均未运行科学评分或改变判据。过程记录保留，不算科学测试拒绝。[C43][C58][C80][N01]

尚需负责人签认 S3、修订 r5 和裁定 r5（连同版本引用及来源附记）；这些签认也不等于 dev 解锁。实现交付及真实放行仍须按绑定入口完成走查。[C02][C03][N01]

SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md 本件审查对象与产生 r5 的基线，非当前执行版本
SUPERSEDED-OK d5.py d5_oracle.py 与 d5_reports.py 是并存的独立参考和报告模块，不是 d5.py 的替代版本

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C03 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_flow.py | 2dcdbfda68571967633f9f4f84bcd34d96ce4795cee23de7c27381759006fac0
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_prepare.py | 296943977bd8be7cc79ddad063cacbbb128d8177e0841f069a22fbc48618a530
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 73260c41c18020b7cdde20bd2c1725f0f249ef4a523831f683dd49223e429197
C08 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 8905fc3af11df6942b7ccea1651cc75905eb48d48cbaf5787747367988a38f1d
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_oracle.py | d4699ff559a4c294c5bf7576ef4c3377cde2da3eaeb74aadbf77e582013d7a93
C11 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C12 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\freeze_b7.py | 694d57230711bdf083126d0de78ebdffb555d6119c40d59c9092a50e0f8eb93f
C13 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C14 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\release_provenance.py | 2cf4da8ecb82a54b5565822ec40fbfbbe970c7f20a9526e338d462367712a130
C16 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\test_d5_oracle.py | f7d9069f2284b9c82aae8b3baf1bf32b92d37924d74e62409b1e44379b4bf02c
C17 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_CL770_B7.md | f0d3224a4db08da20ebcf20e52424a7e75904a440fce7a83cf19902ba1ba4f9b
C18 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_D5_ORACLE.md | a0ba27c0e019b477be77ed2599e5c265fff4bb285667ce62d1eb6ff478c1bf6a
C19 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\REAL_RELEASE_BINDINGS.md | c2c9935e39eea559bfcf781d979614c9ea7f99da939f36247418d19fb4abcdca
C20 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\UNLOCK_AND_ACCESS_PLAN.md | 385875a826914fb9734637c2a0d22310133805f71162cb59b47b895f7df9b104
C21 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5
C22 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_capture_targets_r2.py | 1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4
C23 | sha | T5\cl826_cl417_pc_train_scoring\run_02\verify_cl826_p6_supp01.py | c4a9131e1faaefcafae1871b8b342a9978857619668136b6b3bcf8148ece8d60
C24 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11
C25 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C26 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 7040b83921e389402ba4d636023adaca8966c418d3f260070e321d390f213504
C27 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 031be83525aea24738d8fe7854a85ea7750041790d7ceba6a826c0426992e55c
C28 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate_dev_halfwidth.py | 05cabaffc42e87600b908d49d7e46c17c6e1fbb272370ed3fbd81502d64b68a0
C29 | sha | T5\cl844_cl417_design_amendment_01\codex\records\code_inputs.txt | 15b131fb286517d94aace5baf32d937594948861c2164737303b6e2228a891fe
C30 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C31 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate.stdout.txt | 0ca1008c3316601099383f6c0b6a25af3713453508a963ff9d201c547c49c275
C32 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | b2ecaa9e9b1f467ffea8d1a56fa8b7a6048ac3d6b479679e88bdcf3ce4aa687e
C33 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verification.txt | ea237a4b610121817dde725809678810a1623503ecc21e66f44d39deafb39a05
C34 | sha | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4
C35 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C36 | sha | T5\cl844_cl417_design_amendment_01\DISPATCH_CL844_CODE_REVIEW.md | 777eff2ada65ffd618c9dcc87b7309bb911cf1014eccefcc8b2f8b1bd0144ae7
C37 | sha | T5\cl844_cl417_design_amendment_01\codex\CODE_REVIEW_CL844_CODEX.md | 365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5
C38 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.stdout.txt | 3b74c30301f77169a918371a5f8d06f3d8491146e2c3e198d8ff10fae60c36e5
C39 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C40 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C41 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C42 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C43 | sha | T5\cl857_cl417_handoff_session_2\HANDOFF_CL857_CL417_SESSION_2.md | 6bb441728a4afd37c4444d9a3e7704812fd92d8ced3ba8ac55913010243bcf42
C44 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md | b47738000b85bbe31c8ed5f4db1c362cc23d1bc11eb58319f307929187f53ad3
C45 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.py | ddda1c4b26797c55c43fa956b38d429ba9a74ffeafbb0a8e9fc243594cb819ea
N01 | nocode | Independent scientific judgement, proposed requirements and explicitly conditional approval advice; not claims of implemented or deployed behaviour.
C51 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 122 | contains "return dict(base, branch="append" if width > DELTA_MM else "precision_met","
C52 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_oracle.py | 108 | contains "append=width > DELTA, half_width=width, comparison=relation)"
C53 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\test_d5_oracle.py | 137 | contains "def test_decisions(oracle, production, results):"
C54 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 111 | contains "decision = d5.decide((True, True), True, contrasts["J"]["e"])"
C55 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 21 | contains "result = {}"
C56 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 85 | contains "}"
C57 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_flow.py | 108 | contains "publish(name, "pass")"
C58 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 114 | contains ""variance": "numpy.var(x, axis=-1, dtype=numpy.float64, ddof=1)","
C59 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 112 | contains "if not all(f3_pass):"
C60 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 75 | contains "if counts != second_counts or any(a.keys() != b.keys() for a, b in zip(first, second)):"
C61 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 81 | contains "raise ValueError("paired window identity changed")"
C62 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 111 | contains "stat["max_abs_diff_mm"] = max(stat["max_abs_diff_mm"], delta)"
C63 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 43 | contains "assert all(row == {"equal_count": 1, "max_abs_diff_mm": 0.0} for row in reports.values())"
C64 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 80 | contains "for row in rows:"
C65 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | 282 | contains "if args.mode == "preflight":"
C66 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_capture_targets_r2.py | 144 | contains "values = source.get(wid)"
C67 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 69 | contains "def get(self, wid):"
C68 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 49 | contains "expected = {block: False, other: True}"
C69 | line | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | 142 | contains "ex, ey = intervals["e_X"]["point"], intervals["e_Y"]["point"]"
C70 | line | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | 44 | contains "print(f"Released daily J sha={digest(daily)} nX={len(days['X'])} nY={len(days['Y'])} observed analytic SE={se:.9f} mm")"
C71 | line | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate_dev_halfwidth.py | 24 | contains "se_train = np.sqrt(sx2 / len(x) + sy2 / len(y)) / 2"
C72 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 40 | contains "se = np.sqrt(variance)"
C73 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 194 | contains "print(json.dumps(score_ledger(a.ledger, a.cache, truth, a.scorer_dir, a.out)))"
C74 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 72 | contains "hdel = max([0.0, *removals.values()]) if count > K else 0.0"
C75 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 77 | contains "pooled = tuple({key: (values[key] + following[key]) / 2 for key in values}"
C76 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 66 | contains "qlow, qhigh = np.quantile(t, (0.025, 0.975), method="linear")"
C77 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 60 | contains "\| 已追加，第二对仍在训练或验收中，且尚未确定不可用 \| 首对原支持与原记录标"暂定"，不放行方向（两种触发都适用）；这是过程状态，不是终局句子 [N01] \|"
C78 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 73 | contains "6. 追加后：已提前训练的，启用已绑定的候选；未提前训练的，按第 3 条的绑定开训。两种情况都逐臂过 F3、全量打分、T6、同臂对账，再到合法终局 [N01]。"
C79 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 196 | contains "\| 已触发追加，但第二对因任何原因不可用 \| 包括未启动、中断、第二对任一臂身份／管线验收失败、F3 或 T6 未过、标签不能对账等。只报有效封存的首对并标“已触发追加，重复结果不可用”，记录原因，不做第三对。此为追加不可用的终局；仍须按 §7 核齐其余 dev 前提并另获 7b 批准。 \|"
C80 | line | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 46 | contains "- 未读：评分脚本 r2 的 `report_arms` 之外的参数解析段；`cl826_bound.py`；`seal_cl826_delivery.py` 等收尾工具。它们不进入读数，读数已由我独立重算覆盖。"
C81 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 12 | contains "selected = [(table, coefficient) for table, coefficient in zip(tables, coefficients) if coefficient]"
C82 | line | T5\cl826_cl417_pc_train_scoring\run_02\verify_cl826_p6_supp01.py | 164 | contains "original_results = [inspect_case(core, d5, roster, inputs, "original", spec) for spec in CORRECT]"
C83 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_flow.py | 102 | contains "if all(gates.values()):"
C84 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 99 | contains "signed[block][day] = float(-mean if block == "Y" else mean)"
C85 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\release_provenance.py | 13 | contains "def verify_arm(registered, lineage, cache, ledger, score, store, features, new_slice):"
C86 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | 212 | contains "omit_one=d5_reports.omit_one(tables, roster, identities))"
C87 | line | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 74 | contains "j = tables("J")"
C88 | line | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 43 | contains "p = per[r["window_id"]]"
C89 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\freeze_b7.py | 7 | contains "FILES = ("b7_flow.py", "b7_prepare.py", "b7_stages.py", "sealed_eval.py", "d5.py", "metrics.py")"
C90 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_prepare.py | 183 | contains "def main():"
C91 | line | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 97 | contains "need(common.sha256_json(header) == CACHE_SEMANTIC and header["split"] == "train" and"
```
