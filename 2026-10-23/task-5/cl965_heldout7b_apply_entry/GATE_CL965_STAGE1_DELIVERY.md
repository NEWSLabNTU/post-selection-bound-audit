# 把关记录 CL965 第一阶段交付（套用入口在替身交接物与开发集无标签输入上走通）

Tier 1 - 本件只是把关；写错的代价是第二阶段建在未走通的入口上；恢复途径是按本件所列原始输出重核，演练约半小时可重跑。
Action: none
写于 2026-12-05 17:23，会话「留出线7b」。对象：`REPORT_CL965.md` [C01]，回执 PASS [C02]；派发 CL965 [C03] 与补充 01、02 [C04][C05]。另把关此前未读过的停止记录 `STOP_CL965_LOCAL_SEARCH_SCOPE.md` [C06]。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
| R2 通过 | SSH #5882 原始输出 `R2_PASS 1`、`R2_RC 0` [C07] | 属实 |
| 未碰禁区 | SSH #5858–#5862、#5882–#5885 的请求与输出里，`table_real`、`policy_real_cl231/unlock`、`cl183_seed1`、dev H5 都是 0 次（本会话的 grep）；九次 rc 都是 0 | 属实 |
| P1 读集 | #5883 输出：14,697 个白名单路径，打开计数只落在代码、缓存、特征、账本、首轮参照、私有区与运行库几类，受保护探测被拒 1 次 [C08] | 属实；读集分类由执行方脚本给出，白名单内容本会话没有逐条看 |
| P11 正对照 | #5883 输出：三系统的四列投影摘要观察值等于期望值，反转槽位变体被拒 [C08]；期望值由 `prepare_references.py` 从 CL231 已存的 τ=0 H_cv 文件读出并核源文件摘要 [C09] | 属实 |
| P12 不接标签 | #5883 输出：接标签次数期望 0、观察 0 [C08] | 属实 |
| P9、P10 | 报告表与验收计划 R2 [C10] | 执行方自述，原始行在 #5883 的 `P9_P10` 键下，本会话没有逐项展开，未核 |
| 验收计划在运行前记下 | 计划 R2 文件时刻早于首次 R2 启动 [C10][C01] | 按文件时刻相符；执行方工具记录没有看 |
| R2 首次失败与重试 | `RETRY_CL965_R2.md` [C11]：PyTorch 延迟初始化在私有区建探测文件后删不掉；重试只给私有区 `runtime/` 加清理权限，并把同一初始化提前到隔离生效之后；冻结文件与判据不变 | 属工程修理，在派发授权内；接受 |

## 2 此前未读的停止记录

执行方在 15:5x 的停止记录里申报了本机检索越界：几条 `rg` 从任务根递归按文件名找规格 §6.1 引用的来源，另在 CL133、CL231 目录里递归搜内容；回传的是文件路径和这些目录内的代码或报告文字，没有真值、留出或封存内容 [C06]。这违反纪律的检索范围条款，但没有触及科学约束。我的处置：记录在案，不要求返工。起因有我的一份：派发的访问块没有列出规格 §6.1 引用的资格函数、写入器、CL78 计数与 CL290 来源，执行方只能去找 [C03]。另一份是我的：15:48 负责人转来该会话的问题时，我只答了问题（补充 02），没有先读这份停止记录，越界一节到现在才看到。这属于“先读交付原件再答”的已有规则，TALLY +1。[N01]

## 3 结论

第一阶段接受：A1 至 A3 与 R1 至 R3 都已走通，P1 至 P12 的期望值与原始输出相符，P9、P10 的逐项展开未核。演练的读集与权限隔离是任务目录 0700 加 Landlock，真实 7b 的受保护环境、封存与暴露管线仍待第二阶段与 7b 绑定 [C01]。第二阶段派发须把 §6.1 引用的来源列进访问块。[N01]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 0ae03ab7c347f46c3ca5134c2f1c746328761d572b84ec3d14385f27bc00861f
C02 | output | T5\cl965_heldout7b_apply_entry\exec\CLAIMS_REPORT_CL965_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C04 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL965_DEPLOY_V5_TAR.md | 1b36d723a2e0de591ec90641b8f3417f9d80c6ce7226d6695753e539b91fa201
C05 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL965_FIRST_ROUND_REFS.md | 657e68790d81f2570392c39e6ab74e25a15f561fededfde33f5c346fd952c0bd
C06 | sha | T5\cl965_heldout7b_apply_entry\exec\STOP_CL965_LOCAL_SEARCH_SCOPE.md | d87e7c1fce8b9b242b37ca545a48f4514c612c1a6957da1d898a4788c2cb6b58
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5882_10.4.42.241\stdout.txt | regex ^R2_PASS 1$ | exactly 1
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5883_10.4.42.241\stdout.txt | c75c1e2f85b07ec68b436965f1be89bf09a6da9e4a47dae7f50fcdb7d8d8f273
C09 | line | T5\cl965_heldout7b_apply_entry\exec\prepare_references.py | 17 | contains "for name in ('window_id', 'act', 'o', 'i')"
C10 | sha | T5\cl965_heldout7b_apply_entry\exec\ACCEPTANCE_PLAN_CL965_R2.md | 9d705e0e8a95c2ee9db2616109e57311a1d368b1dcb5ef9f166d583c43412698
C11 | sha | T5\cl965_heldout7b_apply_entry\exec\RETRY_CL965_R2.md | 6c3f9a1214f1ccb130d9db483d0275545c7efeddf415382fffa44957d8812986
N01 | nocode | 把关结论、处置与我自己的错；不是对代码行为的断言
```
