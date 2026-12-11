# CL667 派发：241 上 WOMD 评估窗口的逐窗对象数计数（只读，读两个已有的索引文件）

级别 1 - 写错的代价是按不对的窗口总体或不对的 N 去定 MTR 在 WOMD 上的槽数；恢复途径是 MTR 训练启动前的放行检查再核一次，计数可以重做。
Action: read-only
写于 2026-11-27 21:14，审查方（写出 142 只读核对派发的那个审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：最近交付了 `REPORT_CL250_SEED3.md` [C01] 的执行会话（CL250 所属会话）。输入：本文件所列绑定文件。本文件取代同目录下未带 r2 的草稿（被 commit_gate 拒收：三条摘录行的引号写法不对；没有交给任何人）。写入目标：你任务目录下新建的 `records\` 文件与一份报告；241 上不写任何文件。下游：负责人据此定 MTR 的槽数。可能的花费：会话额度；241 上一两条只读命令。依据：主审查会话的把关记录 [C02] 第 3 节第 2 项，负责人已转达照办。

## 0 发出条件、服务的句子、通用规定

- 负责人发出本派发即批准下列只读读取。本派发不批准任何启动、停止、写入、删除、前向、打分。
- 服务的论文句子（把关记录转引）：“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[C03] 负责人原话：“问题A的对象统计数我觉得可以做，去看看槽数 K 决定还有没有对象可换。”[C04] MTR 两个数据集都训；nuPlan 开发集的数已有，WOMD 这一侧在 31 槽、63 槽下还剩多少窗口有对象可换，没有逐窗的数。
- 子代理与工作流可以用；代理的结论不直接采用，进入交付的每一点由存成文件的脚本重新得出并打印观察值与对照值；交付附代理工具调用的范围记录；代理同样受下面的约束。
- 核对纪律：现行 v4 [C05]，自 `---` 一行起到文末原样适用。第 0 步照纪律 C 做。
- 看不懂或拿不准某一条是否触及停下的类别：停下问，不要猜。

## 1 科学约束（不可改）

1. 在 241 上读的文件就是下面第 2 节点名的三个：逐窗索引、排除清单、输入汇总。不打开任何转换后的场景文件、输入缓存张量、账本输出、分数、标签或标注；不调用模型。
2. 241 上不写文件，不向任何进程发信号，不启动、不停止任何进程；输出由本机 SSH 记录保存。首条命令是 `nvidia-smi`。
3. 检索范围（纪律 D）：点名的就是这三个文件；不列目录、不做 `du`、不搜索。那块盘上有别的训练在读数据，三个文件各顺序读一遍即可。
4. 这次读的是已经建好的、只含历史信息的索引，不反序列化场景，不属于访问日志 [C06] 所记的那一类；不往访问日志里写。在你的报告里记下读了哪三个文件与读的时间。

## 2 第 1 步的前提（服务器事实，只读核实后一并回报）[C07]

本机记录是 11-17 至 11-20 的，现状以你读到的为准；与记录不符就照实报，文件不在或字段不同使计数做不了时停下报告。

- 根目录：本机副本的窗口脚本把根目录写为 `/mnt/evo/thsxw/womd_eval/formal_v1` [C08]。
- 逐窗索引：其下 `stage0/windows.jsonl`，每行一个窗口；报告写它的字段为 `L`、`N`、`context`、`context_occupancy`、`outside`、`scenario_id`、`sdc_id`、`superset_index` [C09]。
- 排除清单：根目录下 `EXCLUDED_INPUT_WINDOWS.jsonl`（本机副本的取证脚本按行数它 [C10]）。
- 输入汇总：根目录下 `INPUT_SUMMARY.json`；本机副本里 `windows_before` 为 5867、`windows_after` 为 5858、替换动作数为 2344300 [C11][C12][C13]。这三个数由你的脚本从 241 上的文件读出，不手抄本文件。
- N 的定义（审查方读本机副本的窗口脚本所得）：前 21 帧里至少一帧有效的对象，去掉自车后的个数，不分类型 [C14][C15]。它与 nuPlan 开发集计数用的定义是同一句话；两边的实现不是同一份代码。

## 3 性质、它保护什么、什么情况下检查必须失败

| # | 性质 | 保护的约束 | 检查必须失败的情形 |
|---|---|---|---|
| W1 | 逐窗索引的行数、排除清单的行数、二者之差，分别与输入汇总里的 `windows_before`、两数之差、`windows_after` 相等；排除清单的每一条都能在逐窗索引里找到（用哪个键连接由你读文件定，写明）。 | 计数的总体就是三颗种子账本实际用的那批窗口，不多不少。 | 在索引的一份拷贝里删一行，行数一项须报不等。 |
| W2 | 每一行里存的 `L` 等于 max(N−14, 0)，`context_occupancy` 等于 min(N, 14)，`context` 与 `outside` 两个列表的长度分别等于这两个数。 | 索引里的 N 就是当时定 14 槽名单与候选用的那个 N，不是另一个量。 | 在拷贝里把一行的 N 加 1，该行须报不符。 |
| W3 | 对保留的窗口与全部窗口各算一组：槽数 K 取 14、31、63 时，N 大于 K 的窗口数与占比、N 等于 K 的窗口数、N 小于 K 的窗口数、L=max(N−K,0) 的总和、L 大于 0 的窗口上 L 的 25、50、75、90 分位数（线性插值）与最大值。K=14 时“N 大于 K 的窗口数”须等于索引里存的 `L` 大于 0 的行数。 | 这就是负责人要的数：槽数定下后还有多少窗口有对象可换。 | 在拷贝里把一行的 N 从大于 63 改成 0，K=63 的窗口数须少 1。 |

另请照实报一个比较，不作验收条件：保留窗口上 14 乘以 L 的总和，与输入汇总里的替换动作数是否相等。审查方没有读生成替换动作的前向脚本，不知道二者按代码是否必然相等；不相等不是停下的理由，报出两个数即可。

以上拷贝与改动都在你本机的草稿目录里做，不在 241 上做。

## 4 你写验收计划

每条性质一行：检查脚本（路径、SHA-256）、对照值及其来源、一个必须通过的用例、一个只改一个字段且必须失败的用例；第一次运行前记下计划的摘要。可另加至多三行“未列的性质”。计划随交付一起回来。

要防的失误：(1) 把保留窗口与全部窗口混成一组报；(2) 对照值手抄自本文件而不是由脚本从文件读出；(3) 为了找文件去列目录或搜索；(4) 检查不过时改检查脚本、对照值或范围去迁就；(5) 顺手打开了场景文件或缓存张量；(6) 把逐窗的对象清单（`context`、`outside`）整段搬进报告，报告里要的是汇总数。

## 5 交付与授权

- 交付：你任务目录下一份报告（文件名自定，带日期），含第 2 节的回报、W1 至 W3 的结果与原始输出路径、那一个比较、验收计划、前提文件节、破坏性命令扫描。交付后停下。
- 授权：环境与工程问题在第 1 节的约束内自己解决，事后记录；不用 sudo；不碰别人的进程与文件。

```claims
C01 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C02 | sha | T5\cl666_cl665_delivery_gate\GATE_CL665_DELIVERY_r2.md | ac3cf2e936ef647eb5a04927312f21e98a6317046bef002c9f6e3bb4f96a74b0
C03 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 9 | contains "在五个模型上成立，其中两个模型的代码不来自 UniTraj"
C04 | line | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 18 | contains "问题A的对象统计数我觉得可以做，去看看槽数 K 决定还有没有对象可换"
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | line | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 43 | contains "WOMD_EVAL_TRUTH_ACCESS_LOG.md"
C07 | server | 241 上三个点名文件的存在、字段与行数 | executor verifies in step 1
C08 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 22 | contains "ROOT=Path('/mnt/evo/thsxw/womd_eval/formal_v1')"
C09 | line | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 45 | contains "`windows.jsonl` 最終欄位為 `L`、`N`、`context`、`context_occupancy`、`outside`、`scenario_id`、`sdc_id`、`superset_index`"
C10 | line | T5\cl250_womd_eval_ledger_forward\collect_stage_a_241.sh | 20 | contains "EXCLUDED_INPUT_WINDOWS.jsonl"
C11 | output | T5\cl250_womd_eval_ledger_forward\INPUT_SUMMARY.json | regex "windows_before": 5867 | exactly 1
C12 | output | T5\cl250_womd_eval_ledger_forward\INPUT_SUMMARY.json | regex "windows_after": 5858 | exactly 1
C13 | output | T5\cl250_womd_eval_ledger_forward\INPUT_SUMMARY.json | regex "replacement": 2344300 | exactly 1
C14 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 82 | contains "keep=masks.any(axis=1)"
C15 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 93 | contains "for rank,index in enumerate(order[1:],1):"
```
