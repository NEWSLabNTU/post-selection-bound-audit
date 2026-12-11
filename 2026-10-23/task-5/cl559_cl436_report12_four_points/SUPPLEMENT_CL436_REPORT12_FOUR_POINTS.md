# CL559 补充：CL436 报告 12 另带四点材料

写前读钟：2026-11-23 09:38（UTC+08:00）。
收件：正在按 `D:\Codex\2026-10-23\task-5\cl549_cl436_s35_r2\RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md`（`d149216eaf14b2260ef3a031c3b3dbe29697e25db20268d654c7fad2dc390951`）写报告 12 的会话（上一次交付 `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\STOP_REPORT_CL436_SUPPLEMENT_12_S35.md`，`0f6d1ed1c785d48ddb822f25fdb79e527912f58a1d5d64492180a46a3fd92829`）。

本文件不批准任何新运行、改代码、冻结或启动；它只给 cl549 的 A–F 六项加四点要写进去的内容。不要求为它另跑任何东西；与已在跑的两次正式规模运行无关。dev33 不动。

依据是我自己的阅读记录，行号都在里面：`D:\Codex\2026-10-23\task-5\cl553_full_read_notes_part2\NOTES_FULL_READ_CL436_PART2.md`（`84c632cc3f4f48789207ecfae3e440adbc7d801342848c377a11cadf268884f6`）、`D:\Codex\2026-10-23\task-5\cl554_full_read_notes_part3\NOTES_FULL_READ_CL436_PART3.md`（`165553b5c6cd0fd9755b2be9f635f44d804e03ac8f15af4624b3626fc61f26e2`）。两份都是审查方的记录，不是规定；其中标“推断”的你可以反驳，反驳请给文件行号。

## 1 四点

1. **C 项（启动脚本）加启动前的导入与绑定检查，种子进程与 joint 进程各一遍。**
   - 事实：十个分析模块在访问之后才第一次导入（`womdr\arms.py:62–70`、`womdr\item12.py:46–48`；`cl298\stand_in.py:13, 25`、`cl298\cl244_run.py:28–29`）；joint 进程里 `womdr\joint_main.py:236` 的 `cl172_analysis` 与 `womdr\readings.py:83` 的 `cl253_core` 是按模块名直接导入，joint 不经过任何改搜索路径的代码，也不核这两个模块的摘要。
   - 请写出：启动脚本怎样在读真值之前，按真实顺序、不带真值把这些导入走一遍，并核对每个模块实际加载的文件路径与摘要；joint 进程怎样做同一件事；PYTHONPATH 由谁设、写在哪个文件里、怎样进放行记录。
2. **C 项再加投影符号（S1）的启动前检查。**
   - 事实：`womdr\projection_sign.py:219–223` 的 `prepare` 在访问前接住 `load_core()` 的失败，种子照常读真值；`womdr\projection_sign_joint.py:121–125` 里一颗可判读种子的 S1 失败就使站点读法为空。登记补充第 190 行与修订 01 r3 第 40 行就是这样规定的，代码没有错。
   - 请写出：启动脚本怎样在读真值之前，用正式环境实际运行一次 `load_core()`（以及 `hooks.py:28–32` 的导入），不过就不启动。这一条不改读取器代码。
3. **A 项（整链演练）的合成真值与内存记录。**
   - 事实：三次读取花掉之后有三处 1e-9 的容差停下（`womdr\wrappers.py:62–63`、`womdr\step1a.py:114–115`、`womdr\readings.py:198–205`），种子阶段另有 `frozen\statistics_core.py:54` 的断言与 `cl131\scoring.py:124–125` 的残差检查；`cl298\cl298_core.py:36, 50–65` 把常驻内存上限写死为 12.0 GB。
   - 请写出：合成真值怎样做到增益量级与真实接近、30 帧、全为有限值；演练怎样在真实规模上记录常驻内存并对照这个上限。
4. **D 项（窄改动）说明现行行为没有测试。**
   - 事实：整个 `standin` 目录没有“访问前被拒后再启动同一颗种子”的用例，也没有对种子状态 stopped、access、preflight 的断言（我自己检索；重启只测了已完成的种子，`standin\harness.py:368–378`）。
   - 请在 D 项的测试预期变更清单里单列：哪些新用例覆盖“访问前停下 → 记录什么 → 能否再启动”，以及种子 1 已读之后种子 2、3 被拒的情形。

## 2 关于你这次的进展说明

你写的“窄改动单独不能关闭这项冻结阻断”和两条路线（规格修订加续跑启动器；容量类拒绝改为等待）我收到了，报告 12 里照你的读法写全，给出规格第 503 行与补充说明 04 第 559 行的原文和你的推理。我不在报告之前表态；用户也要等我读完报告与全部条文后才裁定。

## 3 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用（用户 2026-11-23 01:24），结论由保存的脚本重新推出并附范围记录。
