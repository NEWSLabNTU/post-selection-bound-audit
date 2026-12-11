from pathlib import Path
import re, hashlib, json
R=Path(r'D:\Codex\2026-10-23\task-5')
O=R/'cl857_cl417_handoff_session_2/gate_cl844'
B='cl770_cl417_eval_implementation/cl770_resume_01/b_eval/'
P='cl826_cl417_pc_train_scoring/'
A='cl844_cl417_design_amendment_01/'
claims={}
# All digests below were returned and read in the input-verification tool result.
for line in (R/A/'codex/CODE_REVIEW_CL844_CODEX.md').read_text(encoding='utf-8').splitlines():
    if re.match(r'C\d+ \| sha \| ',line):
        k,_,p,h=line.split(' | '); claims[k]=line
claims['C37']='C37 | sha | T5\\'+A.replace('/','\\')+'codex\\CODE_REVIEW_CL844_CODEX.md | 365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5'
claims['C38']=r'C38 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.stdout.txt | 3b74c30301f77169a918371a5f8d06f3d8491146e2c3e198d8ff10fae60c36e5'
claims['C39']=r'C39 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23'
claims['C40']=r'C40 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38'
claims['C41']=r'C41 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0'
claims['C42']=r'C42 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903'
claims['C43']=r'C43 | sha | T5\cl857_cl417_handoff_session_2\HANDOFF_CL857_CL417_SESSION_2.md | 6bb441728a4afd37c4444d9a3e7704812fd92d8ced3ba8ac55913010243bcf42'
claims['C44']=r'C44 | sha | T5\cl844_cl417_design_amendment_01\codex\CONFIRM_CL844_r3_CODEX.md | b47738000b85bbe31c8ed5f4db1c362cc23d1bc11eb58319f307929187f53ad3'
claims['C45']=r'C45 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.py | ddda1c4b26797c55c43fa956b38d429ba9a74ffeafbb0a8e9fc243594cb819ea'
claims['N01']='N01 | nocode | Independent scientific judgement, proposed requirements and explicitly conditional approval advice; not claims of implemented or deployed behaviour.'
def lc(k,p,n):
    s=(R/p).read_text(encoding='utf-8-sig').splitlines()[n-1].strip().replace('|',r'\|')
    claims[k]=f'{k} | line | T5\\'+p.replace('/','\\')+f' | {n} | contains "{s}"'
for k,p,n in [
('C51',B+'d5.py',122),('C52',B+'d5_oracle.py',108),('C53',B+'test_d5_oracle.py',137),
('C54',B+'b7_stages.py',111),('C55',B+'d5_reports.py',21),('C56',B+'d5_reports.py',85),
('C57',B+'b7_flow.py',108),('C58',B+'b7_stages.py',114),('C59',B+'d5.py',112),
('C60',B+'d5_reports.py',75),('C61',B+'d5.py',81),('C62',B+'metrics.py',111),
('C63',B+'check_local_b_contracts.py',43),('C64',P+'run_02/cl826_bound.py',80),
('C65',P+'run_02/cl826_score_train_r2.py',282),('C66',P+'run_02/cl826_capture_targets_r2.py',144),
('C67','cl131_post_seed2_tools/tools/cl131/scoring.py',69),
('C68','cl799_cl417_positive_control/cl799_build_01/resume_supp01/check_membership_241.py',49),
('C69',P+'run_01/verify_cl826_p6.py',142),('C70',A+'codex/records/verify_review.py',44),
('C71',P+'gate_recompute/estimate_dev_halfwidth.py',24),('C72',B+'d5.py',40),
('C73','cl131_post_seed2_tools/tools/cl131/scoring.py',194),('C74',B+'metrics.py',72),
('C75',B+'d5_reports.py',77),('C76',B+'d5.py',66),('C77',A+'AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md',60),
('C78',A+'AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md',73),
('C79','cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md',196),
('C80',P+'GATE_CL826_TRAIN_POSITIVE_CONTROL.md',46),('C81',B+'d5_reports.py',12),
('C82',P+'run_02/verify_cl826_p6_supp01.py',164),('C83',B+'b7_flow.py',102),
('C84',B+'d5.py',99),('C85',B+'release_provenance.py',13),
('C86',P+'run_02/cl826_score_train_r2.py',212),('C87',P+'gate_recompute/recompute_cl826_d5.py',74),
('C88',P+'gate_recompute/recompute_cl826_d5.py',43),('C89',B+'freeze_b7.py',7),
('C90',B+'b7_prepare.py',183),('C91',P+'run_02/cl826_bound.py',97)]: lc(k,p,n)

def save(name,body,ids):
    body=body.rstrip()+'\n\n```claims\n'+'\n'.join(claims[x] for x in ids)+'\n```\n'
    p=O/name
    if p.exists(): raise RuntimeError('refuse overwrite '+str(p))
    p.write_text(body,encoding='utf-8')
    print(str(p)+'\n'+hashlib.sha256(p.read_bytes()).hexdigest())

body=r'''# CL844 代码审查的独立把关：接受主要实现结论，纠正一项事实；条文仅补排队状态

级别 1 — 本件是可复核的静态审查处置，不批准一次性访问；若判断有误，可在正式走查与签字前改正。
Action: none
写于 {{NOW}}，CL765 M_Y terminal originals handoff(2)。使用已同步的 research-core [C40]、CL635 核对纪律 v4 [C01]、提交检查 v5。输入为代码审查 [C37]、修订 r4 [C02]、裁定 r5 [C03] 与下列绑定原件；写入本 gate_cl844 新目录；下游为 CL770 实现派发、修订签字与真实放行走查；本件无服务器或 GPU 花费。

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
'''
save('GATE_CL844_CODE_REVIEW.md',body,list(claims))

body=r'''# CL826 把关读取范围收窄补记 01

级别 1 — 错把数值重算当身份核验会给后续放行错误依据；本件补正说明，不重跑已发布读数。
Action: none
写于 {{NOW}}。使用 research-core [C40]、CL635 纪律 v4 [C01]、提交检查 v5。输入为原把关、绑定代码及已发布重算；输出为本新件；下游为裁定与放行前提；无服务器花费。

原把关第 46 行“它们不进入读数，读数已由我独立重算覆盖”说得过宽，撤回该解释；原文件和原回执保留。[C80][N01]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 名册、块和缓存 | run_02/cl826_bound.py:64–101 [C64][C91][C24] | 确定输入身份与有效支持，会影响读数。不能用输出的日表重算替代这些检查。[N01] |
| 模式、导入、分片和调用 | run_02/cl826_score_train_r2.py:231–296 [C65][C21] | 参数/生产入口控制读什么、如何产出与何时调用报告，属于读数链。本轮已全文检查这两份代码。[N01] |
| 独立重算的实际能力 | gate_recompute/recompute_cl826_d5.py:26–72 [C27][C88] | 独立重建日表和点值，区间复用同一 band；只对回逐窗 J/H，Hdel 没有独立追到远端 actions。数值一致不能证明源身份或完整部署链。[N01] |
| 收尾封包工具 | 原把关:46；CODE_REVIEW:71 [C80][C37] | 本补记不认证未审计的封包工具。它们按角色关闭，本件不执行封包、改动原件或声称历史部署已重新验证。[N01] |

收窄后的正确表述：在所绑定训练产物与原身份凭据的范围，重聚合支持既有数值与 FAIL；原运行身份、名册、来源和部署仍分别由对应审计证据支撑。本轮静态检查补上 bound 和评分入口的阅读，不能追溯改变原先“读过什么”的历史。[C35][C21][C24][C30][N01]

判读不变：e_Y(J) 为负，FAIL 照记；本件不将 FAIL 改成 PASS，不提出新的正对照或测 m，不批准任何 dev 解锁。[C30][C03][N01]
'''
save('ADDENDUM_CL826_GATE_READING_SCOPE_01.md',body,['C01','C03','C21','C24','C27','C30','C35','C37','C40','C64','C65','C80','C88','C91','N01'])

# Minimal new amendment; preserve the r4 operative text except for the pending-state clause.
src=(R/A/'AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md').read_text(encoding='utf-8')
old=src.splitlines()[4]
src=src.replace('修订 01 草稿 r4：','修订 01 草稿 r5：',1)
src=src.replace(old,'写于 {{NOW}}，CL765 M_Y terminal originals handoff(2)。使用已同步 research-core [C29]、CL635 核对纪律 v4、提交检查 v5。本页替代未签 r4 [C28]；相对 r4 只补 M3 暂定状态中的等待启动，以及它与不可用的边界。M1–M4 的其余科学规则保持 r4；实现缺口另外走放行走查。输入与理由见下文和前序绑定；写入本新件；无运行或花费；经负责人按确切字节签字后生效。[N01]')
src=src.replace('| 已追加，第二对仍在训练或验收中，且尚未确定不可用 |','| 已追加，第二对仍待启动、训练或验收完成，且尚未确定不可用 |')
needle='第 200 行：合并算术不变；'
src=src.replace(needle,'等待资源或启动本身不构成“第二对不可用”；按事前权限/恢复规则已确定不能合法完成时，转不可用行，不能继续暂定；完整性事故仍优先停报。本说明覆盖原第 196 行“未启动”的等待情形，不增加运行、重训或第三对权限。[C16][C23][N01]\n\n'+needle)
src=src.replace('SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md', 'SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md 本文件替代它，旧稿保留用于精确差异核对\nSUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT.md',1)
src=src.replace('N01 | nocode |', 'C28 | sha | T5\\cl844_cl417_design_amendment_01\\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2\nC29 | sha | T5\\cl841_research_core_current_copy\\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38\nN01 | nocode |',1)
target=R/A/'AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md'
if target.exists(): raise RuntimeError('new r5 already exists')
target.write_text(src,encoding='utf-8')
print(str(target)+'\n'+hashlib.sha256(target.read_bytes()).hexdigest())
import difflib
(O/'records/amendment_r4_to_r5.diff').write_text(''.join(difflib.unified_diff((R/A/'AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md').read_text(encoding='utf-8').splitlines(True),src.splitlines(True),fromfile='r4',tofile='r5')),encoding='utf-8')
