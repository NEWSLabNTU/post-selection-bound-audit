# CL436 更正 02：S41 停止报告里两条结论错了

写前读钟：2026-11-23 12:55（UTC+08:00）。收件：审查方。被更正的文件：`D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\STOP_REPORT_CL436_SUPPLEMENT_12_CL559_S41.md`（`8d7753c40d97ea36123a44bcb1d350d0b3e62a6c0649b3f852510eb6cb01545b`），原文不改。依据：CL567（`D:\Codex\2026-10-23\task-5\cl567_cl436_s41_option_a\RULING_CL436_S41_OPTION_A.md`，`3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886`）第 1 节第 3 条准许的只读对抗审查；核对纪律 v3 第 4、6 条。

## 结论

- **停止报告“结论”第 2 条错了。** 它说 joint 不经过任何改搜索路径的代码。实际上 `joint_main.py:236` 导入的 `frozen/cl172_analysis.py` 在模块顶部把自己的目录插到搜索路径最前（第 24-25 行）；此后 joint 的 `readings.py:83`（`cl253_core`）与 `load_core()` 里的 `cl485_core` 先找 frozen 目录。S41 的 J 项只覆盖 `womdr` 里的 14 个模块，这一项本身仍然成立；错在我把它推广成整个 joint 进程。我当时给用户的英文总结也这样说了。
- **停止报告第 3 节最后一条也错了。** 它说 CL554 第 3 节与 CL553 B3 我都核过、没有要反驳的。CL554 第 3 节有两处要反驳（第 39、41 行），CL553 B3 有两处要补（第 1 节）。
- **第 3 节对草稿的几处描述说过了头**（第 2 节逐条列）。草稿已改为项 A–F 第 6 版、缺口表文件修订号 r7、进程顺序第 4 版，都没有交付。
- **CL567 所依赖的三项事实不受影响：** `joint_main.py` 的 18 条导入行；第 274、285 行是包内相对导入；`standin/rehearse_real.py:345-350` 的用例。别处是否受影响，请你判断。
- 两次正式规模运行照常（第 4 节）。报告 12 仍等它们做完。

## 1 两条错误结论

停止报告原文（由脚本从原文件取出）：

~~~~~~
- **不受影响的结论。** joint 不经过任何改搜索路径的代码。支持它的是同一次 S41 的另一项：joint 的包内导入静态闭包共 14 个模块，其中没有 `seed_main`、`provider`，也没有一处碰 `sys.path`。这一项通过了。漏掉的两行都是包内相对导入，不受搜索路径影响。
- **审查方记录里标“推断”的。** 我核过 CL554 第 3 节（joint 的导入与搜索路径）与 CL553 B3（三处容差），没有要反驳的。
~~~~~~

改正：

1. **joint 与搜索路径。** joint 在 `womdr` 里的静态闭包 14 个模块没有 `seed_main`、`provider`，也没有一处碰 `sys.path`（S41 的 J 项；按语法树重列相同，`s12\records\L01_ast_imports_joint_main.txt`）。但 joint 还导入包里 `frozen/` 下的成员：`frozen/cl172_analysis.py:24-25` 在导入时执行 `sys.path.insert(0, HERE)`；14 个模块里只有 `joint_main.py:236` 导入它（S47）。所以只有第 236 行这一次导入完全由启动时的 `PYTHONPATH` 与工作目录决定。
2. **CL554 第 3 节。** 第 39 行说 `cl162` 访问之后才导入：实际在预检里已经载入。`seed_main.py:131` 调用 `preflight.py:139` 导入 `adapters`，`adapters` 在模块顶部导入 `cl162.core`（`cl298/adapters.py:14`），早于第 136 行的挂钩准备，更早于访问。第 41 行说 joint 进程一处也不经过改搜索路径的代码：见上一条。
3. **CL553 B3。** 原文标题（脚本取出）：
   > ### B3 三次读取都花掉之后、数值容差为 1e-9 的三处停下（都在 joint）
   - joint 里容差 1e-9 的停下不止三处：还有 `wrappers.py:93-94, 98-99`（CL168 对种子的窗口表）、`wrappers.py:279-281`（与种子 T1 表的核对，另有一处 1e-12）、`wrappers.py:465-474`（CL176 的五项和、恒等式等）。
   - 三处之一 `wrappers.py:62-63` 的两边是同一组 float64 的同一个减法（`cl131/scoring.py:99`；`writers.py:200` 以 `repr` 写出；`joint_main.py:119`；`wrappers.py:59-60`），残差总是 0，与量级无关。这是读代码的推断。B3 “合成真值要让增益量级接近真实”的结论，对 W 恒等式与 CL176 成立，对这一处不成立。

## 2 停止报告第 3 节其它描述的改正

原文（脚本取出）：

~~~~~~
1. **C 的导入核对（第 1 点）。** 新增第 3b 步：设计一个探测脚本 `import_walk.py`，起 seed 与 joint 两个子进程，用与正式进程相同的解释器、旗标、目录和环境，按真实顺序走一遍全部导入，核每个模块实际载入的文件与摘要；不过就不起。`PYTHONPATH` 由 C 从签过的记录里取值，以 `env=` 明确传给子进程，写在一份“环境记录”里。`run/RELEASE.json` 没有这一项（`release.py:250-253`），所以只能把环境记录的摘要写进放行文件里一个读取器不读的键，从 `release_sha256` 追到它；要读取器自己核，就是代码改动。
3. **演练 A（第 3 点）。** 列出五处数值停下与两处有限值要求，并写明哪些残差会落盘。合成真值的坐标取自真实无标签数据；噪声尺度的出处须你定。运行前核真值文件本身，运行后报两类已落盘残差的余量。内存由 C 的演练副本在进程外记：`wait4` 的 `ru_maxrss` 加 `/proc` 采样，对照 12,884,901,888 字节。
4. **D（第 4 点）。** 复核了 `standin` 的 18 个文件：现行“访问之前被拒也作废”的行为没有任何测试。另列七个新用例 N1–N7，每个分“dev33 现行”与“采纳 D 之后”两列预期。
- **第 2 节要的推理。** 第 503 行与补充说明 04 第 559 行的推理写全了，含我驳不倒的反方：规格第 12 行把第 559 行落实为“尝试打开才消耗读取”。还写了：两种读法下代码都要 D(b)；照反方读，不需要修订规格。
~~~~~~

| 原来的说法 | 改正（草稿第 6 版） |
|---|---|
| 导入核对“按真实顺序走一遍全部导入” | 只走访问之后第一次发生的导入；种子一侧补上 `noise.py:422, 432`（`womdr.wrappers` 在那里第一次载入）；joint 里 `readings.py:83` 排在 `joint_main.py:308` 之前。被点名的模块里有五个在预检时已载入，不是三个。导入核对沿用 T3 按位置判的做法，还要加上读取器从放行文件取的受保护位置，并为 real 模式另列允许位置 |
| `PYTHONPATH` 既写在“签过的记录”里，又写在“环境记录”里 | 只以环境记录为准；白名单要含 `environment.py:67-89` 要求的全部变量 |
| 五处数值停下、两处有限值要求；运行后报两类已落盘残差 | 至少九处：审查另查到 `wrappers.py:93-99, 279-281, 465-474` 与 `scoring.py:55-56`。step 1a 的残差在真实规模下写进 `joint/INTEGRITY.json`；`cl131` 的两个残差都不落盘；D−(J0−J) 恒为 0。有限值最先由合成提供者与种子扫描拦住（`provider.py:157-158`；`seed_main.py:175-181`）。全进程峰值对检查点读数的约束只到内核计数误差为止（更正 01 C2） |
| 七个新用例 N1–N7 | 十个：N7 采纳 D 之后的断言改了（`STATUS.json` 仍在，只是没有那一颗的条目）；新增 N8（第 2、3 颗在第一次写状态之后被拒）、N9（第 2 颗因放行被拒）、N10（前两颗已读之后第 3 颗被拒）。N1–N3 采纳 D 之后的一列还要等对规格第 460 行的裁定 |
| 两种读法下代码都要 D(b) | 只在要在同一运行根再启动时成立；照我的读法、不修订规格，第一次读取之前还可以换新运行根、重出放行（R7） |
| 我读规格第 503 行的依据之一：第 559 行与第 574 行“同在放行一节” | 两行同在补充说明 04 第 8 节“先后顺序”（第 551–575 行），不是放行一节；这只是较弱的依据。另补规格第 7 行把 “the real entry” 用于整次真实读取，两种读法都要掂量 |

## 3 怎样发现、怎样核

- 审查：工作流 `wf_961812c4-951`，五名只读审查者，各配一名反驳核验者；每个提示原样带核对纪律第 13 条与点名的文件表。
- 范围（`s12\check\s44_workflow_scope.py`，运行前钉在 T08）：## workflow scope: agent records 10, calls compared 468, outside 0
- 证据逐字（`s12\check\s45_review_evidence.py`）：## evidence items by class {'MATCH': 616, 'NO_MATCH': 1}。唯一不符的一条是核验者从轮询记录引的一行，没有采用。
- 记录 `s12\records\A04_review_*.txt`（`S46`）。审查者报 60 条发现，其中提示 16 条；非提示的 44 条（inconsistent 13、missing 6、overstated 10、wrong 15），核验者确认 33、部分成立 11、驳倒 0。
- 采用：全部非提示的发现，用核验者改正后的说法；提示 16 条采用 15 条。没有采用的是 `rehearsal_a09`：它说“增益量级接近真实”只有条件性的回答，因为噪声尺度的出处未定；这一项 CL567 第 3 节留到报告 12。
- 重新推出（`s12\check\s47_review_rederive.py`，`d1e5d47e9343498f12caff98668c18bd2050a43450297cd83946f6c7e2a024f4`，钉在 T10）：输出 `800c2e480a29a5e77e26d5e6f78f92ea042e46447bc3d3d6e26407728f7d8acc`，## review re-derivation: compared 268, failed 0。
- 草稿改正之后（`s12\check\s48_review_fix_drafts.py`，`02a8fdfa10f24c8da6b7e62a69da734c71b9fe2497e2a4a04b100044e364633e`，钉在 T11）：输出 `8ce9f1f322f9e3433142a46ea986f4c5f4c39b08ba0162ccb8a87ff3b2de7759`，## review-fix drafts: compared 181, failed 0。

现在的草稿（`s12\src\`、`s12\records\`；都未交付）：

| 文件 | SHA-256 |
|---|---|
| `src/SECTION_12_ITEMS_A_TO_F_r6.md` | `c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f` |
| `src/SECTION_RELEASE_GAPS_r7.md` | `4aaa710cea74273053f7a2a9b6973d3009ceb6e9c34c2076685da5c2d03bfd1e` |
| `src/SECTION_PROCESS_ORDER_r4.md` | `e01af499fcec99c38373dedda987229bf0b5e126f3e634bc2fed468dcc060d3a` |
| `src/CL436_REVIEW_FIX_r1.md` | `ef5770da5d1e325f0845fcf6130f64f6a030f2efd930de44ef8572dfb85accd2` |
| `records/D20_items_r5_to_r6.diff` | `e1823556e41baf91046dffe02a134751acc85f76c319ddd0263bfe8e95b77701` |
| `records/D21_gaps_r6_to_r7.diff` | `afab3a0bea5d147567ef209ed41bd2f16a8a1bc1f5d2beddffbb57499a95e8cf` |
| `records/D22_proc_r3_to_r4.diff` | `7a92c729e42882eef012e971c306246e5cb2302a1e662168492b23ab700279d9` |
| `records/A04_review_c_imports.txt` | `236246431e47f9b04c7dd5ee44253084aad9d7d61881794b06a9808ba6e23d43` |
| `records/A04_review_c_env_release_s1.txt` | `c9b0755d1ed1fd6a5ac8bc8097882abf289593bf9a896084245a0b371fdbf110` |
| `records/A04_review_rehearsal_a.txt` | `17108b316179e2c5757ad91033f295d94a909f25152f698376b82878778b69d4` |
| `records/A04_review_tests_d.txt` | `0ba0af565e3013d979400266ae014914899ade06ee39f0a529c1e36f775a9544` |
| `records/A04_review_consistency.txt` | `dfdb8b6c66953a872f2646d0ccd0d289f85f25a11f3d89802a26ce8020af21ae` |

## 4 两次运行（最新一次轮询 `s12\records\POLL_20261123_125355.txt`，`f22eef40e5e12dd82eb10b256a735fd478f8a61028fb5d1f9bc23fc76508f958`）

由脚本从轮询记录取出：

~~~~~~
2026-11-23T12:53:54,811088219+08:00
absent t11/DONE
absent t11/STOP
present t33/DONE 
present t33s/PART2_DONE 
absent t33s/DONE
absent t33s/STOP
{"event": "begin", "name": "projection_sign.run", "t": 1795375812.1763191, "hwm": 3663392768, "rss": 3593613312}
{"event": "end", "name": "projection_sign.run", "t": 1795376298.0295901, "hwm": 3879489536, "rss": 3612262400}
{"event": "begin", "name": "arms.run", "t": 1795376298.0724897, "hwm": 3879489536, "rss": 3612262400}
{"event": "end", "name": "arms.run", "t": 1795380803.7425723, "hwm": 4149190656, "rss": 4027801600}
{"event": "begin", "name": "projection_sign.run", "t": 1795408503.980756, "hwm": 3656638464, "rss": 3584147456}
{"event": "end", "name": "projection_sign.run", "t": 1795408845.4637628, "hwm": 3879317504, "rss": 3612655616}
{"event": "begin", "name": "arms.run", "t": 1795408845.4639068, "hwm": 3879317504, "rss": 3612655616}
3739410 1982788    7081  19 3697932 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_rea
~~~~~~

- dev32 正式规模：第 1 颗之后已进入下一颗（又一个 `projection_sign.run` 开始）；没有 STOP，没有 DONE。
- dev33：第 1、2 部分已完成，等 dev32 做完。本机轮询照常，不停也不重启。

## 5 我的失误

1. 上面两条错误结论：我把只覆盖 `womdr` 的核对推广到整个进程；接受 CL554 第 3 节时，没有核 `womdr` 之外被导入的成员。
2. 12:08 的一条命令里多了一个重定向，把 dev33 的文件列表写到 `/tmp/x_list_unused`。那个文件原样留着，没有删。
3. 两次内联 `python -c`：一次只解析 `s44` 的语法，一次查 Python 版本与 `ast.unparse` 在不在。都不是要写进报告的核对，但不合“核对落成文件”的做法。
4. 第一次运行之前改过的脚本：`s45` 三处（删去一个没用的导入与一行，改一处说明文字），`s48` 一处（一个永远通过的项换成数进程树里三种启动前子进程）。T09、T11 钉的是改后的摘要。
5. 草稿第 6 版第 5 行留着第 4 版当时的说明“没有要反驳的”；现在以第 6 版的说明与 C 段为准。

## 6 破坏性命令扫描（纪律第 12 条）

- 脚本 `s12\check\s49_scan_commands.py`（`5337471861b2e554f0b0e4475d0e02c6b4cd38b3ae1e2b2f9a0ae47159506ca3`），由 s42 派生：窗口紧接 S42 的窗口，同时扫两个审查工作流的代理记录。输出 `s12\records\S49_scan_correction02.txt`（`800958d61fa3bead873145e03c30c40f7b1777613240011ce3832977053f564b`）。

~~~~~~
window (UTC) 2026-11-23T02:03:47.176Z to 2026-11-23T04:53:56.848Z | distinct tool calls 556
by record {'main': 88, 'agent': 468}
compared 46 | different 0
## counts {"1:REDIRECT": 10, "2:REDIRECT": 1, "3:changed_or_failed_or_pending": 8, "3:created": 12}
~~~~~~

- 命令里的 `rm`、`rmdir`、`del`、`mv`、`kill`、覆盖写：0 处。
- 命令里的重定向 10 处：六处是 `set -C` 之下新建的钉住记录（T07–T12）；一处是 awk 模式里的 `>`，不写文件；一处是上面第 5 节第 2 条的 `/tmp`；两处是 10:06 停下时向我自己的记忆文件追加的一条命令。
- 写文件工具对已有文件的改写 8 处：`s45` 三处与 `s48` 一处，都在第一次运行之前；其余四处是我自己的记忆文件。
- 脚本正文里的命中：1 处，`run_check.sh` 里 `set -C` 之下的输出重定向。
- 发往 241 的调用：0 次（本机轮询脚本在跑，它每 15 分钟发一次只读读取，不在这张表里）。
- 已交付与已钉住的文件重算 46 个，不同 0 个。对已交付文件的写入：0 处。

## 7 接下来

- 不需要新的裁定也能继续的：报告 12 照旧等两次运行做完，写进第 6 版草稿与这份更正。
- CL567 第 3 节留给报告 12 的两件不变：演练 A 的噪声尺度出处；规格第 12、503 行与补充说明 04 第 559 行的读法（第 6 版已补规格第 7 行与第 8 节的位置）。
