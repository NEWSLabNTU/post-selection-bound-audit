# 批准 CL1178：AutoBot 多对象 WOMD，起跑脚本第 4 版按摘要批准，现在可以写总日志开始行并起跑 [C01]

Tier 3 - 判错的代价：WOMD 评估标签为这项分析追加的那一次访问用掉而读不出结果，不能重读；恢复途径：访问记录写下之前的每一步失败都不耗访问，怎么再来写在第 3 节 [C02]。
Action: approve T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh

写于 2026-12-14 12:28，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付第 4 版回报的会话（AutoBot 多对象 WOMD）[C01]。

SUPERSEDED-OK ssh_log.py 241 的连接工具一直是这一份，同目录里名字相近的是别的任务留下的副本 [N01]
SUPERSEDED-OK shared_log.py 同目录的 shared_log_rehearsal.py 是演练副本，正式只用这一份 [N01]

**转发即可执行，不用再等我一行放行** [N01]。本件取代批准 CL1158 的第 0、2、3 节 [C03]。

## 0 结论

- **第 4 版回报收下，没有要退回的地方。** `R-1` 到 `R-3` 和不许弄坏的两件，我对着差异和原始输出逐行核过 [C01][C04][C05]。走查表第 3 版与证据清单第 3 版在本件目录 [C02][C06]。
- **负责人的签字覆盖这一次。** 签的是签字单第 2 版 [C07][C08]。三个起跑条件里，预检 b 通过、按摘要批准这两条到此齐备；显存那一条由起跑脚本当场判 [C02]。
- 第 4 版没有再送跨家族复审。前两轮 Codex 的意见都处置过，这次只改了我认定相关的三处 [C09]。

## 1 批准的字节

字节变了，批准就失效 [N01]。

| 文件 | 在哪里用 | SHA-256 |
|---|---|---|
| `call_formal.sh` | 241 的 `s06/`，由你放上去 | `36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5` [C10] |
| `wmo_start_common.sh` | 241 的 `s06/`，已在 | `0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d` [C11] |
| `wmo_evidence.py` | 同上 | `c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb` [C12] |
| `verify_release.py` | 同上 | `ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef` [C13] |
| `shared_log.py` | PC 的 `s06\stage\` | `4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833` [C14] |
| 填好的放行生成脚本 | 241 的 `s03/sign/make_release_filled_85f3acd5.py`，已在 | `eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721` [C15] |
| 签字记录 CL1146 | 241 的 `s03/sign/`，已在 | `85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af` [C08] |
| `env.sh` | 241 的 `v4/`，已在 | `a5f698b3…`，全文在 `s06\records\AB_RUN.txt` 第 63 行 [C16] |

`make_release.py` 与 `fill_ruling_sha.py` 不用再放到 241：填好的那份已经在了 [C15]。

## 2 次序（从上到下，不跳步）

1. **241，放一个文件、只读地看一遍：**
   - 放 `call_formal.sh`；上表在 241 的每个文件求一次摘要，和表里相同 [N01]。
   - 用 12:08 那两份脚本重做 A、B：都通过，而且三个摘要与 12:08 相同 [C17][C18][C19]。
   - `formal`、`formal_release`、`formal_launch` 三个目录都不在；没有同名 tmux 会话 [N01]。
   - 三个门的量都够：GPU0 空闲 8,192 MiB、`/mnt/evo` 可用 70,000,000,000 字节、可用内存 25,165,824 kB [C20][C21][C22]。
   - 有一项不符：不写开始行，报我。只是三个门的量不够：隔 15 分钟再看，够了就往下；今天 20:00 还不够，报我 [N01]。
2. **PC，写开始行：** `shared_log.py start`，三个参数依次是总日志路径、签字记录摘要、一个新的记录文件 [C23]。总日志是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` [N01]。接着 `readback` 读回。只经这份脚本读写总日志，不打开、不打印它别的内容 [N01]。
   - 退出 3：日志没动，报我。退出 4 或回读不过：只许再用 `readback` 看，不再写，报我 [C24]。
3. **241，写放行文件：** 运行填好的放行生成脚本，五个参数依次是：签字记录在 241 的路径；读回的开始行摘要；正式配置摘要 [C25]；`/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json`；它的摘要 [C26]。再用 `verify_release.py` 核一遍，要看到接受和 5,867 个定位 [C13][C27]。任一步拒绝：停下报我，先不要“没有启动”的报告 [N01]。
4. **241，起跑：** `call_formal.sh`，三个参数依次是放行文件路径、放行文件摘要、开始行摘要 [C28]。
5. **看退出码** [C29]：
   - **0：** 已起来并读回。之后只读地看，隔几分钟一次，不给任何进程发信号 [N01]。我估计全程 30 到 45 分钟，这是签字单里的旧估计 [C07]。
   - **3，原因是三个门的量之一：** 没有启动。不要“没有启动”的报告；量够了，用同一条开始行、同一份放行文件再调用 [C30]。今天 20:00 还起不来，报我 [N01]。
   - **3，别的原因：** 没有启动。停下报我，也先不要那份报告：要了就永久关掉这条开始行 [C31]。
   - **4：** 情况不明。只读地看现状，报我，不再拉起 [C29]。
6. **进程退出后：** 采证由起跑脚本自己做。取回 `POST_EXIT.json`、放行文件和整个采证目录，在 PC 用 `shared_log.py end` 写结束行，再 `readback` [C32]。
   - 采证标成残缺，或两个标记都没有：用 `wmo_evidence.py again` 补一次，再拿补采的退出报告写结束行 [C33]。不手工调用 `post` [N01]。
   - 打开数是“未知”或有矛盾项：照报告的原样写结束行，报我 [N01]。
7. **取结果：** `RESULTS_MAIN.json` 与 `RESULTS_DESCRIPTIVE.json` 取回 PC，求摘要，和退出报告里的对上。`SCENE_TOTALS_MAIN.csv` 留在 241，不取回、不打印 [C34]。

**停下来报的：** 事件日志 15 分钟没有新的一条，先报我，不结束进程，由负责人定 [C07]。访问记录写下以后，任何失败都不重启、不重读、不换目录，只报告 [C07]。

## 3 失败了怎么再来

照走查表第 3 版第 3 节 [C02]。要紧的是两句：门不够被拒，同一条开始行可以再用；要过“没有启动”报告的开始行，再也不能用 [C30][C31]。只用 `s06` 里的程序，`s05` 的不许再跑 [N01]。

## 4 交回

一份交付，写明 [N01]：

- 两行总日志的摘要、放行文件与它的摘要、采证目录、退出报告；
- 两份结果文件的路径与摘要；
- 主读数两项（S_k − N6 与 S_k − S(F0)），k = 2、3、5 各是多少、区间、三颗各自的数，从结果文件里读出来照抄；
- 两项登记对比的重算值与登记值，并排写，不判断 [C07]；
- 起跑前后 GPU0 上有谁、各占多少；子进程换没换过命令；
- 有没有自己修的工程问题。

**不写结论。** 怎么读、论文能写哪一句，按设计页由我定 [C35]。

## 5 不要你做的

改上表任何一个字节；再演练；测内存峰值；换运行目录；再送复审；碰别人的进程 [N01]。检查纪律 v4 照旧 [C36]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。

## 6 访问块

本件为这一次正式运行解除此前对三个正式目录和 `/mnt/evo/thsxw/womd_eval/formal_v1/converted` 的禁止。后者只给两种用途：由 `call_formal.sh` 启动的标签进程照正式配置去读；B 件对 5,867 个路径取文件状态 [C25][N01]。

```access
READ   | pc  | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start
READ   | pc  | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher
READ   | pc  | T5\cl1146_signature_multiobj_womd_sign_sheet_r2
READ   | pc  | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
WRITE  | pc  | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
READ   | pc  | T5\cl436_womd_reader_implementation
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl131/cl1005_multiobj/womd
READ   | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20
READ   | 241 | /home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv
READ   | 241 | /home/thsxw/cl131/cl196_womd_stage0
READ   | 241 | /home/thsxw/cl131/formal_s20261008/code
READ   | 241 | /home/thsxw/womd_training/cl213/restart_v2
READ   | 241 | /home/thsxw/cl133/src/MetaDrive/metadrive
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/CONFIG_DIFF_CL250.json
READ   | 241 | /mnt/evo/thsxw/cl436_a_dev35_02/inputs
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1174_LAUNCHER_R4.md | 1300d27d678524c1212327cd934d06e6b74193aa4b163f9b79084cb6b9feb97e
C02 | sha | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start\WALK_CL1178_MULTIOBJ_WOMD_r3.md | cdc02f5823dc05e43ae2e8e08624b1e317caa3dca51b544f6ef49b3589d19341
C03 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C04 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\DIFF_r3_r4.txt | 90680d4218f772aed4cbc51b5d7e77690cc763ea79814b72c0643585e124b0ab
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\CHECK_S06.txt | 24 | contains "CHECK_S06 23 items, 0 different PASS"
C06 | sha | T5\cl1178_approval_multiobj_womd_launcher_r4_and_start\EVIDENCE_CL1178_MULTIOBJ_WOMD_r3.md | 828ae68d4a214172ae438b5f587ac08bbe3725a41fe7e0d978c0d830495a513d
C07 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C08 | sha | T5\cl1146_signature_multiobj_womd_sign_sheet_r2\SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md | 85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af
C09 | sha | T5\cl1174_ruling_multiobj_womd_launcher_r3_codex_review_disposition\RULING_CL1174_MULTIOBJ_WOMD_R3_REVIEW_DISPOSITION.md | be8b182b165535abe4bd762323b5a26dd5ec121357cad35e0a6ae42d0877bad4
C10 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 36e874b9afbff46b9729214322039c9155c98e47c814ca88547cee676dd0c7f5
C11 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 0195ca616b9da3e34558607853cc4388517454e2b1afb575b8d77d9896ab6e9d
C12 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | c83294c81a6bdb31a3add2db8631dbba0debd04fec1c389e893b9d9cdc14b0bb
C13 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C14 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 4eea7f0e06251081d6eca41b401a65f591b6de9a790964b24f5a59d3bea39833
C15 | exec | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\make_release_filled_85f3acd5.py | eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 63 | contains "a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 13 | contains "762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 25 | contains "eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\records\AB_RUN.txt | 53 | contains "763bf2f73292a242500ce75c52280475e2e0e951724d337ff194508f8dfb0e30"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 9 | contains "MIN_FREE_MIB=8192"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 10 | contains "MIN_EVO_BYTES=70000000000"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 11 | contains "MIN_RAM_KB=25165824"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 3 | contains "shared_log.py start    LOG OWNER_RULING_SHA256 RECORD"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 9 | contains "3 not written, the log was not touched; 4 the log was touched and the result is not as it must be"
C25 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 14 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\verify_release.py | 13 | contains "RELEASE ACCEPTED, locators"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\call_formal.sh | 2 | contains "RELEASE_PATH RELEASE_SHA256 START_LINE_SHA256"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_start_common.sh | 4 | contains "0 started and read back; 3 not started; 4 started or unclear, look first and do not start again"
C30 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\fetched\chain_b.log | 9 | contains "the same call again, with the new start line"
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 6 | contains "closes the start line for good"
C32 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\shared_log.py | 5 | contains "shared_log.py end      LOG START_LINE_SHA256 RECORD POST_EXIT.json RELEASE.json"
C33 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s06\stage\wmo_evidence.py | 243 | contains "SUPPLEMENT COMPLETE"
C34 | line | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | 196 | contains "每窗每颗的 S_k 总收益"
C35 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C37 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、范围、约束、估计、未核事项与阅读说明
```
