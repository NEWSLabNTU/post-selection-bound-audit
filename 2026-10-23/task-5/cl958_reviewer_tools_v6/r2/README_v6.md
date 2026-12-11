# 审查工具 v6 修订候选 r2

本目录的脚本在 PC 上运行。日常入口为 `python gate_all.py DRAFT --t5 ROOT --expect-sha SHA256`。ROOT 用真实 T5 或合成测试根。已有脚本的安装位置从本目录的上两级定位。独立运行 `commit_gate.py` 时设置 T5_ROOT。只在待提交的工作稿上运行，提交检查会填充 NOW 占位符并在稿旁写回执。

## 拒绝时打印的规则原文

ACCESS — 有 access 块，或 Action 为 run、approve、release、launch 时须通过访问块检查，后四种必须有非空块。
SUPERSEDED — 绑定文件须通过替代检查。有更新的同源文件时依现行替代规则处置。
COMMIT — 提交须通过 v5 原有的声明、摘要、等级、动作与正文检查，以及适用的 v6 条款。
DIGEST — 交付摘要须与填时后文件及通过回执一致。
P0 — 文件抬头用 Kind 行声明类型。强制命名的文件须有一个合法 Kind。
P1 — value 从指定原件行唯一提取一个数，核对被标句中的数字、显示精度和取整方向。中文零按源值精确为零核对。
P2 — 含小数、百分数或“为零、等于零、是零”的句子须带 value 或有理由的 nonvalue 标签。
P3 — 跳过 Markdown 标题行、紧接在由／待／请／须之后的负责人句，以及含“负责人没有”或“负责人未”的句子。其他负责人归属句须以中文双引号给出原话，以 ruling 绑定原件行，每段引文逐字匹配。
P4 — 同句用相等措辞比较多个 value 时，各声明的口径须相同。
P5 — freeze-request 须有一条 sealed 摘要和概率声明，建议冻结、可以冻结或建议放行的句子须写出相同概率。
P6 — 按访问块、替代、提交、交付摘要的次序执行；首次非零立即停止。
P7 — FROZEN 文件以双摘要、候选稿 PASS 回执、指定起始行后的字节及推送报告核身份。回执写在冻结件目录之外。
P8 — 按顶层目录的最大 CL 号加一取号；拒绝受保护名与已占编号。
P9 — freeze 或 push 须有分别绑定 WALK_ 与 EVIDENCE_ 文件的 sha 声明。
P10 — run、approve、release 的期望句须带 output、plan 或管辖文本的 line 声明。
P11 — 同三类动作的应失败句须带 plan、output 或有理由的 nonacceptance。声称文本写明、规定或列出该情形时还须带管辖文本的 line 声明。
P12 — 故障在指定生产函数内的中间量赋值处注入。核对仍通过时返回非零并打印 check did not fail。

## 声明和正文

以下都是文末 claims 块的行。沿用 v5 的路径、行号、方括号标签、竖线转义与回执机制。

```text
C31 | value | T5\reports\values.txt | 8 | lower=(-?\d+\.\d+) | 0.110 | lower | per-system
C32 | value | T5\reports\values.txt | 9 | share=(\d+\.\d+) | 60.7% | point | single | 100
N31 | nonvalue | 对定义中分母为零的条件作说明
C33 | sealed | <64 hex> | 75%
C34 | plan | A5.P1-lower
```

Kind 写在抬头，第一段二级标题或围栏之前。取值 registration、supplement、erratum、disclosure、version-page、ruling、freeze-request。文件名含 CANDIDATE、REGISTRATION、ADDENDUM、ERRATUM、VERSION_PAGE 或以 RULINGS_ 开头时强制声明。其余文件添加合法 Kind 才进入 M1。

value 的表达式须有一个捕获组且在指定行只匹配一次。显示值保留末尾零，负号接受 - 和 −。point 按十进制最近取整，中点远离零；lower 向负无穷取整；upper 向正无穷取整；exact 按数值相等。可选倍率是换算到正文单位的正数，默认 1，源值为比例而正文为百分数时填 100。中文零在声明中写“零”。口径限 per-system、mean-of-ratios、ratio-of-means、pooled、single 或 registered:名称。sealed 只含摘要与概率，概率用 0 至 1 或百分数。建议句写“概率 0.75”或写百分数。该句若有小数或百分数，仍适用 P2。

每行按中英文句末标点和分号分句；引号内标点保留，句末紧接的标签属于前句。期望或应失败各在所属句标注。管辖 line 的文件名含 FROZEN、REGISTRATION 或 SPEC，且须通过原有的行内容核对。plan 的字段是非空验收性质编号，例如 A7.P11。nonvalue、plan、sealed 和 nonacceptance 的字段逐项打印在回执。新声明写作 N31 | nonacceptance | 此处仅描述工具的拒绝规则。它只满足 P11 的第一项；P10、P11 的管辖 line 以及原有代码断言各自仍须满足其条件。

数字豁免包括显式 v/r 版本号、带“版本”或 version 前缀的号、标题编号、带“节”、§ 或 section 的节号、年月日、时分秒、独立的十六进制摘要前缀及方括号声明号。仅有数字形状的普通小数不作节号豁免。没有值标签的触发句可逐句说明非数值断言的理由。

## 其他入口

冻结件走同一个 gate_all 入口，加 `--candidate FILE --candidate-sha SHA --candidate-receipt FILE --push-report FILE --frozen-start N --candidate-start M --receipt-dir DIR`。--expect-sha 指冻结件的既定摘要。两个行号从 1 起，包含该行的字节与换行。核对通过后打印冻结件的交付路径和摘要。

`python new_folder.py --root ROOT --next` 只读取顶层目录名，打印号码。创建时给后缀，可选 `--number N` 要求所提号码仍然可用。读取号码和创建是分开的操作。创建时直接对目标目录执行排他 mkdir，随后从顶层名字复核该编号唯一且仍为最大，再打印号码。同号不同后缀的并发创建可能在复核时被发现；此时返回失败并保留已建的目录，供调用者核对。

`python mutation_probe.py probe_example.py production doubled reference_check --value 0` 在函数的赋值处注入。也可用 `--transform 函数名` 把原中间量传给模块中的替换函数。核对函数无参数，返回布尔值或使用断言；示例另有 identity_check。只在可信的合成模块上运行本例。

## 修订后 A3 标注代价

|语料|数字 P2 原→修|归属 P3 原→修|口径 P4 原→修|可绑 value|直接 ruling|nonvalue|需改写|
|---|---|---|---|---:|---:|---:|---:|
|留出补充 r11|13→13|6→5|0→0|5|1|8|4|
|版本页 r8|1→1|3→2|0→0|1|1|0|1|
|勘误 r4|8→8|11→9|0→0|5|2|3|7|
|WOMD 冻结裁定|0→0|3→1|0→0|0|0|0|1|
|留出冻结裁定|0→0|3→1|0→0|0|0|0|1|
|合计|22→22|26→18|0→0|11|4|11|14|

修订后共有 40 项触发。处置估计沿用首版逐句处置表中仍然触发的原句。变化原句见 `records/b2_changes.json`，逐文件计数在 `records/b2_counts.tsv`、`records/a3_cost_r2.tsv`。

## 修订前的 A3 标注代价（v6 基线）

对五份原文的副本只添加 Kind。表的单位是被触发的句子与规则组合，同一行可有多项。前三列是工具的实际输出，后四列是逐句阅读后的处置估计。

| 原文 | 数字 P2 | 归属 P3 | 口径 P4 | 可绑 value | 可直接绑 ruling | 需写 nonvalue | 需调整归属或措辞 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 留出补充 r11 | 13 | 6 | 0 | 5 | 1 | 8 | 5 |
| 版本页 r8 | 1 | 3 | 0 | 1 | 1 | 0 | 2 |
| 勘误 r4 | 8 | 11 | 0 | 5 | 2 | 3 | 9 |
| WOMD 冻结裁定 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |
| 留出冻结裁定 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |
| 合计 | 22 | 26 | 0 | 11 | 4 | 11 | 22 |

直接可绑的 15 项有原值、参数或现成原话。nonvalue 涵盖定义条件、裸节号和勘误引用的旧错值。另有 22 项需作者处理措辞，例如标题“负责人原话”、将来的裁定与引文混有两位说话者。应保留引文原本的归属。把一句里的“负责人”与“裁定”都删掉不是对错误归属的证明。

计数单位也不同于声明数，一句话中的多个实测数可能需要多个源值。逐项理由在 `../records/a3_dispositions.tsv`；原始诊断在 `../records/a3_C18.txt` 至 `../records/a3_C22.txt`。A3 没有通过线，未给五份语料补标签重提。

