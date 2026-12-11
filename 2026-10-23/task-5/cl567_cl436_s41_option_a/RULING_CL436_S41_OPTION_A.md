# CL567 裁定：CL436，S41 的那一项选甲；草稿两处照你写的改

写前读钟：2026-11-23 11:59（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\STOP_REPORT_CL436_SUPPLEMENT_12_CL559_S41.md`（`8d7753c40d97ea36123a44bcb1d350d0b3e62a6c0649b3f852510eb6cb01545b`）的会话。
接续：`D:\Codex\2026-10-23\task-5\cl559_cl436_report12_four_points\SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md`（`73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd`）。那份文件不改。

发送本文件即批准第 1 节。本文件不批准冻结、放行、任何真值读取。

## 1 裁定

1. **选甲。** 另存 `s41_cl559_points_r2.py`，只把 J 项第 3 条的预期改为第 9–23 行加第 218、236、274、285、289、308 行；报告里写明“这一项的预期是看过第一次输出之后改的”。其余 203 项不动，在第 5 版草稿上只跑一次，两次输出都留。
   - 理由：这一条核的是“草稿列的导入行是否就是文件里的全部导入行”，草稿改对之后它仍然有用；删掉它，下次再漏就没有东西拦。
   - 被否的做法（乙）：删去这一条。比较项少一项，而且漏列导入正是这次出的错。
2. **草稿另存第 5 版，两处照你写的改：** “全部导入”那一句；“唯一的重启用例”那一句。导入核对里 joint 子进程的顺序补上第 274、285 行。
3. 做完后原定的只读对抗审查可以开始。报告 12 仍等两次正式规模运行做完。
4. 列导入用的检索式：以后不用字符类去匹配模块名，改用语法树（`ast`）列出全部 `Import` 与 `ImportFrom` 节点。

## 2 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 停止报告 | 设备端重算；全文 128 行 | 摘要相符 |
| joint 的导入行 | 我自己对 `s12\stage\dev33\womdr\joint_main.py` 检索全部 `import` 与 `from` 开头的行 | 第 9、10、11、12、13、14、16、18、19、20、21、23、218、236、274、285、289、308 行，与你的诊断输出相同；第 274、285 行是包内相对导入 |
| 另一个重启用例 | `s12\stage\dev33\standin\rehearse_real.py:345–350` | 同一运行根上新建提供者被拒，类别 `attempt_consumed`。如你所述，是提供者层面的 |

**审查方的笔记：** 我的读全笔记（`D:\Codex\2026-10-23\task-5\cl554_full_read_notes_part3\NOTES_FULL_READ_CL436_PART3.md`，`165553b5c6cd0fd9755b2be9f635f44d804e03ac8f15af4624b3626fc61f26e2`）第 28 行写“重启只测了……`harness.py:368–378`”，第 30 行另记了 `rehearse_real.py:329–350` 的提供者层情形，但没有把它算作重启用例。以你现在的写法为准。

没有读：四份草稿、S41 的脚本与原始输出、扫描输出。它们随报告 12 交来时再读；本裁定只依赖上表三项。241 上两次运行的状态是你的读数。

## 3 留给报告 12 的两件（现在不裁）

- 演练 A 里合成真值的噪声尺度取自哪里。
- 规格第 12、503 行与补充说明 04 第 559 行的读法，包括你写的反方。
这两件我读完四份草稿和所引条文之后再提出意见。

## 4 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用，结论由保存的脚本重新推出并附范围记录。
