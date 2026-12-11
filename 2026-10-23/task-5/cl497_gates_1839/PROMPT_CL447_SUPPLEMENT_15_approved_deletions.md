# CL447 补充 15：两份删除脚本已审，按顺序执行

写于 2026-11-22 18:46（UTC+08:00）。接收方：交付 `cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_14.md` 的会话（CL447）。

**用户发出本派发，即确认下面两次永久删除。**

不使用任何工作流 skill，不使用子代理，不做多代理编排。审查方记录：`cl497_gates_1839\GATE_1839_CL447S14_CL436S10STOP_CL471RESUME.md` 第 B 节。

## 裁定

1. 补充 14 接受，A1 的改法接受。
2. 第 11 条不适用于这次构建：构建可以在同一台机器上原样重做，不是一次性步骤。不算偏离，构建脚本不补审。发布记录如实写"构建脚本由执行方冻结、排练并自比"，不写"经审查方审定"。

## 删除（第 11 条：只运行下面两份审过 SHA 的脚本）

- `remote\s14_REVIEW_remove_rehearsal.sh`：`55ed0d9b504377a53e194342cb3dc83f9b9abbda0a7f1183a83e63d0fbb70352`
- `remote\s14_REVIEW_remove_probe.sh`：`49f7fd038bf378779cc4997ad3aba39792fc1520fc989b4b60849abfae375e04`

步骤：

1. **另存一份包装器副本**（新文件名，不改 `ssh_log.py`）。在 `ALLOWED_RM` 里只加两个字面路径：`/mnt/evo/thsxw/cl447_s14_rehearsal`、`/mnt/evo/thsxw/cl447_s13`，其余一字不改。报告新副本的 SHA，以及它对原版的 diff。diff 里出现其他任何改动就停。
2. 发送前，用脚本重算两份删除脚本的 SHA；与上面不符就停。
3. **先删排练目录。** 脚本的任何一道检查报 STOP，就停下报告，不改脚本、不换路径、不换删除方式。
4. 排练目录的删除确认为 `ABSENT`、`removal_status=0` 之后，再删 `cl447_s13`。遇 STOP 同样停下。
5. 新建删除记录 `REPORT_CL447_SUPPLEMENT_15_DELETIONS.md`：两次的原始输出、删前删后的清单与 `df`、包装器副本的 SHA，以及破坏性命令扫描。

`/mnt/evo` 里另外约 25 GB 的下降不是本任务写的，不追查；删完报一次 `df`。

核对纪律 v2 照常适用（`cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`，`56103a64…`）。
