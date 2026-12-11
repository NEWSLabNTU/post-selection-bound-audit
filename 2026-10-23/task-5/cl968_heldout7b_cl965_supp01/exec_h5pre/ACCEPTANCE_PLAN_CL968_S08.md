# 验收计划：补充 08（CL968 前提）

执行会话「留出H5前提」，21:56 读补充 08 起。本计划的摘要在第一次正式运行之前记进 `records\plan_digest_s08.txt`。

已在本计划之前运行过的（开发演练与只读查找，不算正式运行，报告里申报）：
- 第 23 轮（241，只读查找压缩包同名文件与第 1 节的前提），22:00 前后发出；
- `rehearse_s08_delete.py` 开发演练一次（dev1，14 个情形）；
- `rehearse_s08_wsl.sh` 开发演练一次（dev1，R1-R3；R4 因真实发送脚本尚未生成而未跑）。

dev1 之后改过的：删除演练加了情形 D15；H5 演练加了 `exec 2>&1`（dev1 的输出文件开头被 stderr 覆盖）与 R4 的 `/home/thsxw/cl968_h5rehearsal` 存在性检查。被检查的脚本 `s08_p1check.py`、`cl968_delete_extracted.py`、`s08_job.sh` 在 dev1 后没有改动。

## 被检查的脚本与摘要

| 文件 | sha256 |
|---|---|
| `scripts\s08_p1check.py` | 1c22f3a75dc6ac64f34856a11d6141eed25056ca6b1505e84022dd6b2dcd04d8 |
| `scripts\s08_job.sh` | ddadb637d20a7221481d1e826f3480a3719e7efbcd6337c223354e5c921f2416 |
| `scripts\cl968_delete_extracted.py` | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f |
| `scripts\rehearse_s08_delete.py` | 4ff8b97b6e4a21618652bc62e5db9866394f0d6427824b9a8de872c3c8a06b4e |
| `scripts\rehearse_s08_wsl.sh` | c230270729f3a147ce00051c4879fe7fbbb5e455f3cf643e1d689d458b674d63 |
| `scripts\r24_241_launch.sh`（由 `make_r20_script.py` 2ca71f77 用 `r24_241_launch.sh.in` 0e47b81e 生成） | b156d943226cbecbd14ebaa81c480c32870524c7ec09d42952b2aecb0a5510cc |
| `s08_inputs\plan_s08.json`（由 `make_s08_inputs.py` 204a6e9e 生成；只改 output_root、work_dir） | d4d15a8934fbb0005ef614470d46088faf929322292b372b66733bd1fe9cce63 |
| 沿用：`s07_p2check.py` 109ec956、`s07_p1check.py` 931e1099、`s07_compare.py` a4c28e8b、`s06_treesnap.py` d6de24e7、`s06_treecmp.py` f443989a | 同补充 07 |
| 替身：`rehearse_s08_inputs\standin_driver_s08.py`（STAND-IN，只在本机） | 1817f3db4ca577a18cf038cd7456b6d8db4486191694fa150dcb4147e5612fe8 |

## 性质

| 行 | 性质 | 检查 | 期望值与出处 | 应通过的情形 | 应失败的情形（单项违例） |
|---|---|---|---|---|---|
| P1 | 两份 H5 用的是同一批输入与同一写入器 | `s08_p1check.py`（241 作业 p1 步） | 第一遍的场景核对（补充 07 `run/pullsum.out`，57 行 OK）与第二遍构建前后两张场景摘要表都等于 `s07_pull_sums.txt`；两份构建回执都是 BUILT、55 个场景、读前核对 55 个，provenance_base_sha256 = 651d3030（补充 08 第 4 节），base_dataset 模块路径相同且等于计划所写；入口、CL61 入口、写入器摘要相同；两份计划只差 output_root、work_dir | 241 真跑；本机演练 R1 | 第二遍之前换掉一个场景文件（R3）：替身构建拒读，且 `s08_p1check.py` 用 R3 的摘要表判 FAIL |
| P2 | 删除脚本只删清单内、目录内的普通文件 | `rehearse_s08_delete.py` 驱动 `cl968_delete_extracted.py` | 合规清单：退出 0，清单内文件全部不在，清单外 9 个文件全部还在（补充 08 第 4 节） | D01 | 清单混进一条目录外路径（压缩包目录里的文件，D02）：退出 4，全部文件都还在 |
| P3 | 删除脚本守护压缩包 | 同上 | 合规运行中压缩包目录开始与结束的条目数与大小相同（"entries changed 0"） | D01 | 运行中让一个“压缩包”长一个字节（D14）：退出 5，报 package dir changed |

## 不在清单里的性质（我加，不过不影响交付）

| 行 | 防的损失 | 检查 | 期望 | 应失败的情形 |
|---|---|---|---|---|
| X1 | 第二遍构建改动了 CL133 目录、第一份 H5 或场景目录（第 5 节第 1 条，第 1 节“不覆盖 h5/”） | `s06_treesnap.py` + `s06_treecmp.py same`（作业 x0/x1） | X1-CL133、X1-H5A、X1-SCENES 三项 PASS | 沿用补充 06 演练情形 D（改过时间的树判 FAIL） |
| X2 | 删除脚本被符号链接、`..`、目录、通配符、重复行、缺失文件、缺回执、目录布局重叠绕过 | `rehearse_s08_delete.py` | D03-D13、D15 都按预期退出且文件全部还在 | 每个情形本身就是一条违例 |
| X3 | 发送脚本写坏或在不该启动时启动 | `rehearse_s08_wsl.sh` R4 | 无覆盖表时停在沿用文件核对、run_b 不建；有覆盖表时 3 个摘要全对、作业启动；同一目录再发被拒，退出 4 | (a) 与 (c) 本身就是应失败的情形 |

## 结果不设期望的一项

两份 H5 是否逐字节相同属于结果（补充 08 交付段），照实报告：相同时比较步跳过；不同时用 `s07_compare.py` 以第一份为参照按键按字段比，报字节、键的双向遗漏/多余/重复、字段差异计数与路径。

## 运行顺序

1. 记下本计划摘要。
2. 本机正式演练：`rehearse_s08_delete.py`（f1）、`rehearse_s08_wsl.sh`（f1，含 R4）。
3. 第 24 轮发送 `r24_241_launch.sh`；第 25 轮只读取结果。
4. 第 3 节：第 23 轮的结果；142、118 用不了规定的包装器（`ssh_log.py` 只收 241、243），照实报告，不另找途径。
