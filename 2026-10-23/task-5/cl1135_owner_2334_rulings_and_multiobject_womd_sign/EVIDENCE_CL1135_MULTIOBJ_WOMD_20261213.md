# 证据清单 CL1135：AutoBot 多对象 WOMD 正式运行之后还要用到、过后拿不回来的东西 [C01]

Tier 3 - 判错的代价：那一次标签访问做完了，登记或论文要的某件证据却没有留下，不能为它重读；恢复途径：本表不批准任何运行，标“起跑脚本抓”的几项先由执行方写进脚本，我按摘要批准后才算数 [N01]。
Action: none

写于 2026-12-13 23:43，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

走查表在同目录的 `WALK_CL1135_MULTIOBJ_WOMD_20261213.md`，我读了什么、没读什么写在那里 [N01]。路径简写 `P` = `T5\cl1005_multi_object_autobot_dev\womd_port` [N01]。

| 编号 | 谁要它 | 证据是什么 | 哪一行写出来 | 过了什么时候就没有 | 状态 |
|---|---|---|---|---|---|
| E-1 | 设计页第 4 节第一项：单动作组合重现账本 [C02] | 无标签阶段的全窗口比对结果；正式运行里的热身比对事件 | 前者已在交付里 [C01]；后者由标签进程写进事件记录 [C03] | 不会没有 | 运行自己留 |
| E-2 | 设计页第 4 节第二项：k = 1 臂与 S(F0) 相同 [C02] | 每颗六个布尔值 | 写进事件记录，也写进主结果 [C04][C05] | 不会没有；不通过时只在事件记录里 | 运行自己留 |
| E-3 | “标签只再打开一次” [C06] | 运行目录里的访问记录；服务器侧日志的开始行与结束行；结束记录里的打开次数 | 访问记录由登记的取标签程序写 [C07]；开始行、结束行、结束记录由标签进程写 [C08][C09][C10] | 不会没有 | 运行自己留 |
| E-4 | 同上，总日志一侧 | 本机总日志里的开始行与结束行 | **代码不写**：程序只比对放行文件里那串摘要与命令行给的是否相同 [C11] | 开始行要在起跑之前写 | **起跑脚本抓**；总日志我按规定不打开，由执行方写并报回两行的摘要 [N01] |
| E-5 | “逐帧带方向的误差不落盘” [C06] | 运行结束后运行目录的完整文件清单（名字、大小、权限） | **代码不写** [N01] | 运行结束后随时可列，但要在别的东西写进去之前列 | **起跑脚本抓** |
| E-6 | 结果对应哪份代码、配置、放行文件 | 开始行里的配置摘要、放行文件摘要、总日志开始行摘要 | 标签进程 [C12] | 不会没有 | 运行自己留。代码摘要不单独写进结果，由配置摘要间接绑定 [C13] |
| E-7 | 负责人 23:34：同卡可以跑 [C14]；签字单要写明当时卡上有别人 | 起跑时与运行中 GPU0 上的进程（进程号、账号、显存） | **代码不写** [N01] | 运行期间 | **起跑脚本抓**：起跑前一次，运行中定时，结束后一次 |
| E-8 | 结果是在哪种设备上算的 | 子进程失败次数、最后用的是第几条命令 | 描述结果里有 [C15]；换命令时事件记录里也有 [C16] | 不会没有 | 运行自己留 |
| E-9 | 论文里批效应的界限 [C17] | 71 窗三颗的批效应测量 | 已在交付里 [C01] | 已有 | 已有 |
| E-10 | 以后的分析可能要逐窗的总收益 | 每窗每颗 S_k 总收益的表 | 标签进程写在运行目录里 [C18] | 不会没有 | 运行自己留。留在 241，不取回本机；登记读取的逐窗总收益表也是这样留在 241 的 [C19] |
| E-11 | 起跑当时的空闲显存与盘 | 起跑前的读数 | **代码不写**：环境检查只返回布尔值 [C20] | 起跑那一刻 | **起跑脚本抓** |

**拿不到的：** 没有 [N01]。标“起跑脚本抓”的四项在脚本写出来之前算缺 [N01]。

**读完之后才写、失败会怎样（走查规则第 7 条）：**
- 主结果先写，描述结果后写；描述阶段失败，主结果保留 [C05][C01]。
- 结束行写不进去：结果已在盘上，只是退出码与日志不整齐，见走查表第 10 步 [N01]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 168 | contains "R.event('warmup'"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 201 | contains "R.event('check_2', seed=s, **checks[s])"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 270 | contains "checks={str(s): checks[s] for s in U.SEEDS}"
C06 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 45 | contains "'ACCESS_%d.jsonl' % seed"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 64 | contains "U.append_line(cfg['access_log'], start_record)"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 365 | contains "event='closed'"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 353 | contains "label_openings=1"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 41 | contains "rel['shared_log_start_line_sha256'] != shared_line"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 172 | contains "'release_sha256': a.release_sha, 'shared_log_start_line_sha256': a.shared_line"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_common.py | 67 | contains "cfg['code'][f]"
C14 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 5 | contains "不必等241 GPU0完全空闲，剩余显存够就行"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 326 | contains "child_failures=pool.failures, child_command_used=pool.at"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 101 | contains "self.on_event('next_command', command=self.at)"
C17 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_33_MULTIOBJ_WOMD_CHECK_LAYOUT.md | 32 | contains "论文里关于批效应的界限，按这组实测来写"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 275 | contains "SCENE_TOTALS_MAIN.csv"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 72 | contains "'S': col('S_F0_total_mm')"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | 101 | contains "return {'non_dumpable': True"
N01 | nocode | 统筹的判定、对“代码不写”的归纳与处置；我读过的文件范围见走查表第 1 节
```
