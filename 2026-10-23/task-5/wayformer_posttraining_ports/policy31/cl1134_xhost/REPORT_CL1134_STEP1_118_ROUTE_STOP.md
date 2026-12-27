# CL1134 第 2 节第 1 项停报｜Wayformer nuPlan 跨机比对

Tier 1
Action: read-only

**第 1 条。Wayformer 本线可查记录中未找到 118 的连接方式，依派发第 34 行停在盘点前。** 未发起连接，118 可达性、双卡、驱动、占用、DenseTNT 状态、空间和解释器均未知。[C01][C03][C04][C07][C08][C09][C15][C20]

请科研（8）补发可用于 118 的审计 SSH 工具路径、SHA-256、调用方式及适用的访问范围（含本机日志位置），无需提供密钥。收到后从第 1 项的单次只读盘点继续。[C01][C20][N01]

## 第 0 步与查证

派发与所收摘要一致，相邻回执记载同一摘要且末行通过。CL1116 事实表、原派发及各自回执、指定工具、通用纪律的核验在本件 C08 第 1–8 行。[C01][C02][C05][C06][C08][C17]

现有证据支持 142 GPU0 MIG 原产、241 存复本的更正。按 CL1134 以已存账本为参照，目标机各自两次独立进程作同机比较。对排期、空间保护及比对理由，未见与本派发矛盾的现场证据，未独立核实现时负载和结束时间。[C01][C05][C06][N01]

指定 ssh_log.py 的主机表只列 241 和 243，训练侧 ssh142.py 只列 142。两份源码均有主机限制，检查记录见 C08 第 9–14 行。未改主机表，未猜地址，未进入其他研究线查找。[C01][C03][C04][C07][C08][C15]

本地检查覆盖两份派发目录、CL443 计划输出、CL471 训练、CL704 路线图及 Wayformer 后训练目录下筛选的 2247 个文件。逐文件路径和摘要见 C09。按脚本的文件类型、排除目录及连接关键词筛选，另查地址及 Markdown 上下文。结论仅限所查记录。[C07][C08][C09]

C08 第 17–39 行列出范围与 16 处候选。其中 11 处来自本次派发及其回执，训练线两处对应访问 142 的日志编号，后训练三处涉及旧请求行数或未连接的说明。其余 Markdown 上下文见第 40–95 行。CL1116 事实表提及 118 到 243 的传输，未给出登录方法。[C05][C08]

## 第 2 条。准备状态与验收计划

未连接任何服务器，未传输、安装、占卡、挂等待程序或读取标签与留出。第 2 至 6 项均未执行。暂无 243 占用实测、子集摘要、三个待批脚本、演练或耗时估计。本件只交连接查证，不能据此批准起跑。[C01][C15][C20][N01]

X-1 至 X-6 与 Y-1 至 Y-5 的逐条计划属于第 5 项，尚未到达，未执行任何验收。恢复后仍须在首次运行前记录计划摘要，等待程序仍须科研（8）按脚本摘要另批。[C01][C06][C20][N01]

后续备料提示。CL1025 报告当时未核到三颗权重已落 241 的回执。本轮未盘点 241，当前副本情况未知。此条不作为本次停因。[C16][C15][N01]

## 本机检查工具修正

首次脚本把通用纪律误识别为单项派发，核对摘要后尝试读取不存在的通用条款独立回执，未生成首版目录清单。首次脚本与输出见 C18、C10。原值诊断见 C19、C11。修正原因和差异见 C12、C13。[C10][C11][C12][C13][C18][C19]

另存第二版，仅修正任务文件名识别并换用新清单名，保留通用纪律完整摘要核对及三份任务文档回执核对，检查范围不变。复查一次，原始输出及清单见 C08、C09。[C07][C08][C09][C13][C17]

## 前提文件与破坏性命令扫描

Codex 本会话第 681–792 行，扫描脚本 C14，原样底单 C15。逐行标识中 premise 1 支撑第 1 条，context 为背景，tool 为工具。C15 同时用于核对第 2 条执行范围。脚本仅查工具请求，不展开变量，以下补充归类。[C14][C15][C17]

- 第 1 条前提为派发及回执、两个连接工具源码、查找脚本、输出和逐文件清单。清单内每行均为第 1 条的检索范围依据。现场没有应生成而缺失的 SSH 日志，派发也未给出一个应存在的 118 工具文件名。目录枚举方法见 C07 的 records 函数。[C01][C02][C03][C04][C07][C08][C09][C15]
- CL1116、CL1025、路线图、历史事实表及其草稿、环境说明为背景。第 721 行是首版工具运行，修正与自扫文件均为工具。本轮无服务器命令、日志行号或观察时刻。[C05][C06][C10][C11][C12][C13][C14][C15][C16][C18][C19]
- 第 785 行命中的是扫描器自身的正则词表。其余连接词来自变量、源码和检索表达式。写入限本机本件目录。未执行删除、移动、发信号或远程操作。底单截止后仅进行本地核对、停报编写与过闸。[C07][C14][C15][N01]

```claims
C01 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | c70d04a9fcdf07e39e81936d0d49a43ca46482235342bbd805433d48a8235c1b
C02 | sha | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\CLAIMS_DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.txt | 19b62575fcc212401398585567619d3bbe8b658edb0d31521c27a10d25f1f84a
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\REPORT_CL1116_STEP1_READONLY_A01.md | f63a74ade02e37f36725d495f9c9e66f7b6c35ba640fcf42e59700c025be09c0
C06 | sha | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\DISPATCH_CL1116_WF_NUPLAN_CROSS_HOST_FORWARD_CHECK.md | 1321b49abb88b4eeb6f2f22fd039e13d8a7b0ff1696992d21488baaf6738d2f4
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\route_a02.py | d0da98eecab1453496baa1a89b5133b007f2b79663967a241b245f7f0d63286d
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\route_a02.txt | 2f2c4ad0dc258c4f048dba2324053608bb29a21aa423265a3a66a2187391daf0
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\route_sources_a02.tsv | 1d074f27b7639d661c9abebf138b6019521eac73d4f9afd1ec7f45828821ff1c
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\route_a01.txt | a95b697bffddb49a80d02a5441d506240e67961e862f57281632dfedba036eb9
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\diag_route.txt | 870892eb5efda05e201c52c3cb2a51c716c698225021ef3037322a76d8acd7c2
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\route_repair.txt | ccf0e40cee0b13909df924da0695e4d3bf0938f7f77cc7407ac89924bfefab03
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\route.diff | 0596d4a43f3f09a2b58519ed3b4e674d059683e4946c6c3922c6cb37147f11b8
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\scan_stop.py | c58e043419067e27183b4d2711bd99030fe9bf66bc457d925660a8f393cee7d8
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan_stop.txt | 757ca4a269bfb68356004beb4a8bc41ecd14f78d87f86588bb3ea508aec24e6e
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1025_B_BLINDFIT_A02.md | bf390a20f74030a5dcbe1e3d8f839504872a4f6f8768074be3e84f366ac5d1b8
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\route_a01.py | f5722795ac4488ee241e9242a10aa316163b906b6cb88f44a0e998a9403a7f31
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\diag_route.py | 95d1054a27301814be9c4c3be85678c4d5ba500d26ac1a744aca76555fa42c67
C20 | line | T5\cl1134_dispatch_wf_nuplan_xhost_step2_118_243\DISPATCH_CL1134_WF_NUPLAN_XHOST_STEP2_PREP_243_118.md | 34 | contains "118 的连法本线记录里没有的话，停在这一条报我"
N01 | nocode | 执行范围、恢复建议、未测项与停点说明
```
