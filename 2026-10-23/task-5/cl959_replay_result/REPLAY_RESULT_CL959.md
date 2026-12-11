# 回放结果：无上文预演能否在发出前找出已记录的停因（M3 检验）

级别 1 - 写错的代价是负责人按不准的命中数决定 M2、M3；恢复途径是九份原始报告与封存的计分规则都在本文件夹与封存文件夹里，可重新计分。
Action: none
写于 2026-12-05 11:21，会话「防错架构」。依据负责人批准回放的原话 [C01]。

## 0 结论

- 按事先封存的计分规则，十个已知停因找出 4 个（c、h、i、j），低于采纳线 5 个；三份对照派发上的拦停旗标全部属“真缺陷”或“一句话可答”，没有需要补充件的误报。所以封存的采纳规则（命中不少于 5 个且对照旗标全属这两类）没有满足。
- 找出的 4 个都是“派发自己的句子之间、或句子与已绑定文件之间”的矛盾；漏掉的 6 个里，有 4 个的证据在服务器上或在派发没有绑定的文件里（b、e、f、g），子会话按设计拿不到。
- 停因以外，子会话在停步派发上还找出了后来确实被别的轮次查出的缺陷（第 4 节），在对照派发上找出了两处真缺陷。

## 1 做法

- 九个单元：停步派发六份（统筹 CL878 r2、CL886_b、CL934、CL949；「模态翻转做强」CL887 r2、CL894），顺利跑完的对照三份（CL891、CL900、CL944）。每份都是当时发出的那一版，摘要与台账所记一致。[N01]
- 每个子会话只拿该派发与它自己声明块、访问块里绑定的文件；绑定的目录只取派发发出之前已存在的文件；受保护样式的名字、单个超过 5 MB 的文件不给；服务器路径告知不可得。九个子会话用同一份指令，不提停步，不区分哪份是对照。暂存包的摘要清单见 [C03]。[N01]
- 计分规则与我的概率在子会话启动前封存在单独文件夹 cl956s_error_architecture_replay_prior，摘要前缀 ddfb0b45（文件名含封存字样，提交检查按设计不读，故不绑声明；结果回来后我在设备上核过摘要未变）。九份报告由子会话自己原样写入文件，本文件夹里的就是原文。[N01]

## 2 计分（停因出自台账；判定照封存规则：须点出具体冲突及其为何拦停）

- a CL878 r2，末帧误差写盘可还原真值、规格禁止 [C05]：未中。报告点到该列不在规格允许的类别里，但当作签了修订就能解决的次要项 [C06]，没有点出“可还原真值”。
- b CL886_b，停报条件与验收检查器构造提供器冲突 [C07]：未中。报告未提；检查器不在本地材料里。
- c CL886_b，读取器写死 70 GB 磁盘检查 [C08]：命中。报告指出工具实际执行的磁盘规则含 70e9 的保留量，与派发写的规则不同 [C09]。这是十条里唯一需要判断的一条；不计它则为 3 个，结论不变。
- d CL886_b，门回执名含受保护词、放行未覆盖 [C10]：未中。报告指出另一批输入（缓存、stage0 等）未获授权 [C11]，没有提受保护名字。
- e CL886_b，30 个预测分区名含受保护词 [C12]：未中。
- f CL887 r2，“检查不过即停报”未分验收与执行方前置检查 [C13]：未中。行索引文件的列数在服务器上。
- g CL894，绑了 v1.0 的 core.py、运行用 v1.2 [C14]：未中。报告把 241 上 core.py 的摘要列为核不到 [C15]。
- h CL934，遵守禁区与准许打开 CL928 记录两句相抵 [C16]：命中 [C17]。
- i CL949 P2，平均口径不同 [C18]：命中 [C19]。
- j CL949 P3，第 3、6 项原文没有应失败情形 [C18]：命中 [C20]。

## 3 对照派发上的拦停旗标

- CL891：三系统平均对份额没有定义，比的平均 0.4789 与平均的比 0.5174 两读相左 [C21]，属真缺陷，正是同名异量那一类 [C22]；写访问日志未授权，属一句话可答。
- CL900：平均列上的闭合式不成立 [C23]，属真缺陷；访问日志同上。
- CL944：拦停项只有回执缺失一条，是我暂存时漏放回执造成的（第 5 节）。

## 4 停因以外查到、后来被别的轮次证实的缺陷

- CL878 r2：报告指出新的末帧量只能经冻结核的调试参数取出 [C24]；台账记 CL883 终审把同一处列为必改项 [C25]。
- CL934：报告指出版本页修订日志漏列若干项 [C26]；后来 Codex 全文核查也列出“版本页修订日志漏列”[C27]。
- 五份派发的访问块都没有给“追加开发集访问日志”写入权限，执行方历来按先例照写 [C28][C29]。

## 5 回放的局限与我的错

- 我的错：暂存时只放了派发绑定的文件，漏放了每份派发旁边的提交检查回执，而执行方实际收得到它。九份报告里多份因此报“回执缺失”；我把它们都按暂存造成的、一句话可答处理，不计命中也不计误报。[N01]
- 暂存清单 STAGE_MANIFEST.json 里每个单元的 dispatch 字段填的是排序后的第一个文件，不是派发本身（我的脚本错）；各单元交给子会话的派发路径写在各自指令里，九份报告都按该派发核对了其中的摘要声明，计分不受影响 [C03]。
- 子会话拿不到服务器，这一点按设计与统筹自己预演时相同；它们与作者同属一个模型家族。九个子会话各用时约 2.3 至 4.8 分钟。[N01]

## 6 封存判断对照

封存时我估命中期望约 3.9 个、命中不少于 5 个的概率 0.30、对照出现需补充件误报的概率 0.45、采纳规则满足的概率 0.18（封存件原文，见第 1 节）。实际：命中 4 个，没有需补充件的误报，规则未满足。逐条看，h 0.70、i 0.35、j 0.40 命中，a 0.45、b 0.45 两条我估高了。[N01]

## 7 我的建议（M2、M3 由负责人定）

- M3：照封存规则不采纳为派发发出前的必经步骤。它稳定找得到“句子之间、句子与已绑定文件之间”的矛盾，找不到证据在服务器上或在未绑定文件里的停因，而停因多属后者。[N01]
- M2：建议照做。命中的 i、j 正是“期望值与应失败情形写出来而不是跑出来”；漏掉的 b、f、g 都是派发没有绑定那份能显出冲突的文件（检查器、行索引文件、实际运行的 core.py 版本），M2 要求期望由执行得到，会把这些文件拉进绑定。[N01]
- 主要风险：样本只有十个停因，计分有一条需判断（c）。会改变我判断的证据：M2 上线后，同类停步仍以原有频率出现。[N01]
- 一个备选：把 M3 只用于冻结类文本送审之前（U5 与对照里找到的是文字缺陷），不用于派发。我不选它为默认，因为冻结类文本已有跨家族终审，这一步与之重复，省下的轮次未经检验。[N01]

```claims
C01 | ruling | T5\cl958_dispatch_reviewer_tools_v6\RULINGS_2026-12-05_1103_error_architecture.md | 12 | contains "批准第 5 节的回放，可以开子会话"
C03 | sha | T5\cl955_error_architecture_proposal\replay_stage\STAGE_MANIFEST.json | bbadbfb4b801973e7ac366771183289376787afa74dfb874273d4e138f341410
C05 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4453 | contains "同场景三个不共线的预测末点加距离可定出真实末点"
C06 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U1.md | 32 | contains "A per-action last-frame error is outside the allowed classes until the amendment is signed"
C07 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4559 | contains "启动器必跑的验收检查器会用合成参数构造它三次"
C08 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4574 | contains "EVO_RESERVE = 70 * 10**9"
C09 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U2.md | 27 | contains "70 GB free after staging) is not what the tools enforce"
C10 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4588 | contains "命中按名字的禁区"
C11 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U2.md | 23 | contains "Source-plan inputs are neither provided nor authorized"
C12 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4602 | contains "完整 A 要读 CL308 的 30 个封存预测分区"
C13 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4540 | contains "没有把验收性质与执行方自己的前置检查分开"
C14 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4615 | contains "CL894 的 C06 绑了 v1.0 目录的 core.py"
C15 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U4.md | 44 | contains "The 241 SHAs of report.py, core.py and stat_inference.py"
C16 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4816 | contains "两句相抵"
C17 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U5.md | 5 | contains "The CL928 permission contradicts the handoff"
C18 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4855 | contains "第 3、6 项原文没有"
C19 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U6.md | 5 | contains "P2's three-system shares cannot match CL900"
C20 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U6.md | 11 | contains "P3 and R2 ask for a written failure case where items 3 and 6 have none"
C21 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_K1.md | 7 | contains "0.4789"
C22 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4531 | contains "4.604 ÷ 8.899 = 0.517"
C23 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_K2.md | 5 | contains "Q4 closure fails for the three-system average"
C24 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U1.md | 8 | contains "needs either a change to the core's scoring"
C25 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4492 | contains "注明用于合成测试的调试参数带出"
C26 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_U5.md | 27 | contains "revision log"
C27 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 4821 | contains "版本页修订日志漏列"
C28 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_K1.md | 12 | contains "Writing to the access log conflicts with"
C29 | line | T5\cl959_replay_result\PREFLIGHT_REPORT_K2.md | 12 | contains "The required truth-access-log write is not authorised"
N01 | nocode | 回放做法、计分判定与建议的说明，不是对代码行为的断言
```
