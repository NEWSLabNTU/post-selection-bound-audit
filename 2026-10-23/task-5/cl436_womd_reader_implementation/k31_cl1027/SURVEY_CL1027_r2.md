# CL1027 甲段｜四条 WOMD 生产线与 dev35 的差异
Tier 1 - 误判会把动作、模式或窗口配错，合成复验可恢复。[N01]
Action: none

## 0　派发和证据

PC 只读摸查。研究技能 CL635、检查纪律 v4、工具 v6。派发相邻回执末行 PASS，填后摘要与收到字节相符。脚本逐一核了 C01–C28 的摘要或引用行，没有发现推翻四线共用入口与主噪分开的事实。C30 是验收计划引用。前提路径与实测见 [逐项原始输出](inventory_raw.txt)，工具见 [inventory.py](inventory.py)。以保存脚本复核为准，首次探路用过内联读取。[C05][C06]

## 1　逐线结论

下列附表组成报告正文。每表列出管辖文本及摘要、写出行、逐字段映射、身份可复用范围、读法行差及缺件。行数均为过滤前口径。代理提取脚本、逐行输出与命令范围随表交付。[C01][C02][C03]

| 线 | 生产数据和读法的直接影响 | 证据与工具范围 |
|---|---|---|
| Wayformer | 5858 窗，3150786 个 S0/D/R。顺序对照 O 缺来源，草稿第 31 行需要它。[C01]正幅键需联主表及全集，单独 q 无法标识物理窗口。 | [附表及正幅 §4](wf/WF.md) · [生产行](wf/records/wf_sources_r2.txt) · [范围](wf/records/tool_scope.txt) [C01] |
| MTR | 31 槽。头部 scientific_ledger 为 false，使用身份待证。[C02]64 路原查询决定 Top-1，六路保留项供 minADE。签字的设计没有给出完整 WOMD 逐项登记。 | [附表](mtr/MTR.md) · [登记检索与写出行](mtr/records/outputs.txt) · [范围](mtr/records/commands.txt) [C02] |
| NDPNet | 3299254 行含 O。世界坐标，原生分数取首最大，主 F0 去权重，敏感性用分数除总和。 | [附表](nd/ND_APPENDIX.md) · [三表复核](nd/records/ND.txt) · [范围](nd/records/COMMANDS.txt) [C03] |
| DenseTNT | 同库格式与名单，敏感性按六个 log 分数 softmax。两线的主 F0 都是 29 列，原 pwADE 不可移植。已见新一版草稿，签署状态待核。 | [附表 §1–4](nd/ND_APPENDIX.md) · [原行](nd/records/ND.txt) [C03] |

原始名单、保留序号和标签资格是三件事。四线可沿用按键核身的方法，仍须逐线给转换定位表、场景与 SDC 对应、原生排除及摘要。S1–S4 的旧访问许可不能转用。正式源字节、远端账本和部署加载身份均未核。[C01][C02][C03][N01]

## 2　AutoBot 假设清单及 PC 基线

[语法树明细](records/dev35_ast.tsv) 按模块、行、函数、节点和源行保留候选及其导入树中的命中，包含注释性字符串、名字和重复节点，不能按条数机械替换。以下路径相对派发 C02 所在 womdr。[C04][C05]

- preflight.py 59、64、66、77 的目标加 14、候选满槽、计数及缓存维度，seed_main.py 243 的行数与 items18.py 80 的矩阵必须成组处理。provider.py 260 的 15 是原生构造参数，不能由矩阵维度自动改写。receipts.py 429 属于噪声向量计数。[C04]
- common.py 12–16 的规格、种子顺序、配对与参照，release.py 44 起的检查点表，joint_main.py 54、229 的三颗与参照，projection_sign.py 23–24、202 及其联合消费者的站点均须逐模型绑定。environment.py 18–20 的挂载路径与预算、release 中的路径约束和正式配置中的实际路径分别处理。日期型随机种子和项目 14 编号不改。[C04]
- PC 缺 Linux resource 和 /proc，environment.py 11、29、44、52、56 起的整机入口不能原样运行。standin/cohort.py 534 起可造小输入，但依赖额外的 cl162，且 758 附近会生成噪声。计划以 standin 模式在同一个 PC 测试环境中比较原入口与兼容路由的全部产物，控制时间，说明兼容层。31 槽另走独立入口。[C04][N01]

## 3　范围和未闭合项

WF 提取器首版请求超过文件尾，保留原输出、诊断和差异，第二版打印 EOF。父会话一次辅助检索参数拼接报缺少 glob，未形成依据，使用已存 AST 原行。工具与前提按三份附表及第 0 节列示，背景为派发、纪律和研究技能。未读保护文件、访问日志或服务器。验收计划、主会话操作范围随丙段归档。[C01][C04][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 647a4eadfe18c1bff4e61aa887494899298b6a38065545e04cf014708780e562
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | bb281fec895c0fdc84fdd0d858bc54ce867a820a058c98091509721e7a580ac4
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\dev35_ast.tsv | 9b556008a0f0e01d01cb34dd399dd938aad40fa9776529deeec07da4015231b0
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\inventory_raw.txt | 161a1145590f64e244511dc5312b69c4c8d4516d06df17564da0b562d8e81803
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\inventory.py | 0587e268d5cfc23dd09acdb8ba8f739d574c9989c65fb987de764987e9a8b5ef
N01 | nocode | 本次设计、估计、边界与待查事项
```
