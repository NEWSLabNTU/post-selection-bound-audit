# 补充 01（CL1135）：性质表整表替换（独立复审后）；次序改正；访问块补全（本件不开标签）

Tier 1 - 判错的代价：照旧表做完的预检和起跑脚本有三处验不到它要验的事，要返工；恢复途径：本件全部不用标签、可重做，开标签仍要负责人签字和我按摘要批准 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 00:13，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：正在执行派发 CL1135 的会话（AutoBot 多对象 WOMD 执行）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]

转发即可执行 [N01]。**本件不批准：** 打开 WOMD 评估标签；以正式模式启动标签进程；往总日志写正式的开始行或结束行；改冻结包 v4 的任何字节 [N01]。

## 0 我的错，和这份补充改什么

Codex 对走查做了独立复审，我逐条对代码核过，把关记录在同目录 [C03][C04]。CL1135 里我有三处写错 [N01]：

1. **P-2 的反例做不到。** 改场景文件会先停在摘要核对；把源有效位由真改假，会合法跳过原生分支 [C05][C06][C07]。
2. **P-4 自相矛盾。** 我要“同一份脚本、除三个参数外全是字面量”，又要它用合成配置和新目录演练；正式入口对模式不符会拒绝 [C08][C09]。
3. **次序写反。** 放行文件要填总日志开始行的摘要，开始行必须先写 [C10][C11]。

**第 1 节的表整表替换 CL1135 第 1 节的表。** CL1135 其余不变，除非下面写了改。你按旧表已经做好的东西，凡满足新表的照留，交付里列出哪些是按旧表做的、哪些重做了 [N01]。

## 1 性质（验收计划仍由你写，期望值由你从代码和已存输出读出）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C12] |
|---|---|---|---|
| P-1 | 预检 b 用一个新的解释器，沿正式入口的导入次序走到构造取标签对象之前（环境、输入、抽样矩阵、打分模块、活着的热身子进程、元数据核查），然后由一个只带配置和已核元数据的替身对象调用未改动的登记加载函数。记下：调用前各关键模块是否已在模块表里，各自实际从哪个文件加载，返回对象的类型。同一个解释器里不先试载原生代码；正例里不混入故意失败 [N01] | 走查表第 5 步 [C13] | 独立的负例：让加载函数实际导入的一个模块给出错的内容，加载函数按它自己的检查拒绝；负例要证明那个假模块真的被导入了，并核对拒绝原因 [N01] |
| P-2 | 同一进程状态下，登记的原生预处理与处理函数处理训练集的真实格式场景。**至少一个场景实际走进原生分支**，并对它逐项做取标签程序里的核对：输出个数、中心对象与场景身份、维度、前 30 位掩码相等、坐标有限 [C06][C07] | 走查表第 6 步 [C13] | 源的有效位不动，只把原生返回掩码前 30 位翻一位，核对停在掩码不等那一项 [C07] |
| P-3 | 预检 b 全程不写访问记录，不构造真实的取标签对象，不打开也不列评估集场景目录与标注文件。钩子除打开文件外还要盖住列目录。原扫描函数里哪几段被省略或替代，逐项写明 [N01] | 不耗访问 [N01] | 负例与干净的正例分开记：钩子拦下一次对评估集场景目录的打开，再拦下一次列目录 [N01] |
| P-4 | 门、采证、监视的公共逻辑是一份摘要固定的文件。正式与演练各有一份摘要固定的调用脚本，两份的差异只有：模式、配置路径与摘要、运行目录、放行三参数；差异清单随交付。正式那份启动的命令与交付 6.2 草稿逐项相同 [C14]，除放行三参数外全是字面量；环境脚本、解释器路径、工作目录写死，其中任一步失败即停。**正式那份在我批准之前不运行**，只做静态核对 [N01] | 走查表第 0 步 [C13] | 参数缺一个时不启动 [N01]；环境脚本加载失败时不启动 [N01] |
| P-5 | 门在调用脚本里、紧挨着启动那一行判：正式运行目录不存在 [C09]；服务器侧访问日志文件不存在或为空 [C15]；GPU0 的空闲显存读数有效，且不少于你实测需要定的门。读数缺失或解析不了，按不满足处理。不满足就不启动并写明原因；不等待，不给任何进程发信号，不换目录 [N01] | 负责人的同卡决定 [C16]；这一次访问不被第二次启动重复 [N01] | 运行目录已存在 [N01]；读数低于门 [N01]；读数缺失 [N01]；访问日志里已有一行 [N01] |
| P-6 | 采证写在正式运行目录**之外**的单独目录 [C09]。起跑前：GPU0 上每个进程的进程号、账号、显存，空闲显存，`/mnt/evo` 与运行目录所在盘的可用空间，可用内存，原始读数照留。运行中定时记 GPU0 上的进程，并记标签进程事件日志最后一条的时间。标签进程退出后再采一次卡，列运行目录里每个文件的名字、大小、权限，并抄下服务器侧访问日志的各行。某次采样失败就记为失败，不记成“没有进程” [N01] | 证据清单 E-5、E-7、E-11 [C17] | 缺退出后那一次采样时，采证的检查报错 [N01] |
| P-7 | 标签进程在 tmux 里跑，终端上留一路输出。读回的是标签进程自己的进程号，不是外壳或管道的，连同本次运行目录、命令行、本次新日志的第一条。标签进程真实的返回码或信号单独存成一个文件，不取管道末级的。读不到进程号或进度时只核现状，不再拉起第二次 [N01] | 起跑后能确认真的起来了；不重复访问 [N01] | 读回的进程号是外壳的那个时，检查报错 [N01] |
| P-8 | 放行文件由一份生成脚本生成，输入四样：签字记录在 241 上的路径与摘要，其中摘要是我批准时给出的那一个，在脚本里是字面量；已按原字节读回的总日志开始行的摘要；正式配置的摘要；登记放行件的路径与摘要。字段照交付 6.3 [C18]。生成出的文件与它的摘要保留到收尾 [N01] | 放行文件不靠手敲；签字对得上 [C19] | 字段多一个或少一个时正式入口拒绝 [N01]；签字记录的摘要与字面量不等时生成脚本拒绝 [N01] |
| P-9 | 次序：先追加总日志开始行并落盘，按原字节读回、去掉行末换行求摘要；再生成并核验放行文件；再过门起跑 [C11]。开始行与结束行按开始行的摘要一一配对。总日志里已有本用途未配对的开始行、残行或重复行时，不写新行，先报。门拒绝或标签进程没起来时，也为已写的开始行写结束行，标签打开数写 0。退出后的结束行照实际退出写；确定不了的字段写“未知”，不填成未读或成功。本件只要脚本和它在临时副本上的演练，不往真的总日志里写 [N01] | 证据清单 E-4 [C17] | 在临时副本上把刚写的开始行改一个字节，读回核对报错 [N01] |

说明 [N01]：

- **P-1 或 P-2 不过就停下报告**，照 CL1135 [C01]。
- **P-2 的场景来源**照 CL1135 第 1 节说明第二条 [C01]。
- **演练**：用演练那份调用脚本，配合成配置和新目录，在 241 上把门、采证、监视、启动、退出后采样整套走一遍 [N01]。
- **退出后的报告分开写四件事** [N01]：访问记录文件在不在、完不完整；事件日志里有没有开始查场景；服务器侧访问日志有哪几行；标签进程真实的退出状态。访问记录文件一旦创建，这次访问就算已用 [C20]。记录残缺或几处互相矛盾时只报告，不换目录再启动 [N01]。
- **标签进程卡住不动**（事件日志长时间没有新的一条）：不自动结束它，不给它发信号，报我，由负责人定 [N01]。读帧的等待只在读之前有超时，这是已知的残余 [C21]。
- **第 2 节第 4 项的摘要加两个**：241 上部署的登记读取程序里的 `preflight.py`，以及交付 6.2 草稿里的 `env.sh` [C14][C22]。
- **不要你做的** [N01]：实测管道容量；为估时重跑全量 CPU 回退；每窗逐 k、逐臂的前向明细；对冻结包的任何改动。

## 2 访问块补全

CL1135 的访问块漏了已绑定程序按设计要读的几处 [C23][C24][C25]。下面补上。这些路径由已绑定的程序按它的配置去读；你新写的脚本不去列或翻这些目录，只在需要确认配置里点名的那个文件在不在时才看 [N01]。

**停下来报的**照 CL1135 第 53 行 [C01]。检查纪律 v4 照旧 [C26]。

## 3 我读了什么，没读什么

见把关记录第 3 节 [C03]。另：`/mnt/evo/thsxw/cl436_a_dev35_02/run` 与 `stage` 是合成配置引用的目录，里面具体有什么我没有核；所以只许经合成配置由已绑定程序读 [C27]。

```access
READ   | pc  | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135
READ   | pc  | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /home/thsxw/cl131/formal_s20261008/code
READ   | 241 | /home/thsxw/womd_training/cl213/restart_v2
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/CONFIG_DIFF_CL250.json
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/run
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/stage
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```

```claims
C01 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\GATE_CL1142_CODEX_REVIEW_MULTIOBJ_WOMD_WALK_r2.md | 5233110bdc8263c94a352f95f75ad1d624e7f14e01351faccabc873b1df5792e
C04 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\REVIEW_CL1135_MULTIOBJ_WOMD_WALK.md | f7f7473512ac08e74a65d40aa2593bdec4110a7d8a01ff8fccc4c98302e9abd2
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 291 | contains "if sha256_bytes(raw) != loc['sha256']:"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 308 | contains "if row.get('cached') and valid.all():"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 320 | contains "if not np.array_equal(m[:30].astype(bool), valid):"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 346 | contains "if cfg['mode'] != a.mode:"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 348 | contains "if os.path.lexists(a.root):"
C10 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | 51 | contains "生成放行文件，写总日志开始行，起跑"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 242 | contains "本行去掉行末换行的 SHA256 填进放行文件"
C12 | plan | CL1142.P-1:P-9
C13 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 201 | contains ". /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 2 | contains "/home/thsxw/cl131/cl1005_multiobj/womd/formal/ACCESS_LOG_WOMD_MULTI.jsonl"
C16 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C17 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 216 | contains "字段必须正好是下面七个"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 43 | contains "U.bound(rel['owner_ruling'])"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 282 | contains "consume_attempt(self.run_dir, seed"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 49 | contains "select.select([self.p.stdout.fileno()]"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\preflight.py | 139 | contains "import adapters as AD"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 206 | contains "/home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 12 | contains "ENVD=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_sandbox.sh | 16 | contains "TRAIN=/home/thsxw/womd_training/cl213/restart_v2"
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_standin.json | e16169836fca2c05073da30d773179b565c66ffe0a99c1c2431d8ce54c438ea5
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```