# 证据清单 CL1178（第 3 版）：AutoBot 多对象 WOMD 正式运行之后还要用到、过后拿不回来的东西 [C01]

Tier 3 - 判错的代价：那一次标签访问做完了，登记或论文要的某件证据却没有留下，不能为它重读；恢复途径：本表自己不批准任何运行，批准写在同目录的批准件里 [N01]。
Action: none

写于 2026-12-14 12:27，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**本件取代证据清单第 2 版 [C02] 的总表。** 起跑脚本换成第 4 版，行号都变了，我照新代码重新对了一遍。由标签进程自己留的 E-1、E-2、E-3、E-6、E-8、E-9、E-10 没有变，照第 1 版 [C03]。

路径简写：`S6` = `T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage` [N01]。

| 编号 | 谁要它 | 证据是什么 | 哪一行写出来 | 过了什么时候就没有 | 状态 |
|---|---|---|---|---|---|
| E-4 | “标签只再打开一次”，总日志一侧 [C04] | 总日志的开始行与结束行，按开始行摘要配对；每行另有一份本机记录，先于日志落盘 | `shared_log.py` 的 `start` 与 `end` [C05][C06][C07] | 开始行要在放行文件之前写 | 执行方在 PC 上跑这份脚本抓 |
| E-5 | “逐帧带方向的误差不落盘” [C04] | 退出后运行目录里每个文件的名字、大小、权限 | `wmo_evidence.py` 写 `FILES.txt` [C08] | 别的东西写进运行目录之前 | 起跑脚本抓，进程一退出就写 [C09] |
| E-7 | 负责人同卡可以跑的决定；签字单写明当时卡上可以有别人 [C10] | GPU0 上每个进程的进程号、账号、显存：起跑前、运行中每 30 秒、退出后 | `BEFORE.txt`、`DURING.txt`、`AFTER.txt` [C11][C12][C13] | 运行期间 | 起跑脚本抓。采样失败写成失败，不写成没有进程 [C14] |
| E-11 | 起跑那一刻的显存、盘、主存 | 过门时的三个读数 | `GATE.txt` [C15] | 起跑那一刻 | 起跑脚本抓，演练里已写出 [C16] |
| E-12 | 退出后分开写的四件事 | 访问记录、事件日志、服务器侧日志、进程自己的退出状态；打开数；各处是否矛盾 | `POST_EXIT.json` [C17] | 别人动运行目录之前 | 起跑脚本抓。打开数写 0 要逐项有正面证明，否则写“未知” [C18] |
| E-13 | 起来的是标签进程，不是外壳 | 进程号、命令行全文、进程名；返回码或信号 | `PROCESS.txt` 与 `EXIT` [C19][C20] | 进程活着的时候；返回码在退出那一刻 | 起跑脚本抓，检查里和服务器侧开始行的进程号对过 [C21] |
| E-14 | 结果对应哪份脚本、放行文件、开始行 | 模式、运行目录、配置、放行件、开始行、三份脚本的摘要 | `CALL.txt` 与 `RUN.json` [C22][C23] | 起跑那一刻 | 起跑脚本抓。`RUN.json` 是第 3 版起新加的 [N01] |
| E-15（新） | 采证自己齐不齐 | 完成标记，或残缺标记加原因，二者只有一个 | `COMPLETE` 或 `EVIDENCE_INCOMPLETE` [C24][C25] | 无 | 起跑脚本写。两个都没有，按残缺对待 [N01] |
| E-16（新） | 一条开始行若被关掉，是什么时候 | 关闭标记与时刻 | `formal_launch` 里的 `CLOSED_` 加开始行摘要 [C26] | 无 | 只在要过“没有启动”报告时才有 [N01] |

**拿不到的：** 标签进程的内存峰值，没有哪一行记它。演练里只有起跑前与退出后两个可用内存读数，分别是 99,250,908 与 96,860,688 kB，门是 25,165,824 kB [C27][C28][C29]。它不是登记或论文要的量 [N01]。

**读完之后才写、失败会怎样：**

- 主结果先写，描述结果后写；描述阶段失败，主结果保留，照第 1 版 [C03]。
- 退出文件与退出报告先于退出后的采卡写下，采卡卡住也不丢 [C09]。
- 补采进新的子目录，第一次的证据不动；它的完成标记只说明补采程序走完 [C30]。
- 结束行抄退出报告里的结果摘要，并核对放行文件属于同一条开始行 [C07]。

**逐窗每颗的 S_k 总收益表留在 241 的运行目录，不取回本机**，照第 1 版 E-10 [C03]。

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1174_LAUNCHER_R4.md | 1300d27d678524c1212327cd934d06e6b74193aa4b163f9b79084cb6b9feb97e
C02 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\EVIDENCE_CL1158_MULTIOBJ_WOMD_r2.md | c7156fa881f025d8e72f84899daf6c02b22711bb2ee4db5df509b4da224659ec
C03 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C04 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 148 | contains "'kind': 'start', 'time': now(), 'purpose': PURPOSE"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 210 | contains "'start_line_sha256': start_sha"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 237 | contains "the release file is not bound to this start line"
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 117 | contains "FILES.txt"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 158 | contains "before the card is read: that reading can hang"
C10 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 142 | contains "BEFORE.txt"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 154 | contains "DURING.txt"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 159 | contains "AFTER.txt"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 34 | contains "SAMPLE FAILED processes"
C15 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 62 | contains "GATE.txt"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\GATE.txt | 1 | contains "gpu0_free_mib=22785 gate=8192"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 197 | contains "POST_EXIT.json"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 184 | contains "openings = 1 if record and here else 0 if all(v is True for v in proof.values()) else UNKNOWN"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 148 | contains "PROCESS.txt"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 157 | contains "ended=$(date -Iseconds)"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\EVIDENCE_CHECK.txt | 11 | contains "OK       PID: equals the pid in the server-side start line"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 86 | contains "CALL.txt"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 87 | contains "RUN.json"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 163 | contains "COMPLETE"
C25 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 164 | contains "EVIDENCE_INCOMPLETE"
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 254 | contains "'CLOSED_' + line_sha"
C27 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\BEFORE.txt | regex ^ram_available_kb 99250908$ | exactly 1
C28 | output | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\ev\AFTER.txt | regex ^ram_available_kb 96860688$ | exactly 1
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 11 | contains "MIN_RAM_KB=25165824"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 242 | contains "about this folder only; the first evidence keeps its own mark"
N01 | nocode | 统筹的判定、范围说明与未核事项；代码行为的依据在同行或上文的 C 标签里
```
