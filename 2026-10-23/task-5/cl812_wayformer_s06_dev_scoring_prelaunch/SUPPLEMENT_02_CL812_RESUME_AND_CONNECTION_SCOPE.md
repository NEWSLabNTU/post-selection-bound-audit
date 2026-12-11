# CL812 补充 02：检索越界后的处置、两台服务器的包装器与远端检索范围

Tier 1 - 写错的代价是执行方再越界检索其他会话的记录，或连错主机、在错的远端目录里找分片；恢复途径是本补充把检索范围、包装器和远端目录写死，越界即停。本补充不涉及任何标签读取。
Action: run [cl131_post_seed2_tools/phase_b/ssh_log.py]
写于 2026-11-30 23:39，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `STOP_CL812_S01_SEARCH_SCOPE.md` 的执行会话 [C02]。

## 0 处置

1. **越界检索已核对，可从第 1 步恢复。** 我读了越界那两次调用的原始输出 [C03]：
   - 一行是 CL665 只读核对的工程状态；
   - 一行是 CL286 合成演练日志的审计摘要（守卫计数、未关闭项）。
   两行都没有任何开发集或保留集的结果，也没有能影响 Wayformer 打分分析的信息。不作数据处置，也不重做已完成的步骤。
2. **原因在我。** 派发 r2 第 0 步第 4 条只写了“241 与 142 的连接方式”，没有写包装器在哪。对一个新会话，这等于让它自己去找。下面补上。
3. **今后：** 本任务的检索只在第 1 节列出的本机目录内进行。不得检索用户主目录、`.codex` 或任何会话记忆、其他会话的记录目录。需要范围外的东西，停下来问 [N01]。

## 1 连接与检索范围

**包装器：**
- 241 用 `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C04]，它只接受 241 与 243 [C05]。本任务只连 241。CL788 的 241 构建就是经它完成的 [C06]。
- 142 用 `T5\cl471_wayformer_training\remote\ssh142.py` [C07]，它只接受 142 [C08]。
- 两个包装器各自记日志，不改动包装器本身。

**本机可检索的范围：**
- `T5\cl812_wayformer_s06_dev_scoring_prelaunch`
- `T5\cl788_wayformer_ledger_stage_b`
- `T5\cl471_wayformer_training\cl787_stage_a`
- `T5\cl471_wayformer_training\remote\ssh142_log`
- `T5\cl131_post_seed2_tools\phase_b\ssh_log`
- 派发 r2 第 0 步第 3 条点名的文件

**四窗配对分片：**
- **142 上的远端范围：** 只在 `/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4/` 之下只读列目录、算摘要。CL788 的 142 日志第 181 号显示，四窗演练的证书回执写在该目录的 `rehearsal/` 下 [C09]。
- **身份确认：** 正式与证书两份 INDEX 的摘要须分别等于装批回执记录的两个值 [C10][C11]。
- 找不到，或摘要不符，就停下来报告，不在别处搜。
- 复制到 241 时照派发 r2 第 2 节第 11 条记录护栏读数。

**241 上：**
- 为本任务新建一个目录，作一次性根目录与账本副本的存放处，路径报给我。
- 不建在开发 H5 所在目录之下，也不碰 H5。

## 2 其余不变

派发 r2 与补充 01 的约束、验收、停止条件不变。从第 1 步只读核对继续。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\STOP_CL812_S01_SEARCH_SCOPE.md | 1b708cb07a500794938536de4c4c0ea7acc9a2f9a52cac74bd3565fb5d06c86d
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S01_BOUNDARY_RAW_r2.txt | 623879101c102cfbba738ce61a5d072e412a0a6eede7837f8939029cc78567e9
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 9 | contains "HOSTS = {'10.4.42.241', '10.4.42.243'}"
C06 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPPLEMENT_05_20261130.md | 68 | contains "cl131_post_seed2_tools/phase_b/ssh_log/3346_10.4.42.241/stdout.txt"
C07 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C08 | line | T5\cl471_wayformer_training\remote\ssh142.py | 9 | contains "HOSTS = {'10.2.15.142'}"
C09 | output | T5\cl471_wayformer_training\remote\ssh142_log\0181_10.2.15.142\stdout.txt | regex rehearsal01_20261130_r4/rehearsal/certificate\.r5\.gpu\.json | exactly 1
C10 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\packing_receipt.json | regex "formal_sha256":"b2fe50015f1cbdbb0fb3beb1d3188bd3d4478476f2b307399dca508d49b34ebb" | exactly 1
C11 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\packing_receipt.json | regex "certificate_sha256":"5a2ef077902182696c7946da886d517f9cc0b94ccb06085c98b6e276a415d749" | exactly 1
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 对执行方检索范围的要求，不是对现有代码行为的断言
```
