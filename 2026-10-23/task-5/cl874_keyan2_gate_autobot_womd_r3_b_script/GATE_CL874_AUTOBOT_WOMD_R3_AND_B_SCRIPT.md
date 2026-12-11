# 把关 CL874：AutoBot WOMD 讨论材料 r3 与 B 计数脚本上机建议

级别 1 - 判断写错的代价是负责人按有缺口的调用方式批准上机，白跑一轮或挤占同机训练；计数不读标签，可以重做。本记录不放行主机操作，放行文件由该线审查会话另写。
Action: none
写于 2026-12-04 13:27，统筹会话「科研（2）」。research-core 现行版 [C13]，提交检查 v5。交付方：会话「AutoBot WOMD读真值审查」；执行方：CL298 接续会话。[N01]

## 结论

- 讨论材料 r3 [C04]：CL873 提的三处都已改到位，五项现在都可以交负责人裁定。[N01]
- B 计数脚本 [C01]：读取范围、计数口径、输出边界与第 6 版 B 段和派发 r2 相符，脚本本身可以批准上机。[C05][N01]
- 调用方式 [C06] 有两处要在放行文件里补上再发：降低 CPU 与 I/O 优先级；脱离 SSH 会话运行。另请负责人预先许可失败后的一种窄接续。[N01]

## 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 六份文件摘要与四份回执 | [C01][C02][C03][C04][C05][C06]，回执末行 PASS，回执内摘要与设备端重算相同 | 已核 [N01] |
| r3 三处改动 | r3 相对 r2 的全部新增行 [C04] | 已核：CL176 写明主终点损失与 B 非零后的候选修订；存在检查并列甲乙两条路并写了来源与代价；A 改为场景间变幅 [N01] |
| 派发 r2 相对草稿的改动 | [C05] | 已核：授权范围限于本机实现与合成验收；新增按窗合计 [N01] |
| 脚本读取范围 | [C01] 全文 233 行 | 已核：固定的三个账本目录、三个固定元数据文件名、经摘要校验的索引所点名的分片；没有目录枚举 [C14] |
| 链接与路径 | [C14] | 已核：自根目录逐级以目录描述符打开并拒绝符号链接；路径不合即失败退出 [N01] |
| 三个计数与暴露口径 | [C15] | 已核：换入动作的 Top-1 轨迹，按字节、按数值（正负零归一）分组，组内 k(k−1)/2；数值组的键不同于 S0 才计暴露 [N01] |
| 按窗合计 | [C16] | 已核：每窗暴露对数大于零记一 [N01] |
| 输出边界 | [C01][C07] | 已核：逐窗表与回执写在 241 的新目录；标准输出是每颗四个合计；失败时写错误类别标签 [N01] |
| 七个输入摘要的来源 | [C08][C09] | 已核：七个摘要在 CL250 两份报告中各能检索到 [N01] |
| 夹具结构与真实生产者 | [C10][C11][C12] | 已核：索引字段、表头字段、身份表字段、分片的十个数组名、动作枚举次序与脚本的检查相符；Top-1 为整数类型 [N01] |
| 夹具结果 | 夹具原始结果 25 行 [C03] | 已读；这些数不进入科学判断，没有另行重算，沿用该线审查会话的独立复算 [C02][N01] |

## 调用方式的两处补充

1. **优先级。** CL436 补充 03 对 241 的约束写明 I/O 用普通类最低档 [C17]；第 6 版启动器的命令行也带 nice 与 ionice [C18]。本次调用清单没有带 [C06]。241 上有同机训练在跑，属执行方读数；计数要读完三颗账本的全部分片。放行文件里的三条命令加上 nice -n 19 ionice -c2 -n7。[N01]
2. **脱离会话。** 输出目录写死在脚本里 [C19]，种子目录的创建是排他的 [C20]。SSH 中途断开会让进程终止，留下半成品目录，同一份脚本就不能再跑。放行文件让三条命令以 setsid nohup 方式串行运行，标准输出与错误输出写到新文件，执行方之后只读取回。这是调用方式的改动，脚本字节不变。[N01]

## 请负责人预先许可的窄接续

若某颗失败退出：保存失败回执并停下报告；确属路径或环境原因时，许可执行方把输出目录常量改为下一个尝试编号，其余字节不动，由该线审查会话核对差异为这一行后续跑，不再回到负责人。计数口径、输入摘要、读取范围有任何改动，则照常重新审查。[C19][N01]

## 对 r3 一处表述的回应

CL873 里“不同轨迹同 ADE 的并列概率极小”是统筹的推断。r3 指出没有发生率测量、几何对称也可能产生精确相等，这个限定成立；统筹仍同意 B 为零时接受剩余风险，理由与 r3 相同。[C04][N01]

## 未核与未读

- 241 的现场状态、主机路径是否含链接、解释器环境、三颗账本的实际暴露数：未测，属执行方读数。[N01]
- 241 上实际部署的 cl131 工具与本机副本是否同字节没有核；结构不符时脚本失败退出，不会给出错误计数。[C11][C12][N01]
- 夹具驱动脚本读了全文；夹具里账本与分片都放在同一层目录，真实账本的分片在子目录下，这一差别由脚本的逐级打开处理，属主机上才走到的分支。夹具原始数组文件没有打开。[N01]
- 受保护文件夹、两个访问日志、该线的封存概率文件夹没有打开；没有连服务器。[N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936
C02 | sha | T5\cl871_handoff_autobot_womd_access_review\GATE_B_LOCAL_PREPARATION.md | 4814d025b87aa0b4ad3dbd5ed6da3c1b43febee89e541ed79a317becf13b2002
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\DELIVERY_CL436_ITEM_B.md | 389d108e9e6aaa6a6af0c02292f47e278d3f55442387751c6832c61b3bc545a9
C04 | sha | T5\cl871_handoff_autobot_womd_access_review\DISCUSSION_AND_DESIGN_r3.md | a424340b9cd199a001e7057d57003b5c2bd65bf1ffade1620d565846fc5bbfbb
C05 | sha | T5\cl871_handoff_autobot_womd_access_review\DISPATCH_B_LABEL_FREE_TIE_EXPOSURE_r2.md | 3d810104368516960cdfef045d46f9188df3ce9a2ed4ac0fa946e092c707d4fd
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\INVOCATIONS.md | 3c7f725967bfc78023b094e73f50dcaf04a4a40f7fff5a697f1dc6eda2a492d3
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl871_b\PATH_MANIFEST.md | 11ead443d3547276ec67eadb23759decc7a5aa241c60102959d775a6e64a2e66
C08 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C09 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C10 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | 190 | contains "actions=count+r['order']"
C11 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 100 | contains "'top1': top1(probs)"
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 36 | contains "for o in range(1, nv) for i in range(len(cand_ids))"
C13 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C14 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 77 | contains "os.O_NOFOLLOW"
C15 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 159 | contains "if key != baseline"
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 206 | contains "exposed_windows"
C17 | line | T5\cl461_cl436_supplement_03\PROMPT_CL436_SUPPLEMENT_03.md | 21 | contains "I/O 用普通类最低档"
C18 | line | T5\cl436_womd_reader_implementation\s12\src\SECTION_12_ITEMS_A_TO_F_r6.md | 118 | contains "setsid nohup nice -n 19 ionice -c2 -n7"
C19 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 31 | contains "attempt_01"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\cl871_b\count_tie_exposure.py | 193 | contains "out.mkdir()"
N01 | nocode | 审查方的核对结果、判断、推断与建议，以及交付与阅读范围的说明；不是对未读代码行为的断言
```
