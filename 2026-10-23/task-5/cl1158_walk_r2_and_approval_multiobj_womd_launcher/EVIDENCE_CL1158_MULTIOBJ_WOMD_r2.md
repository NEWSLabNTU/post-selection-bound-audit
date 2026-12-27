# 证据清单 CL1158（第 2 版）：AutoBot 多对象 WOMD 正式运行之后还要用到、过后拿不回来的东西 [C01]

Tier 3 - 判错的代价：那一次标签访问做完了，登记或论文要的某件证据却没有留下，不能为它重读；恢复途径：本表自己不批准任何运行，批准写在同目录的批准件里 [N01]。
Action: none

写于 2026-12-14 01:16，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**本件取代证据清单 CL1135 [C02]。** 旧表里标“起跑脚本抓”的四项（E-4、E-5、E-7、E-11）当时算缺；现在脚本有了，我逐行读过，下面写明各由哪一行抓 [C03][C04][C05]。E-1、E-2、E-3、E-6、E-8、E-9、E-10 由运行自己留，照旧表，不重抄 [C02]。

路径简写：`S2` = `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2` [N01]。

| 编号 | 谁要它 | 证据是什么 | 哪一行写出来 | 过了什么时候就没有 | 状态 |
|---|---|---|---|---|---|
| E-4 | “标签只再打开一次”，总日志一侧 [C06] | 本机总日志里的开始行与结束行；两行按开始行的摘要配对 | `shared_log.py` 的 `start` 与 `end` [C07][C08] | 开始行要在放行文件之前写 | 由执行方在 PC 上运行这份脚本抓。真日志的格式没有试过；写不进去时脚本不写并退出，那时不起跑 [C09] |
| E-5 | “逐帧带方向的误差不落盘” [C06] | 标签进程退出后运行目录里每个文件的名字、大小、权限 | `wmo_evidence.py` 的 `post` 写 `FILES.txt` [C10] | 别的东西写进运行目录之前 | 起跑脚本抓：标签进程一退出就由同一个外壳调用 [C11] |
| E-7 | 负责人同卡可以跑的决定；签字单写明当时卡上有别人 [C12] | GPU0 上每个进程的进程号、账号、显存：起跑前、运行中每 30 秒、退出后各有 | `wmo_start_common.sh` 的采卡函数；三处调用分别写 `BEFORE.txt`、`DURING.txt`、`AFTER.txt` [C13][C14][C15] | 运行期间 | 起跑脚本抓。某次采样失败记为失败，不记成没有进程 [C16] |
| E-11 | 起跑当时的空闲显存、盘、主存 | 过门时的三个读数 | `wmo_start_common.sh` 的门写 `GATE.txt` [C17] | 起跑那一刻 | 起跑脚本抓。演练里这一行已经写出 [C18] |
| E-12（新） | 补充 01：退出后分开写四件事 [C19] | 访问记录在不在、完不完整；事件日志有没有开始查场景；服务器侧日志有哪几行；标签进程自己的退出状态 | `wmo_evidence.py` 的 `post` 写 `POST_EXIT.json` [C20] | 退出之后随时可写，但要在别人动运行目录之前 | 起跑脚本抓。演练里四项齐全，采证检查通过 [C21] |
| E-13（新） | 起跑后确认起来的是标签进程 | 标签进程自己的进程号、命令行全文、进程名；它自己的返回码或信号 | `PROCESS.txt` 与 `EXIT` [C22][C23] | 进程活着的时候；返回码在退出那一刻 | 起跑脚本抓。演练里进程号与标签进程自己写进服务器侧开始行的相同 [C24] |
| E-14（新） | 结果对应哪份起跑脚本、放行文件、开始行 | 调用脚本的路径与摘要、放行摘要、开始行摘要、时刻 | `CALL.txt` [C25] | 起跑那一刻 | 起跑脚本抓 |

**拿不到的：** 标签进程的内存峰值，没有哪一行记它 [N01]。它不是登记或论文要的量，只影响我对主存余量的判断；演练过门时可用内存 102,548,052 kB，门是 25,165,824 kB [C18][C26]。

**读完之后才写、失败会怎样：**
- 主结果先写，描述结果后写；描述阶段失败，主结果保留 [C02]。
- 退出文件先于退出后的采卡写下；采卡命令卡住时退出状态仍在，退出报告可事后用同一程序补一次，因为它只新建文件、不覆盖 [C23][C27]。
- 退出报告里的结果摘要取自盘上的结果文件；结束行抄这些摘要 [C20][C08]。

**逐窗每颗的 S_k 总收益表留在 241 的运行目录，不取回本机**，照旧表 E-10 [C02]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1142_CL1145_PREFLIGHT_R3_AND_LAUNCHER.md | 183b05cafd86245cc529c5b8f29a7a1572f3d3456c1724254a232cdac4bfebd8
C02 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C03 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
C06 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | 100 | contains "'kind': 'start', 'time': now(), 'purpose': PURPOSE,"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | 122 | contains "'start_line_sha256': start_sha"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | 37 | contains "the last line of the log has no line end"
C10 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 59 | contains "FILES.txt"
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 126 | contains "/usr/bin/python3 -I -S -B"
C12 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 109 | contains "BEFORE.txt"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 121 | contains "DURING.txt"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 125 | contains "AFTER.txt"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 34 | contains "SAMPLE FAILED processes"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 59 | contains "GATE.txt"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\GATE.txt | 1 | contains "gpu0_free_mib=21736 gate=8192 evo_bytes=158110109696 ram_kb=102548052"
C19 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 102 | contains "POST_EXIT.json"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\ev\EVIDENCE_CHECK.txt | 13 | contains "EVIDENCE COMPLETE"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 115 | contains "PROCESS.txt"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 124 | contains "ended=$(date -Iseconds)"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\CHECK_S02.txt | 42 | contains "P-7 pid equals the one the label process wrote itself"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 93 | contains "CALL.txt"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 11 | contains "MIN_RAM_KB=25165824"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 28 | contains "with open(p, 'x', encoding='utf-8'"
N01 | nocode | 统筹的判定、范围说明与未核事项；代码行为的依据在同行或上文的 C 标签里
```
