# 验收结果：MTR 留出接标签，第三版（cc0101，带四条配对臂）

只有合成世界和替身标签的结果，没有任何真实读数。合成世界的 POLICY 是随机动作，不代表任何结果。

- 代码：`SHA256SUMS` 摘要 `d1da1b7652e17deee68a4dbe73f030c8e740e2466aff3d61e80de42c0729e10d`。`s5.py` 与原岗那份逐字节相同（`ace72d42…`）。
- 计划：`ACCEPTANCE_PLAN_r3.md`，摘要 `ccdca335…`，2027-01-01 19:29:52 记下，早于第三版代码第一次运行。
- 性质 1–10 在第三版上全部重跑，运行时都带 POLICY；性质 11–14 是新增的。

**还没有的：带真实 POLICY 的真账演练。** 性质 11、13、14 的真账部分要等补充 04 的原岗交出 POLICY 和摘要，再等第二版那次真账演练结束，另写新文件补报。真账上的续跑（性质 3）也改在第三版上做，不再用第二版做，因为正式要用的是第三版。

测试脚本改过一处：性质 13 的脚本第一次运行时，在写结果文件那一步出错（一个判断的结果不能写成 JSON）。改了数据类型，没有改比较，整份重跑。下表用重跑的结果，说明在 `ACCEPTANCE_PLAN_r3_ADDENDUM.md`（19:35:34 记下）。

共 117 条，过 117 条。标 must-fail 的是必须失败的情形，“过”表示它按预期被拦下或被报出。

| 性质 | 情形 | 期望 | 实际 | 判定 |
|---|---|---|---|---|
| 1 同一条路径 | exit real/rehearsal | `[0, 0]` | `[0, 0]` | 过 |
| 1 同一条路径 | lines executed > 300 | `true` | `true` | 过 |
| 1 同一条路径 | functions whose executed lines differ, outside check_paths | `[]` | `[]` | 过 |
| 1 同一条路径 | both modes load the policy through the same function | `[true, true]` | `[true, true]` | 过 |
| 1 同一条路径 | real-mode outputs = baseline except the recorded mode | `["supplement/INDEX.json"]` | `["supplement/INDEX.json"]` | 过 |
| 1 同一条路径 | must-fail: mode-dependent branch is reported | `true` | `true` | 过 |
| 2 正式分数先封 | exit | `4` | `4` | 过 |
| 2 正式分数先封 | SCORES_FORMAL.json same as uninterrupted | `true` | `true` | 过 |
| 2 正式分数先封 | RESULTS_FORMAL.json same as uninterrupted | `true` | `true` | 过 |
| 2 正式分数先封 | failure class and stage | `["run", "FileNotFoundError"]` | `["run", "FileNotFoundError"]` | 过 |
| 2 正式分数先封 | SCORES.json not written | `false` | `false` | 过 |
| 2 正式分数先封 | must-fail: current version leaves no sealed score | `[3, false, false]` | `[3, false, false]` | 过 |
| 3 续跑 | at the kill: copy sealed, formal scores not, no exit record | `[true, false, false]` | `[true, false, false]` | 过 |
| 3 续跑 | no process left | `[]` | `[]` | 过 |
| 3 续跑 | resume exit | `0` | `0` | 过 |
| 3 续跑 | resumed outputs that differ | `[]` | `[]` | 过 |
| 3 续跑 | resume opened no access record | `false` | `false` | 过 |
| 3 续跑 | resume read no label file | `true` | `true` | 过 |
| 3 续跑 | must-fail: one byte of the copy changed | `[2, "label copy differs from its seal", false]` | `[2, "label copy differs from its seal", false]` | 过 |
| 3 续跑 | must-fail: copy of another read | `[2, "label copy belongs to another read", false]` | `[2, "label copy belongs to another read", false]` | 过 |
| 3 续跑 | must-fail: resumed without the policy of the read | `[2, "label copy belongs to another read", false]` | `[2, "label copy belongs to another read", false]` | 过 |
| 4、5 网络盘和输出位置 | normal config accepted, output on /REDACTED/local_045 | `0` | `0` | 过 |
| 4、5 网络盘和输出位置 | must-fail: certificate ledger on sshfs | `[2, "not on a local disk: ledger certificate 20261007"]` | `[2, "not on a local disk: ledger certificate 20261007"]` | 过 |
| 4、5 网络盘和输出位置 | sshfs case: no access record | `false` | `false` | 过 |
| 4、5 网络盘和输出位置 | must-fail: output on /home, /REDACTED/local_041, link to /home | `[2, 2, 2]` | `[2, 2, 2]` | 过 |
| 4、5 网络盘和输出位置 | nothing created there | `[false, false, false]` | `[false, false, false]` | 过 |
| 4、5 网络盘和输出位置 | reason in the launcher output | `[true, true, true]` | `[true, true, true]` | 过 |
| 6 供体失败和补算 | draws: exit | `4` | `4` | 过 |
| 6 供体失败和补算 | draws: stage, class, message | `["supplement item", "ValueError", "injected at draws"]` | `["supplement item", "ValueError", "injected at draws"]` | 过 |
| 6 供体失败和补算 | draws: registered files intact | `[]` | `[]` | 过 |
| 6 供体失败和补算 | draws: resume exit | `0` | `0` | 过 |
| 6 供体失败和补算 | draws: resumed outputs that differ | `[]` | `[]` | 过 |
| 6 供体失败和补算 | donor_window: exit | `4` | `4` | 过 |
| 6 供体失败和补算 | donor_window: stage, class, message | `["supplement item", "ValueError", "injected at donor_window"]` | `["supplement item", "ValueError", "injected at donor_window"]` | 过 |
| 6 供体失败和补算 | donor_window: registered files intact | `[]` | `[]` | 过 |
| 6 供体失败和补算 | donor_window: resume exit | `0` | `0` | 过 |
| 6 供体失败和补算 | donor_window: resumed outputs that differ | `[]` | `[]` | 过 |
| 6 供体失败和补算 | must-fail: current version hides the same fault behind exit 0 | `[0, false]` | `[0, false]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 A） | labels A exit third/second version | `[0, 0]` | `[0, 0]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 A） | labels A files compared > 28000 | `true` | `true` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 A） | labels A differing files | `[]` | `[]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 A） | labels A also | `[]` | `[]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 A） | labels A must-fail: one byte changed is reported | `["scores/formal_20261007.npz"]` | `["scores/formal_20261007.npz"]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 B） | labels B exit third/second version | `[0, 0]` | `[0, 0]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 B） | labels B files compared > 28000 | `true` | `true` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 B） | labels B differing files | `[]` | `[]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 B） | labels B also | `[]` | `[]` | 过 |
| 7 不带 POLICY 与第二版逐字节相同（标签集 B） | labels B must-fail: one byte changed is reported | `["scores/formal_20261007.npz"]` | `["scores/formal_20261007.npz"]` | 过 |
| 8 登记页四条预测的键 | pol_A: 11 keys, missing or not numeric | `[]` | `[]` | 过 |
| 8 登记页四条预测的键 | must-fail: a key removed | `["2 tables/formal/donor/ratios/H_C/average/ratio missing"]` | `["2 tables/formal/donor/ratios/H_C/average/ratio missing"]` | 过 |
| 8 登记页四条预测的键 | must-fail: a value of the wrong type | `["4 tables/S-N6/average/day/high not a number"]` | `["4 tables/S-N6/average/day/high not a number"]` | 过 |
| 9 失败留记录 | digest: exit, stage, class | `[2, "run", "Refused"]` | `[2, "run", "Refused"]` | 过 |
| 9 失败留记录 | digest: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | read: exit, stage, class | `[3, "run", "Injected"]` | `[3, "run", "Injected"]` | 过 |
| 9 失败留记录 | read: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | main: exit, stage, class | `[3, "killed", "RuntimeError"]` | `[3, "killed", "RuntimeError"]` | 过 |
| 9 失败留记录 | main: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | stats: exit, stage, class | `[4, "run", "Injected"]` | `[4, "run", "Injected"]` | 过 |
| 9 失败留记录 | stats: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | copy: exit, stage, class | `[4, "label copy", "Injected"]` | `[4, "label copy", "Injected"]` | 过 |
| 9 失败留记录 | copy: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | worker: exit, stage, class | `[3, "run", "RuntimeError"]` | `[3, "run", "RuntimeError"]` | 过 |
| 9 失败留记录 | worker: class, message, stage, stderr, exit record all there | `true` | `true` | 过 |
| 9 失败留记录 | main killed: signal and last step recorded | `true` | `true` | 过 |
| 9 失败留记录 | copy failed: numbers still complete | `[]` | `[]` | 过 |
| 9 失败留记录 | the run of the current version that the next line judges did finish | `true` | `true` | 过 |
| 9 失败留记录 | must-fail: current version, donor fault, the three are not there | `false` | `false` | 过 |
| 9 失败留记录 | worker with a task killed | `["a worker process died in slow", null, true]` | `["a worker process died in slow", null, true]` | 过 |
| 9 失败留记录 | stops within 5 s of the kill | `true` | `true` | 过 |
| 9 失败留记录 | idle worker killed while others still work: stops or completes, never hangs | `true` | `true` | 过 |
| 9 失败留记录 | nobody killed | `["ok", true, false]` | `["ok", true, false]` | 过 |
| 10 退出记录分得清 | killed after the read, before the copy: exit, h5_opened, label_copy, opened_without_copy_or_result | `[3, true, false, true]` | `[3, true, false, true]` | 过 |
| 10 退出记录分得清 | killed while the seal was being written: exit, h5_opened, label_copy, opened_without_copy_or_result | `[3, true, false, true]` | `[3, true, false, true]` | 过 |
| 10 退出记录分得清 | release digest wrong: exit, h5_opened, label_copy, opened_without_copy_or_result | `[2, false, false, false]` | `[2, false, false, false]` | 过 |
| 10 退出记录分得清 | exception while reading: exit, h5_opened, label_copy, opened_without_copy_or_result | `[3, true, false, true]` | `[3, true, false, true]` | 过 |
| 10 退出记录分得清 | killed after the copy (t9_main): exit, h5_opened, label_copy, opened_without_copy_or_result | `[3, true, true, false]` | `[3, true, true, false]` | 过 |
| 10 退出记录分得清 | copy failed, run went on (t9_copy): exit, h5_opened, label_copy, opened_without_copy_or_result | `[4, true, false, false]` | `[4, true, false, false]` | 过 |
| 10 退出记录分得清 | complete run (pol_A): exit, h5_opened, label_copy, opened_without_copy_or_result | `[0, true, true, false]` | `[0, true, true, false]` | 过 |
| 10 退出记录分得清 | release error is found before a ledger is read | `["code_checked", "exit"]` | `["code_checked", "exit"]` | 过 |
| 10 退出记录分得清 | must-fail: the first version cannot tell | `null` | `null` | 过 |
| 11 正式入口带四条配对臂 | with POLICY: window files, paired arms not available | `[28902, 0]` | `[28902, 0]` | 过 |
| 11 正式入口带四条配对臂 | must-fail: started without POLICY, paired arms not available | `true` | `true` | 过 |
| 11 正式入口带四条配对臂 | without POLICY: how many | `115608` | `115608` | 过 |
| 11 正式入口带四条配对臂 | must-fail: t11_nokey: exit, reason, H5 opened | `[2, "config does not name a policy", false]` | `[2, "config does not name a policy", false]` | 过 |
| 11 正式入口带四条配对臂 | must-fail: t11_said_none: exit, reason, H5 opened | `[2, "approval does not state policy_sha256", false]` | `[2, "approval does not state policy_sha256", false]` | 过 |
| 12 读标签前核 POLICY | the same world with its own policy is accepted | `0` | `0` | 过 |
| 12 读标签前核 POLICY | must-fail: file changed, digest not: exit, reason, H5 opened, access record | `[2, "input digest mismatch", false, false]` | `[2, "input digest mismatch", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: policy of another package: exit, reason, H5 opened, access record | `[2, "frozen policy binding", false, false]` | `[2, "frozen policy binding", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: policy of another ledger of 20261007: exit, reason, H5 opened, access record | `[2, "formal ledger changed", false, false]` | `[2, "formal ledger changed", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: config with another formal ledger of 20261007: exit, reason, H5 opened, access record | `[2, "formal ledger changed", false, false]` | `[2, "formal ledger changed", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: policy of another s5.py: exit, reason, H5 opened, access record | `[2, "frozen policy binding", false, false]` | `[2, "frozen policy binding", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: approval states another policy digest: exit, reason, H5 opened, access record | `[2, "approval does not state policy_sha256", false, false]` | `[2, "approval does not state policy_sha256", false, false]` | 过 |
| 12 读标签前核 POLICY | must-fail: policy on the network disk: exit, reason, H5 opened, access record | `[2, "not on a local disk: policy", false, false]` | `[2, "not on a local disk: policy", false, false]` | 过 |
| 12 读标签前核 POLICY | order in an accepted run | `true` | `true` | 过 |
| 13 六张表和恒等式 | exit, paired arms not available | `[0, 0]` | `[0, 0]` | 过 |
| 13 六张表和恒等式 | six tables, both packings: places without a finite number | `[]` | `[]` | 过 |
| 13 六张表和恒等式 | windows where F1 = (S-CG(F0)) + F2 - F3 fails, or the stored effects differ from the scalars | `[]` | `[]` | 过 |
| 13 六张表和恒等式 | finite paired scalars | `462432` | `462432` | 过 |
| 13 六张表和恒等式 | Top-1 error of the frozen outputs, independent formula, within 1e-9 mm | `true` | `true` | 过 |
| 13 六张表和恒等式 | must-fail: a run without POLICY has empty places | `72` | `72` | 过 |
| 13 六张表和恒等式 | must-fail: another swap named, old key: exit, reason, H5 opened | `[2, "frozen window and action", false]` | `[2, "frozen window and action", false]` | 过 |
| 13 六张表和恒等式 | must-fail: another swap and its key, old output: exit, reason, H5 opened | `[2, "paired pick is not C-med plus the swap minus S0", false]` | `[2, "paired pick is not C-med plus the swap minus S0", false]` | 过 |
| 13 六张表和恒等式 | must-fail: the action dropped, old output: exit, reason, H5 opened | `[2, "paired arm without an action is not C-med", false]` | `[2, "paired arm without an action is not C-med", false]` | 过 |
| 13 六张表和恒等式 | must-fail: the correction moved by 1 mm: exit, reason, H5 opened | `[2, "paired correction and its shift differ", false]` | `[2, "paired correction and its shift differ", false]` | 过 |
| 13 六张表和恒等式 | must-fail: another swap, key and output all consistent, approval unchanged: exit, reason, H5 opened | `[2, "approval does not state policy_sha256", false]` | `[2, "approval does not state policy_sha256", false]` | 过 |
| 14 原有数值不变（标签集 A） | same set of files | `[]` | `[]` | 过 |
| 14 原有数值不变（标签集 A） | files that are not byte for byte the same, besides window files | `["supplement/INDEX.json"]` | `["supplement/INDEX.json"]` | 过 |
| 14 原有数值不变（标签集 A） | window files: all differ only by the paired arms | `[28902, []]` | `[28902, []]` | 过 |
| 14 原有数值不变（标签集 A） | INDEX.json: equal without the six lines, the file digests and the lists of missing paired arms | `true` | `true` | 过 |
| 14 原有数值不变（标签集 A） | must-fail: an original arm changed by 1e-9 mm is reported | `true` | `true` | 过 |
| 14 原有数值不变（标签集 A） | a paired arm changed is not taken for an original one | `true` | `true` | 过 |
| 14 原有数值不变（标签集 B） | same set of files | `[]` | `[]` | 过 |
| 14 原有数值不变（标签集 B） | files that are not byte for byte the same, besides window files | `["supplement/INDEX.json"]` | `["supplement/INDEX.json"]` | 过 |
| 14 原有数值不变（标签集 B） | window files: all differ only by the paired arms | `[28866, []]` | `[28866, []]` | 过 |
| 14 原有数值不变（标签集 B） | INDEX.json: equal without the six lines, the file digests and the lists of missing paired arms | `true` | `true` | 过 |
| 14 原有数值不变（标签集 B） | must-fail: an original arm changed by 1e-9 mm is reported | `true` | `true` | 过 |
| 14 原有数值不变（标签集 B） | a paired arm changed is not taken for an original one | `true` | `true` | 过 |
