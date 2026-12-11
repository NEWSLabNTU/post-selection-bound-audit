# CL739 r2 补充 11：最终部署包与正式冻结记录（未签）

级别 2 - 写错的代价是冻结一个与审过的 r5 不同的包，或包内绑定的 07 与负责人将签的字节不一致，真实读取时解锁核对失败或读数记错摘要；恢复途径是本补充只用合成收益，之后还有 GPT 一侧终审、走查与证据 r2、负责人签字，都在任何真实读取之前。
Action: run [r5 包 C02]
写于 2026-11-30 01:08，审查方。skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C04]，照附。收件：交付了 `DELIVERY_SUPP10_CL739.md` [C03] 的 Claude Code 会话（CL739 执行方）。负责人发出本文件即批准第 2 节第 2 条在 241 上运行。写入：本机 `T5\cl739_v1_3_and_stage0_dispatch\` 下新建 `v1_3_final\`、新包与新记录；241 上演练目录下新建子目录。

## 0 次序与依据

- 负责人 2026-11-30 01:05 定的次序：先出最终部署包（只改时限注释，附语法树相等证明；冻结记录改正式标题与取代说明）；GPT 一侧的差异确认直接对 r3 → 最终部署包加定稿后的冻结记录，不先确认 r5；然后走查与证据 r2；签 07 之前查签字情况。
- 最终包要换入冻结版 07 的确切字节（冻结记录 r5 定稿稿 [C05] 的“真实运行的前提”一节）。07 还没签，审查方据草稿 v0.17 生成了冻结候选 v1.0 [C06]：正文与 v0.17 逐字节相同，只改标题、写于行开头、“状态”一行并在引证末尾加一行。负责人将签的就是这份字节；GPT 一侧终审也审它。
- 若终审或签字前 07 还要改：改的只有包内这一份副本，第 2 节第 2 条里与它有关的检查（P31 与恒等组读数的比较）在新包上重跑一次，其余照本补充。

## 1 要满足的性质（写法由你定）

1. **最终包与 r5 包 [C02] 相比，改动的文件只有两个。**
   - `cl162/run_planted.py`：只改时限注释那一行 [C07]，行数不变（冻结记录里 `run_planted.py:NN` 形式的行号因此仍然成立）；注释里的依据改成第 3 节实测时长与倍数，数由脚本从 `records/s3_durations_run1.out` [C08] 读出，不手抄。语法树相等：新旧两份文件的 `ast.dump` 相同，由保存下来的脚本判定并打印。
   - `inputs/addendum07_bound.md`：换成 07 冻结候选 [C06] 的确切字节，摘要等于它。
   - 其余文件（含被 fix1 取代、留在树里不运行的测试）逐字节同 r5。
   - 必须失败的情形：在 `run_planted.py` 里改一个记号（不在注释里），语法树检查判不同；包内 07 副本改一个字节，摘要检查判不同；任何第三个文件有差异，范围检查判不合。
2. **最终包在 241 上照真实链的启动方式跑一遍，行为与 r5 相同，07 摘要换成冻结候选的。**
   - 测试：补充 09 r3 交付在 241 第二次运行时跑的 30 项 [C09]，全部在最终包上重跑。
   - 两项策略在 `syn_noise` 上的恒等组各一次：05 输出与 r2 逐字节相同（含 `DONE.json`）；读数与 r5 第二次运行 `s09_r5b_*` 相比，不同之处只有 `addendum07_sha256`，其值等于 07 冻结候选的摘要（合成表上读数记的是包内副本的摘要 [C12]）。
   - P34 对 r4 比读数，这次会多出 `addendum07_sha256` 一处不同，这是换入 07 的结果。修订的检查存新文件，只豁免这一项，并在首次运行前记下摘要；旧文件不改、照旧保留。
   - 必须失败的情形：读数里任何别的字段不同；`addendum07_sha256` 仍是测试值 ece1c6bb…。
3. **正式冻结记录 `FREEZE_RECORD_v1_3.md`（新文件，未签）由定稿稿 [C05] 改出，改动只落在下面几处，其余逐字节相同。**
   - 首行标题：写明 v1.3 冻结记录、定稿待签，不再写“候选 r5”。
   - 开头的取代说明：取代候选 r5 [C10] 与定稿稿 [C05]；写最终包的文件名、摘要、文件数，与 r5 的差异只有上面两个文件；写包内 07 副本即冻结候选 [C06] 的摘要；写状态：负责人签字与外部时间戳推送之前不是冻结版。r5 及更早版本的原文照旧保留在下面。
   - 第 6 条后的勘误行：最后一句改成“已在最终部署包里改正”，并给出语法树相等的证明文件。
   - 当前事实写在新的取代说明里：包内副本是 07 冻结候选，解锁的 `addendum07_sha256` 要等于它的摘要；下面各版原文里“仍是测试值”[C11]、“冻结时把该文件换成冻结版 07”一类句子不改，由这条说明取代。
   - 必须失败的情形：上述范围之外改了一个字符，范围检查判不合。

## 2 你要做的

1. 第 0 步：核本补充与 [C01]–[C10] 的摘要、本补充旁的原名回执以 `RESULT: PASS` 结尾且记的是收到的字节；不符就停下。
2. 本机建 `v1_3_final\`、打包、跑第 1 节第 1 条的检查；然后照第 1 节第 2 条在 241 上跑（新子目录，部署前只读核 241 上 `code_r2`、`code_r5b` 与 `runs/s09_r5b_*`、`runs/s07_r2_*` 都在）。
3. 写第 1 节第 3 条的冻结记录并跑范围检查。

## 3 停下报告的情形

- 需要改 `run_planted.py` 注释以外的任何字节，或改驱动、读数模块、读数比较脚本、任何判据、读数或登记计数。
- 任何一步会打开真实收益或标签表。
- 检查第二次不过：不为通过而改检查，存原始输出，停下。

## 4 交付

`v1_3_final\` 代码、最终包与逐文件摘要、与 r5 的差异清单与语法树相等的原始输出；验收计划及首次运行前记下的摘要；241 的测试与比较原始输出；`FREEZE_RECORD_v1_3.md` 与它对定稿稿的 diff；会话扫描。然后停下。

```claims
C01 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C02 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP10_CL739.md | fff84489e71dad283cf7e8b744a92e7f529dadcada234757ba1d35c877b7d81b
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_FINAL_DRAFT.md | 96ff3a33811bedb0e547689cb0dd893becc0d7452160c23676280bedb0789cd9
C06 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "S07_TIMEOUT_S = 3600      # basis:"
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_run1.out | 9837efdf4698155133b76ab6154a5aa024e6fdf0d1b6c35338483bcf904dbe94
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\tests_supp09b.log | ded631c78da77e9735da0bc7b5bf5e4eab816f876d066ddc88d716ccad12c5f9
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r5.md | 421999024f5cc4df520d26bc3d50fb70ef1ab6257f4e706308e8da9fe81a5c1a
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_FINAL_DRAFT.md | 10 | contains "仍是测试值"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 117 | contains "sha256_file(ADDENDUM07_BOUND)"
```
