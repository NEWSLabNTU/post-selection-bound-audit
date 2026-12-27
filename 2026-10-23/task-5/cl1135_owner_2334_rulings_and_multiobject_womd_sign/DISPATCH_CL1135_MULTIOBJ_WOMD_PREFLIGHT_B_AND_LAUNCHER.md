# 派发 CL1135：AutoBot 多对象 WOMD，开标签前还差的两件：按真实次序补一次无标签预检；写起跑脚本交我按摘要批准（本件不开标签）

Tier 1 - 判错的代价：补的预检若没有照正式次序走，会放过一个在访问用掉之后才发作的加载失败；恢复途径：本件全部不用标签、可重做，开标签另由负责人签字和我按摘要批准 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:43，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 241 占卡读数报告的会话（AutoBot 多对象 WOMD 执行）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]

转发即可执行 [N01]。**本件不批准：** 打开 WOMD 评估标签；以正式模式启动标签进程；往总日志写正式的开始行或结束行；改冻结包 v4 的任何字节 [N01]。

## 0 背景

- 我按真实次序走了一遍正式运行，走查表和证据清单在本件同目录 [C03][C04]。结论是现在不能起跑，差两件 [N01]。
- **第一件（走查表第 5 步）：** 正式运行里，打分用的模块在读账本那一步就已加载 [C05][C06]；取标签程序的原生代码要到访问记录写完之后才加载 [C07][C08]。你的预检 a 真跑了那个加载函数，但当时打分模块还没加载，打分是在它后面才跑的 [C09][C10]。12-06 的登记读取也是先扫描、后加载打分模块 [C11][C12]。所以“打分模块已在，再加载取标签程序”没有任何一次运行走过；若有模块重名，会在访问用掉之后失败 [N01]。
- **第二件（走查表第 0 步、证据清单四项）：** 交付里只有命令草稿，没有起跑脚本 [C13]；有四样证据代码不写，要起跑脚本来抓 [C04]。
- 负责人 23:34 定：不必等 241 GPU0 完全空闲，剩余显存够就行 [C14]。所以起跑门只看空闲显存，不等别人的进程退出 [N01]。

## 1 性质（验收计划由你写，期望值由你从代码和已存输出读出）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C15] |
|---|---|---|---|
| P-1 | 预检 b：在标签进程的环境里，按正式运行的次序把开标签之前的每一步都走到（环境、输入、打分模块、前向子进程与热身），**然后**运行登记的加载函数本身；它返回原生数据集与标注类 [N01] | 走查表第 5 步 [C03] | 故意在加载之前往模块表里放一个与原生代码所需模块同名的假模块 [N01] |
| P-2 | 预检 b 接着做：在同一个进程状态下，登记的原生预处理与处理函数跑真实格式的场景，取标签程序里对输出的各项核对都过 [C16]。场景用**非评估集**的：WOMD 训练集转换出的场景 [N01] | 走查表第 6 步 [C03] | 把其中一个场景的有效位改掉一位 [N01] |
| P-3 | 预检 b 全程不写访问记录，不构造真实的取标签对象，不打开评估集场景目录与标注文件（审计钩子计数为零）[N01] | 不耗访问 [N01] | 钩子能拦下对评估集场景目录的一次打开 [N01] |
| P-4 | 起跑脚本是一份摘要固定的脚本；除三个参数（放行文件路径、它的摘要、总日志开始行的摘要）外全是字面量；它启动的命令与交付第 6.2 节草稿逐项相同 [C13] | 走查表第 0 步 [C03] | 参数缺一个时脚本不启动 [N01] |
| P-5 | 起跑脚本在启动标签进程之前自己判：正式运行目录不存在；GPU0 当时空闲显存不少于你实测需要定的门（交付写的是 8,192 MiB）[C17]。不满足就不启动并写明原因，不等待、不给任何进程发信号 [N01] | 负责人的同卡决定 [C14]；开标签前不因显存失败 [N01] | 运行目录已存在 [N01]；空闲显存读数低于门 [N01] |
| P-6 | 起跑脚本抓证据清单 E-5、E-7、E-11：起跑前 GPU0 上每个进程的进程号、账号、显存，空闲显存，`/mnt/evo` 与运行目录所在盘的可用空间，可用内存；运行中定时记 GPU0 上的进程，随标签进程退出而结束；结束后列运行目录的完整文件清单 [C04] | 签字单里“当时卡上还有别的进程”有据可查 [N01] | 无 [N01] |
| P-7 | 标签进程在 tmux 里跑，终端上留一路输出；启动后读回进程号与日志第一条 [N01] | 起跑后能确认真的起来了 [N01] | 无 [N01] |
| P-8 | 放行文件由一份生成脚本从三样输入生成：负责人签字记录在 241 上的路径与摘要、总日志开始行的摘要、正式配置的摘要；字段照交付第 6.3 节 [C18] | 放行文件不靠手敲 [N01] | 字段多一个或少一个时正式入口拒绝 [N01] |
| P-9 | 总日志的开始行与结束行各由一份本机脚本追加并打印该行的摘要；本件只要脚本和它在临时副本上的演练，不往真的总日志里写 [N01] | 证据清单 E-4 [C04] | 无 [N01] |

说明 [N01]：
- **P-1 不过就停下报告。** 那是发现，不是工程问题；不改 v4，不换次序去绕 [N01]。
- **P-2 的场景来源：** 先查本线和读取线已有记录里有没有现成的训练集转换场景（读取线补充 03 的演练用过训练分片）。有就只读使用，并在交付里写明路径和所据记录。没有的话，可以用登记的转换程序转少量训练场景到本线目录。一小时内做不成就照实报，我把这一条的残余写明交负责人定 [N01]。训练集的未来轨迹是训练标签，不属于受保护的评估标签 [N01]。
- **起跑脚本的演练：** 用合成标签的配置和新目录，在 241 上把同一份脚本的门、证据抓取和启动走一遍；门的故意失败例子可以在 241 上只读地做，本机上做时 bash 和 python 用全路径，不用 WSL [N01]。
- 显存被挤爆时的行为不用你改：子进程重试，超过上限换 CPU，不重开标签 [C19]。
- 逐窗总收益表留在 241，不取回本机 [C04]。

## 2 交付后停下

1. 验收计划（上表每条一行：检查脚本的路径与 SHA-256、判据及其出处、一个通过的例子和一个故意失败的例子）[C15]；计划的摘要在第一次运行之前记下 [N01]。
2. 预检 b 的脚本、原始输出与结论 [N01]。
3. 起跑脚本、放行文件生成脚本、两份总日志脚本：路径与 SHA-256，演练的原始输出 [N01]。
4. 241 上部署的登记读取程序里 `provider.py`、`arms.py`、`seed_main.py`、`environment.py` 四个文件的摘要（只读）。我读的是本机副本，要靠这四个数确认读的是同一份 [C20]。
5. 自行修复清单 [N01]。

交付位置：`T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\`，末尾附 claims 块并通过 commit_gate [N01]。

**之后的次序** [N01]：你交付；我读脚本，按摘要批准；负责人在签字单上签；你把签字记录放到 241，生成放行文件，写总日志开始行，起跑。前三步谁先谁后都行，都齐了才起跑。

**工程问题** [N01]：路径、环境、传输、你自己脚本和检查的毛病，自己修了接着做，逐次列出。停下来报的：P-1 或 P-2 不过；要碰评估集场景目录、标注文件、或访问块之外的路径；原因说不清。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C21]。允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付 [N01]。

## 3 我读了什么，没读什么

见走查表第 1 节 [C03]。与本件有关的两点 [N01]：
- 取标签程序加载的原生模块和 UniTraj 源码我没有读，所以不知道有没有真的重名；P-1 就是为了不靠读来回答这个问题 [N01]。
- 训练集转换场景在 241 上有没有、在哪里，我不知道，所以访问块里没有写它的路径 [N01]。

```access
READ   | pc  | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign
READ   | pc  | T5\cl1005_multi_object_design
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl436_womd_reader_implementation
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20
READ   | 241 | /home/thsxw/cl131/cl196_womd_stage0
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 561217a27cac1b0f4c802a7d5a8bac5babb6374c64c86aa12e758978ef0c89e3
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C04 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 108 | contains "import wmo_core as W"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_core.py | 10 | contains "import analysis_core as AC"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 282 | contains "consume_attempt(self.run_dir, seed"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 284 | contains "self._prepare()"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | 90 | contains "PV.RealProvider._prepare(p)"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | 158 | contains "LB.main("
C11 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 109 | contains "import analysis_core as ANC"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 191 | contains "prov.scan(seed, prenative)"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 198 | contains "启动命令草稿"
C14 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C15 | plan | CL1135.P-1:P-9
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 310 | contains "self._dataset.process(self._dataset.preprocess(scene))"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 237 | contains "子进程实测 4.4 GiB，建议起跑门用 8,192 MiB"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 216 | contains "字段必须正好是下面七个"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 100 | contains "self.at, self.restarts = self.at + 1, 0"
C20 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
