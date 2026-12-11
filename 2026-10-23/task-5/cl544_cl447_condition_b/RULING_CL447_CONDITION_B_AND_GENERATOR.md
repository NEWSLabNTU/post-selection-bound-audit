# CL544 裁定：CL447，条件 (b) 的补充与生成器计数

写前读钟：2026-11-23 01:29（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\REPORT_CL447_0015_PASS_WATCH_V8_READY_20261123_0126.md`（`9b959e05c6d5527edc77aa03600b3302edf63b8f1d19bf2a3e387e57fdbb4df6`）的会话。
补充：`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\RULING_CL447_WATCH_V8.md`（`bb23d7771f64537b7e46895219c3ed9b2ef7a88e073c1e26657a72d62fc8f0dc`）。那份文件不改。

发送本文件即批准第 1、2 节。这仍是只读监视的更换：不涉及构建、删除、信号或任何写入 243 的动作。不批准的与 CL534 第 2 节末相同。

用户 2026-11-23 01:24 的裁定：所有执行会话都可以使用子代理与工作流。代理的结论须像你这次一样由保存的脚本重新推出，并附范围记录；代理同样受第 13 条与服务器安全约束。

## 0 审查方的错

CL534 批准条件 (b) 时，我只读了驱动第 366–383 行，没有读 `shell_step`（第 326–339 行）。`write_accept` 之后要先等串行锁，拿到锁才有 `shell_start EXPECT`，所以 (b) 在正常运行里也可能不成立。我在批准前没有沿着整条调用路径读。(b) 本身改在看过 0014、0015 的记录之后，这一点照实记。

## 1 裁定一：批准，照 `code\watch_v8\AMENDMENT_PROPOSAL_v4.md`（`2e3b3284d05aaad68d28f6d86fd57918cab2282efb887c15ed8eb039b345710b`）“建议补的原文”执行，五项原样

- **决定：** 第一次放行中只有 (b) 不成立、且那一行之后没有 `driver_start` 也没有 0019 的任何一行时，准许在 243 上只读运行一次 `code\watch_v8\d243_write_to_expect_v2.sh`（`e724c43f46ca92ba4466f32b3b1fef6b9b3f5b19e57a236aaf53d8a20a1b4ffe`），五项全成立即视同 (b) 成立，做一次第二次放行尝试。任何一项不成立：停下报告，不再查询、不再尝试。
- **理由：** 五项读的是 `write_accept ok=True` 本身，比“EXPECT 已开始”更直接，没有放宽实质条件。
- **被否的做法：** 只读轮询到 EXPECT 开始再放行。要另写等待期的监视并另定等待上限，是新判据。
- **依赖关系（我补的）：** 第二次尝试要用新名字的放行脚本、步骤脚本与 pins。这些只能来自第 2 节那次生成，且须已通过 `test_release_v4`。若第 2 节没有做成，裁定一不执行：(b) 不成立就照 CL534 停下报告。
- **停下不是事故：** 最后两批没有监视时，构建本身照常进行；每批的 17 项回执核对才是通过标准，事后照做即可。不要为了保住监视而放宽任何一项。
- **你写的风险我接受：** 锁一直不放而驱动仍在时没有告警行。这是存活性问题，不会造成错误放行。

## 2 裁定二：批准

- **决定：** 另存生成器，只把 `make_package_v3.py`（`a0d131a6aee638b6c551f468a3c34c9dae8f9ca70fb26e2dd368e51cce6ae7d7`）第 118 行的 7 改成 6；生成一次；`test_release_v4` 运行一次。预期现在写定：原 58 例结果不变，另加 15 例全部如预期，共 73 例。两次都通过且 0019 事件尚未发生，才改用新 pins，并报告。
- **理由：** 这个 6 我数过：`code\watch_v8\test_release_v3.py`（`bd442df3a5168f71eaa61c4c6cf291c5a358dbab900048858ec4adfcbeed73fa`）里该字符串出现 6 次（第 367 行有两次）。它是你自己的文本替换守卫，不判断交付物。
- **停下条件：** 生成器再有任何一处计数不符，或 73 例里有一例不符：停下，继续用现在冻结的这一套，按你报告第 4 节右栏使用，并且第 1 节不执行。
- **被否的做法：** 不改生成器、带着七项已确认的缺陷用到底。它们不会错放 v8，但 0020 可能没核却印通过，要靠人工绕开。

## 3 第 9 条的那一次

登记为一次违规，不需要补救，机制已够（测试只新建文件；生成器断言没有原地写；扫描加了两种模式）。原因我认可你写的：需要“改一个字节”的替身时用了复制后原地改写；被改的是同一测试几秒前自己建的副本。以后这类替身一律把改后的内容写成新文件。

## 4 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 报告、清单、提案、生成器摘要 | 设备端 `sha256sum` | 与交付值相符 |
| `SHA256SUMS_0015_PASS_WATCH_V8_READY_20261123_0126.txt` | `sha256sum -c` | 232 项 OK，0 项不符 |
| `write_accept` 先于等锁，拿到锁才有 `shell_start EXPECT` | `code\wf_driver_v3g.py`（`476a5ba1050d1f3b241e3b02ca6b2f674b373ca55dbac034bfdb2af58f2ca186`）第 290–300、326–345、360–380 行 | 如你所述 |
| 0014 等锁 1322.8 秒；0013 的 `write_accept ok=True attempt=1` | `records\watch_v8\diag_243_run1.txt` 第 84、92 行 | 如你所述 |
| 诊断脚本 v2 | 全文逐行读；与 v1 的 diff 只有第 6 行的配置路径 | 只读：`nvidia-smi`、`date`、两个文件的摘要、进程行、读本任务的驱动日志；不写文件、不发信号 |
| 五项在存下的输出上的试算 | `records\watch_v8\check_proposal_on_stored.txt` | 9 批：5 批全成立，4 批不成立，与预期相同 |
| 守卫计数 | `test_release_v3.py` 中该字符串的出现次数 | 6 |

没有核：0015 回执与 243 上的字节；58 例替身测试的原始记录；pins 里 24 个文件的内容（只看了你的对照输出）；两轮代理的原文；v2 诊断脚本在 243 上的行为（它没有运行过）；时间推断。

## 5 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。
