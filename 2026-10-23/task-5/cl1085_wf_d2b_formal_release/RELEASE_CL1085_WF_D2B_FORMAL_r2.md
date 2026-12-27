# 放行 CL1085：Wayformer nuPlan D2-B 正式读取（241，只用 CPU，开发标签表读一次）[C01]

Tier 3 - 判错的代价是开发标签表被打开一次而得不到日表，损失一条访问记录和一轮裁定的时间，不损失数据（这张表没有次数预算）；恢复途径：按第 4 节的尝试规则处置，是否再读由负责人定 [C08]。
Action: truth-read [C03]

写于 2026-12-13 13:08，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代同目录未交付的 RELEASE_CL1085_WF_D2B_FORMAL.md：那一份过门被拒，原因只是一条引用的写法，正文没有变 [N01]。
收件：交付 `REPORT_CL1083_D2B_REVIEW_FOLDINS_r4.md` 的会话（Wayformer nuPlan 线）[C05]。

- **转发即为负责人签字。** 负责人没有转发之前，本件和授权文件都不生效 [N01]。负责人 12:55 转来的是两份回报，那段话本身不是批准 [C07]。
- **放行范围：** D2-B 正式读取一次，访问记录第 91 条已预留 [C14]。只用 CPU，不占卡 [N01]。
- **依据：** F-1 至 F-10 全部回来并核过 [C04][C05]；跨家族审查的两条必改项已落实为 F-9、F-10 和下面的尝试规则 [C02][C11]；走查、证据清单、设计页与走查补页 [C08][C09][C10][C15]。
- **检查纪律 v4** 照旧 [C21]。允许用子代理和工作流，结论要由保存下来的脚本重新推出才能写进交付 [N01]。

## 0 第 0 步

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- 下列理由中，有文件或原始输出与之矛盾的，指出来并停下 [N01]：
  - 241 上包目录 `cl1083_formal_prep_01` 里的 `FORMAL_CONFIG.json` 就是候选配置那份字节 [C06][C22]；
  - 同一份授权不能起第二次 [C23]；
  - 拟合的 13 份产物与原清单一致 [C05]。

## 1 第 1 步：241 只读前提（一次查完，全部满足就接着做，不用回来问）

D2 根指 `/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025` [C19]。

1. D2 根下 `cl1083_formal_prep_01/FORMAL_CONFIG.json` 在，摘要等于候选配置 [C06]。
2. D2 根下 `cl1083_formal_day_01`、`cl1083_formal_day_01_f1`、`cl1083_formal_log_01` 都不存在 [C27]。
3. D2 根下没有以本次授权摘要命名的占用文件 [C16]。
4. 记下负载、可用内存、/home 可用字节 [N01]。
5. 不列、不开正式根的 `labels` 目录；它只由第 3 步的入口去读 [N01]。

## 2 第 2 步：部署

在 D2 根下新建 `cl1085_release_inputs`，把下面四份复制进去，到 241 后逐个核摘要 [N01]：

- 授权 `T5\cl1085_wf_d2b_formal_release\AUTHORITY_CL1085_WF_D2B.json` [C12]；
- 解锁 `T5\cl1085_wf_d2b_formal_release\UNLOCK_CL1085_WF_D2B.json` [C13]，文件名不改；
- 访问快照 `T5\cl1085_wf_d2b_formal_release\ACCESS_SNAPSHOT_CL1085_D2B.bin` [C14]，不要另取 PC 上的原件；
- 启动脚本 `DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh`（就是你交的那份草稿，本件按摘要放行它）[C03]。

入口要求授权、快照、解锁三份都在 D2 根之内，所以放在这里 [C19]。

## 3 第 3 步：起跑（一次）

- 命令：`bash <cl1085_release_inputs>/DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh <授权> <快照> <解锁>`，三个参数是第 2 步那三份在 241 上的完整路径 [C03]。
- 启动脚本会独占创建占用文件并脱离会话，起跑的连接可以断 [C16]。
- 换一条连接读结果：日志目录里的 `exit_code.txt`、`stdout.txt`、`stderr.txt`、`environment.txt`，日表目录里的 `OPEN_BOUNDARY.json`、`DONE` [C18][N01]。
- 用时是估计：合成满规模一次约半分钟到一分钟，依据是 12:33 的合成演练记录 [C28]。起跑两分钟后读一次；没有 `exit_code.txt` 就再等五分钟读一次，仍没有则按第 4 节第 3 条处置 [N01]。

## 4 尝试规则与失败处置（一律不自动重跑）

1. **占用文件建成之前停下**（启动脚本自己的检查不过，没有打印取得占用那一行）：什么都没花。属工程问题，改好路径后原样再起，逐次列出 [C16]。
2. **占用文件已建成，日表目录里没有 `OPEN_BOUNDARY.json`：** 表没有打开 [C18]。这份授权已用掉，同一份授权再起会被拒 [C17]。停下报告。由我另写第二份授权并点名第二个输出目录；负责人这次签字覆盖这第二次，不需要再签 [N01]。
3. **日表目录里有 `OPEN_BOUNDARY.json` 而没有 `DONE`，或进程被杀、状态说不清：** 算读过一次。停下报告，不再起；是否再读由负责人定 [N01]。
4. **`DONE` 已写、只有 F1 不过：** 不再开表，F1 按启动脚本的 f1-only 一支单独续做，属工程问题 [C20]。
5. 容差 1e-9 不改 [N01]。内部检查或比较器不过，照第 3 条处置，原样报告两份检查文件 [N01]。

## 5 交付（交付后停下）

交付写在 `T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\` [N01]：

- 第 1 步读数与部署摘要；启动输出；`environment.txt`、`exit_code.txt` 原文 [N01]；
- `run_record.json`、`internal_check.json`、`compare.json`、日表与点值文件的摘要，F1 结果 [N01]；
- 16 个点值与正式 P7 的比较结论，原样报告，不解释 [N01]；
- 第 91 条的闭合条目**草稿**。草稿由我核后追加，你不要写 PC 上的访问记录 [N01]。

交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

## 6 授权与禁止

- **工程问题自行处理：** 部署、路径、你自己的读回脚本，在本件约束内自己解决，事后记录，次数不限 [N01]。
- **入口、读取器、运行包、配置、授权、解锁、快照、启动脚本一律不改。** 哪个不符就停下 [N01]。
- **禁止** [N01]：
  - 用任何一张卡；
  - 绕开入口直接打开或列出标签表；
  - 读任何真值 H5、确认集或留出集；
  - 第 4 节之外的任何再起；
  - 改动别人的进程；用 sudo；删除任何东西。

## 7 我读了什么

- 全文：两份回报、两份验收计划、SSH 7280 与 7281 的 stdout、启动草稿、占用包装、替身演练脚本、入口、启动脚本、启动链，以及部署脚本里内嵌的两份合成脚本 [C15]。
- 没读：SSH 7278、7279 的 stdout 全文（只核了摘要），拟合来源核对脚本与配置生成脚本的正文，两份原始摘录文件（内容与 7281 重复）[C15]。
- 有两处在 241 上没有字面执行过：这份启动草稿文件本身、启动脚本里正式模式走的那一行。两处都在开表之前，失败不花读取，照第 4 节第 1、2 条处置 [C15]。

```access
READ   | pc  | T5\cl1085_wf_d2b_formal_release
READ   | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01
```

```claims
C01 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md | 42b3bea393fec91956fdb7ff54158aad1c68db42ceaced09c9703562c54413e7
C02 | sha | T5\cl1083_supp_cl1078_d2b_review_foldins\SUPP_CL1083_D2B_REVIEW_FOLDINS.md | 84af4dbaf2bb1697d5d4da30d7a71dc5df9cef316fbfb91e5c2953d507173213
C03 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh | 637e960117bbfad588405b0a231a958c5626209a67db67f0af70817649ff8288
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1078_D2B_FORMAL_PREP_r2.md | 1081d6ef4501817469ccf7c4b098754fa23c45f3d70f061f24ed61d86f299c8a
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1083_D2B_REVIEW_FOLDINS_r4.md | 3d7386670c04857fdc1c35cc2f9bbb61213e52b04b97511503557683347b9958
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\FORMAL_CONFIG_CL1083_CANDIDATE.json | 07c8f1efc6763158d346a9b8f48118c58bc77a23fcbb12f81b0fa8db37d2c594
C07 | sha | T5\cl1085_wf_d2b_formal_release\USER_INSTRUCTION_20261213_1255_D2B_RETURNS.md | 82b77f5bb800f6f6b6e5d22057ad5a0adeee3433087898725f0ebc57afa485e8
C08 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\WALK_WF_D2B_FORMAL_20261213.md | 7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75
C09 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\EVIDENCE_WF_D2B_FORMAL_20261213.md | b72563998a694a6e8f6c1b985cb6beb59bd4e341c5540664a1af84ccfa576fb9
C10 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\DESIGN_WF_D2B_20261213.md | 48dc33b210ec447378ba7a9b8c3510b6c0eeafaa2073ca305ef05cc79b701262
C11 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review\REVIEW_WF_D2B_FORMAL_READ_GPT.md | 6a32d4dc3b016a3f3a65d7374822749b72434f3e37513728f447ed6b203369e8
C12 | sha | T5\cl1085_wf_d2b_formal_release\AUTHORITY_CL1085_WF_D2B.json | 60d158cd76bf5a2d069427c30a12eb7c1f0eb62b21624f311aa910e5cb8750b3
C13 | sha | T5\cl1085_wf_d2b_formal_release\UNLOCK_CL1085_WF_D2B.json | 6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa
C14 | sha | T5\cl1085_wf_d2b_formal_release\ACCESS_SNAPSHOT_CL1085_D2B.bin | 0bafe307a7472d2c5ac0d824af6076de7c4dfbe34089a5fd5a8ac4090cda4848
C15 | sha | T5\cl1085_wf_d2b_formal_release\WALK_ADDENDUM_WF_D2B_FORMAL_20261213.md | a3677b81eb70c9a4f186c52f6549dbf74894aaa2180bdb2d1913ac090be5e84b
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_wf_d2b_claim_once_cl1083.sh | 13 | contains "CL1083_TOKEN_ACQUIRED"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_wf_d2b_claim_once_cl1083.sh | 16 | contains "exit 73"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 157 | contains "OPEN_BOUNDARY.json"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 109 | contains "within(p,OUT,'authority input')"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 9 | contains "d2_f1.py"
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7281_10.4.42.241\stdout.txt | 27 | contains "computed=16 total_keys=17"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7280_10.4.42.241\stdout.txt | 32 | contains "CL1083_F7_DUPLICATE_REFUSED rc=73"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh | 19 | contains "test ! -e"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7281_10.4.42.241\stdout.txt | 66 | contains "done rc=0"
N01 | nocode | 统筹的放行决定、要求、范围与阅读说明
```
