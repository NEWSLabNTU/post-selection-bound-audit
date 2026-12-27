# 批准 CL1158：AutoBot 多对象 WOMD 起跑脚本按摘要批准；写总日志开始行之前还要等我一行放行

Tier 3 - 判错的代价：WOMD 评估标签为这项分析追加的那一次访问用掉而读不出结果，不能重读；恢复途径：本件批准的是字节，第 3 节各步在我另发放行之前不做，第 2 节各步都不耗访问、可重做 [C01]。
Action: approve T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh

写于 2026-12-14 01:18，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付回报的会话（AutoBot 多对象 WOMD 执行）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]
SUPERSEDED-OK make_release.py 同目录的 make_release_unfilled.py 是演练里“摘要未填”那一例用的副本，不是后继版本 [C06]

## 0 结论

- **回报接受。** 预检 b 第三版、六样身份、读源码、起跑脚本第二版的演练，我对着输出与脚本核过，没有要退回的地方 [C01][C09]。
- **下面七个文件按摘要批准**，字节变了批准就失效 [N01]。
- **现在还不能写总日志开始行。** 这是能读真值的一步，走查表与起跑脚本要先过一次跨家族复审；复审回来我把关后发一行放行，你再做第 3 节 [C09][C10]。等的这段时间请做第 2 节 [N01]。
- 负责人已签签字单第 2 版，签字记录的摘要就是下表最后一行，填进放行生成脚本的是它 [C11][C12]。

| 文件（在回报目录的 `s01\stage_r2\`，241 上在 `womd/cl1135/s02/`） | 用途 | SHA-256 |
|---|---|---|
| `call_formal.sh` | 正式起跑 | `dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67` [C03] |
| `wmo_start_common.sh` | 门、采证、监视 | `23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81` [C04] |
| `wmo_evidence.py` | 退出后的四件事与采证检查 | `046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87` [C05] |
| `make_release.py`（未填） | 放行生成 | `310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75` [C06] |
| `fill_ruling_sha.py` | 填签字摘要 | `184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7` [C07] |
| `verify_release.py` | 放行核验 | `ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef` [C08] |
| `shared_log.py` | 总日志开始行、读回、结束行 | `fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c` [C13] |
| 填好的放行生成脚本（我在本机用你的填写脚本填出，放在本件目录） | 正式运行用的就是这一份的字节 | `eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721` [C14] |
| 签字记录 CL1146 | 填进去的字面量；241 上那份的摘要也是它 | `85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af` [C12] |

## 1 我核了什么

走查表第 2 版与证据清单第 2 版在本件目录，我读了什么、没读什么写在走查表第 1 节 [C09][C15]。

## 2 现在就做（都不开标签、不写总日志、不启动标签进程）

性质由我写，做法与核对脚本由你定，照检查纪律 v4 [C16]。每一项写明观测值与期望值 [N01]。

- **A 原生代码之外的两个包。** 标签进程实际加载的 MetaDrive 与 ScenarioNet 不在六样身份里 [C17][C18]。性质：这两棵树里的文件自登记读取第一次启动（`2026-12-06T00:07:31+08:00`）以来没有被改 [C19]。做法沿用 Q-2 对源码树的那一种：整树摘要与最新改动时间。有文件晚于那一刻：列出名字，停下报我，不自行判断 [N01]。
- **B 评估集场景文件。** 扫描对每个文件核摘要，不符就停，那时访问已用 [C20]。性质：登记放行件里 5,867 个定位指向的文件，自登记读取第一次启动以来没有被改 [C19][C21]。做法限定：对这 5,867 个路径各取一次文件状态（大小、改动时间），**不打开文件，不列目录**；在预检用过的同一种钩子下跑，拦下次数是 0 [C22]。个数不是 5,867，或有文件晚于那一刻：停下报我。另用一个刚新建的文件验证这段判断能报出它 [N01]。
- **C 签字记录与放行生成脚本。** 把签字记录按原字节放到 241，路径在你的写入范围内自定；在 241 上求它的摘要，与上表最后一行逐位相同才往下 [C12]。用 `fill_ruling_sha.py` 填出放行生成脚本，它的摘要与上表倒数第二行逐位相同才往下 [C14]。两处任一不同：停下报我 [N01]。
- **D 交回一页**：A、B、C 的结果，签字记录在 241 的路径 [N01]。

## 3 等我放行之后才做，次序固定

1. **预读三个门的量**（只读）：GPU0 空闲显存、`/mnt/evo` 可用、可用内存，门是 8,192 MiB、70,000,000,000 字节、25,165,824 kB [C23]。任一项不够：不写开始行，报我 [N01]。
2. **PC：** `shared_log.py start`，再 `readback` [C13]。总日志是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` [N01]。只经这份脚本读写它，不打开、不打印它的其他内容；不带标题参数 [N01]。脚本说不写：停下报我 [C24]。
3. **241：** 运行填好的放行生成脚本，五个参数是：签字记录在 241 的路径；读回的开始行摘要；正式配置摘要 [C25]；登记放行件的路径 `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json` 与它的摘要 [C26]。再用 `verify_release.py` 核一遍 [C08]。任一步拒绝：照第 5 步写结束行，报我 [N01]。
4. **241：** `call_formal.sh` 加三个参数：放行文件路径、放行文件摘要、开始行摘要 [C03]。只运行这一次 [N01]。
5. **退出码怎么处理** [C27][C28]：
   - 0：已起来并读回。之后只读采证目录与事件日志，不给任何进程发信号 [N01]。
   - 3：没有启动。在 PC 用 `shared_log.py end` 的“未启动”一式写结束行，报我。**不再起第二次**：再起要新的开始行与新的放行文件，也就要我新的批准 [C29]。
   - 4：情况不明。只读地看现状，报我，不再拉起 [C28]。
6. **标签进程退出后：** 把 `POST_EXIT.json` 与采证目录取回 PC，用 `shared_log.py end` 写结束行 [C13]。退出报告缺失时可用同一程序补一次，它只新建不覆盖 [C05]。
7. **卡住不动**（事件日志长时间没有新的一条）：不结束它，不发信号，报我，由负责人定 [C11]。
8. **访问记录一旦写下**，任何失败都不重启、不重读、不换目录，只报告 [C11]。

交付：两行总日志的摘要、放行文件与它的摘要、采证目录、退出报告、两份结果文件的摘要 [N01]。结果文件怎么取回、逐窗表留在 241，照交付 CL1020-29 的规定 [C30]。

## 4 不要你做的

改这七个文件的任何字节；再演练；测内存峰值；换运行目录；在我放行之前写开始行 [N01]。

## 5 我知道的残余（已写进走查表第 5 节）

- 评估集文件本身只有正式运行会读；B 是间接的 [C09]。
- 总日志脚本没有在真日志上试过，失败的方向是不写 [C24]。
- tmux 服务端若在运行中消失，接标准错误的 tee 可能退出；请不要动这个会话与 tmux 服务端 [C09]。
- 标签进程的内存峰值没有测过；起跑时的可用内存由门与采证记下 [C15]。

## 6 访问块

本件为这一次正式运行解除此前对 `/mnt/evo/thsxw/womd_eval/formal_v1/converted` 的禁止，范围是：由 `call_formal.sh` 启动的标签进程按正式配置去读 [C31]；以及 B 项对 5,867 个路径取文件状态。别的程序、别的方式仍然不许 [N01]。

```access
READ   | pc  | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher
READ   | pc  | T5\cl1146_signature_multiobj_womd_sign_sheet_r2
READ   | pc  | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135
READ   | pc  | T5\cl1005_multi_object_autobot_dev
WRITE  | pc  | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\*
WRITE  | pc  | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
READ   | pc  | T5\cl436_womd_reader_implementation
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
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
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1142_CL1145_PREFLIGHT_R3_AND_LAUNCHER.md | 183b05cafd86245cc529c5b8f29a7a1572f3d3456c1724254a232cdac4bfebd8
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\call_formal.sh | dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67
C04 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81
C05 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_evidence.py | 046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
C06 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\make_release.py | 310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75
C07 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\fill_ruling_sha.py | 184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7
C08 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\verify_release.py | ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef
C09 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\WALK_CL1158_MULTIOBJ_WOMD_r2.md | 5bd4ad4e08af23ba80dc27e842dc6d639b41e9ef1145dfbda914cecd39926ffe
C10 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
C11 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C12 | sha | T5\cl1146_signature_multiobj_womd_sign_sheet_r2\SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md | 85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af
C13 | exec | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c
C14 | exec | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\make_release_filled_85f3acd5.py | eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721
C15 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\EVIDENCE_CL1158_MULTIOBJ_WOMD_r2.md | c7156fa881f025d8e72f84899daf6c02b22711bb2ee4db5df509b4da224659ec
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 12 | contains "/home/thsxw/cl133/src/MetaDrive/metadrive/__init__.py"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\records\PREFLIGHT_SHOWN.txt | 16 | contains "/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet/__init__.py"
C19 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 1 | contains "first start 2026-12-06T00:07:31+08:00"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 291 | contains "if sha256_bytes(raw) != loc['sha256']:"
C21 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched_s02\chain.log | 30 | contains "RELEASE ACCEPTED, locators 5867"
C22 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage\preflight_b_r3.py | 52 | contains "if event in ('open', 'os.listdir', 'os.scandir')"
C23 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 9 | contains "MIN_FREE_MIB=8192"
C24 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\shared_log.py | 37 | contains "the last line of the log has no line end"
C25 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C26 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\fetched\q\q2.log | 14 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588"
C27 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 4 | contains "0 started and read back; 3 not started; 4 started or unclear, look first and do not start again"
C28 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 105 | contains "NOT CONFIRMED: do not start again, look first"
C29 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\make_release.py | 51 | contains "if os.path.lexists(OUT) or os.path.lexists(OUT + '.sha256'):"
C30 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C31 | line | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 69 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/converted"
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
