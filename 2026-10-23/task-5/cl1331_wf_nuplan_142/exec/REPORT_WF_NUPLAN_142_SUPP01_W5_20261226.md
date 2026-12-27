# Wayformer nuPlan 留出三颗正式账：补充一，W5 的直接证据

Tier 1 - 错了要用走查 100 窗再跑一次，约 40 分钟；正式账没有动 [N01]。
Action: none

写于 2026-12-26 00:34，「Wayformer nuPlan（142）」会话。对应统筹 12-25 的安排 [C01]，补充总交付 [C02]，不改它。

## 一　结论

- **W5 满足。** 用走查 100 窗带系统调用记录重跑了 06，记录里没有打开过 `.pkl` 清单，也没有打开过 h5 文件 [C03][C04]。
- **按统筹定的条件，三份正式账核收完成** [C01]。W1 到 W4 已通过，见总交付 [C02]。
- 原计划写法的那一行 FAIL 照旧留着，没有改 [C05]。总交付第三节那步推断，现在有了直接证据。
- 正式账没有重算，没有装任何东西，没有删除任何东西 [N02]。

## 二　怎么做的

- **工具**：142 系统自带的 `strace` 5.16 [C06]。前向程序没有改，只在外面套了记录 [C07]。
- **哪一段**：142 的前向。各段里只有三颗前向载入过 `h5py`，收发段和 241 都没有载入 [C08]。
- **判据**：核对脚本的摘要在前向起跑前记下 [C09][C10]，21:52:50 记录，21:53:13 起跑 [C11][C12]。
- **怎么判**：看文件名和内核解析出的真实路径，再读每个打开过的文件的开头，查有没有 HDF5 标记 [C13]。

## 三　结果

|查什么|结果|
|---|---|
|记录完整|305 个进程和线程的记录都正常收尾，没有读不懂的行 [C14][C15]；Python 记录里的 5,244 条绝对路径，系统调用记录里全都有 [C16]|
|`h5py` 确实载入了|是，正是 W5 要查的情形 [C17]|
|打开过 `.pkl` 或 h5|0 个 [C03]|
|改了名字的 h5|0 个，读回了 5,469 个文件的开头 [C04][C18]|
|试过但没打开的 `.pkl` 或 h5|0 个 [C19]|
|算的是不是同一件事|100 窗、146,358 个动作，预测与存档开发账逐位相同 [C20]|

**该抓到的都抓到了。** 起跑前先用造的文件试过：h5、改了名字的 h5、指向 h5 的软链接、`.pkl`，四个都抓到 [C21][C22]。同一次试验里，原来的 Python 记录只看到 `.pkl` [C23]。

**5 个临时路径事后读不到开头。** 都在 `/tmp` 下，跑完已经不在 [C24][C25]。两个是进程自己当场新建的文件；另外三个只读打开，按名字是临时目录。它们都不像数据文件，但内容没有看到 [N03]。

## 四　和正式跑的关系

- 带记录的是走查，不是正式跑本身；正式跑当时没有系统调用记录 [N04]。
- 我把两边 Python 层打开过的文件去掉窗口名后逐个比过。对正式 06，4,947 类相同，只有一个模型配置文件的写法不同 [C26]。对 07、08，差别只在各自的权重和配置文件，08 另多读了一份 `terminal08.json` [C27][C28]。
- 只跑了 06 一颗，按统筹说的“重跑一颗” [C01]。

## 五　用时和偏差

- 06 从 21:53:13 跑到 22:31:00，37 分 47 秒，退出码 0 [C12][C29]。
- **报晚了约两小时。** 我的等待脚本只看日志最后 8 行，结束那一行被后面的报错挤了出去，所以没有及时发现。只影响回报时间 [N05]。
- 06 之后的报错是我事先放的停止开关，用来不让 07 起跑，属预期 [C30]。
- 走查前向又读了一次正式根里的模型配置 `20261006.json`，只读，与总交付已报的偏差相同 [C26][C31]。

## 六　删除清单要更新

现在不删，等负责人点名主机和路径 [C01]。这次多出这些：

|位置|新增|大小|
|---|---|---:|
|Lab Drive `/home/thsxw/labdrive_home/CL1331_WF_walk03*`|2 个目录，`CL1331_WF_*` 总数从 25 变成 27 [C32]|各 156 MB [C33]|
|142 `/tmp3/thsxw_wf/wf1206_walk_03`|含系统调用记录，是 W5 的证据，建议先留 [N06]|1,242 MB [C34]|
|241 `/home/thsxw/wf_nuplan_7b_walk_03`|走查根|159 MB [C35]|

## 七　前提清单

|前提文件|哪一条结论靠它|
|---|---|
|`records\w5trace\accept_trace.txt` [C36]、`forward_side.json` [C37]|第一、三节|
|`records\w5trace\trace_pre.txt` [C38]|第三节的反例|
|`records\w5trace\trace_extra.txt` [C39]，由 `checks\trace_extra.py` 产生，写于看到结果之后，不改判据 [C40]|第四、五节|
|`checks\accept_trace.py`、`checks\trace_side.py`、`checks\trace_start.py` [C41][C13][C07]|以上输出由它们产生|

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\exec\COORD_WF142_W5_20261225.txt | a40a91c165403b62f1833a12ae013a7f6c9c4f4a41fb2cc06065ce7656794f62
C02 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C03 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 13 | contains "PASS W5: no .pkl list and no h5 opened, by asked and by resolved name []"
C04 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 14 | contains "PASS W5: no opened file has HDF5 bytes, whatever its name []"
C05 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 48 | contains "RESULT FAIL W5 241: refused paths, h5py loaded; W5 142: refused paths, h5py loaded"
C06 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_tools.txt | 16 | contains "strace -- version 5.16"
C07 | sha | T5\cl1331_wf_nuplan_142\exec\checks\trace_start.py | f57ac11ea38c24c3c07bac737294f296029a2250baa1c432f80d77b255e5dd93
C08 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_w5b_formal.txt | regex phases and whether h5py was loaded | exactly 2
C09 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\digests_before_forward.txt | 2 | contains "2342e338a99db2d07f596886a3b5d4f8310ae8113e15b10588fb3785a150485a"
C10 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\digests_before_forward.txt | 3 | contains "3d968b10192216b1ba2ef63c24b969363e8f59303de0b6cc993b79a912d36834"
C11 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\digests_before_forward.txt | 1 | contains "2026-12-25 21:52:50"
C12 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 18 | contains "START s20261006 2026-12-25 21:53:13"
C13 | sha | T5\cl1331_wf_nuplan_142\exec\checks\trace_side.py | 3d968b10192216b1ba2ef63c24b969363e8f59303de0b6cc993b79a912d36834
C14 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 5 | contains "PASS every process and thread has a closed trace file 305"
C15 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 6 | contains "PASS no trace line that the reader did not understand []"
C16 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 8 | contains "'absolute': 5244, 'h5py': True, 'not_in_trace': [], 'not_in_trace_count': 0"
C17 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 10 | contains "PASS h5py was loaded"
C18 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 19 | contains "regular_files_read_back 5469"
C19 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 15 | contains "INFO tried_list_or_h5 []"
C20 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 12 | contains "PASS predictions equal the archive bit for bit, 100 windows 146358"
C21 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 1 | contains "PASS must-catch: h5 by name, h5 through a neutral link, .pkl by name"
C22 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 2 | contains "PASS must-catch: h5 bytes under a neutral file name"
C23 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_pre.txt | regex ^HOOK \["file_list.pkl"\] | exactly 1
C24 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | regex ^GONE openat | exactly 5
C25 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | 18 | contains "INFO gone_or_unreadable"
C26 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 30 | contains "same 4947 only traced ['/tmp3/thsxw_wf/wf1206/code/20261006.json'] only formal ['ROOT/code/20261006.json']"
C27 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 31 | contains "FORMAL s20261007 same 4946"
C28 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 32 | contains "'ROOT/code/20261008.json', 'ROOT/code/terminal08.json'"
C29 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 22 | contains "CHILD s20261006 exit=0 2026-12-25 22:31:00"
C30 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | regex wait cancelled on this host | exactly 1
C31 | line | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 91 | contains "走查前向读了正式根里的模型配置文件"
C32 | line | T5\cl1331_wf_nuplan_142\exec\records\w5trace\new_dirs_142.txt | 2 | contains "27"
C33 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\new_dirs_142.txt | regex ^156\s+/home/thsxw/labdrive_home/CL1331_WF_walk03 | exactly 2
C34 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\new_dirs_142.txt | regex ^1242\s+/tmp3/thsxw_wf/wf1206_walk_03 | exactly 1
C35 | output | T5\cl1331_wf_nuplan_142\exec\records\w5trace\new_dirs_241.txt | regex ^159\s+/home/thsxw/wf_nuplan_7b_walk_03 | exactly 1
C36 | sha | T5\cl1331_wf_nuplan_142\exec\records\w5trace\accept_trace.txt | aafa5a28b906653a89e05f70210d52de57d62c08e8770b13bab7f330fe273544
C37 | sha | T5\cl1331_wf_nuplan_142\exec\records\w5trace\forward_side.json | 4ab0a68d1d7dbc5aabdecece312490ac255827b8aa118aa6e0ad3c24b5e758da
C38 | sha | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_pre.txt | 29061e8a2a7e904f9b2f4c6979657fe811f9c6afb86ef9074310313c8283896c
C39 | sha | T5\cl1331_wf_nuplan_142\exec\records\w5trace\trace_extra.txt | 30cabfda93a165109ff6c5711873512e4e4d25e3b3d267f458621d74570ff73b
C40 | sha | T5\cl1331_wf_nuplan_142\exec\checks\trace_extra.py | 937e3bbbf6e6f7548e32c741e40df964e19ba8cb8a6381e88ccaa89af4886d04
C41 | sha | T5\cl1331_wf_nuplan_142\exec\checks\accept_trace.py | 2342e338a99db2d07f596886a3b5d4f8310ae8113e15b10588fb3785a150485a
N01 | nocode | 分级和代价的说明
N02 | nocode | 执行方自述，本轮没有删除、安装或正式账重算的命令
N03 | nocode | 证据界限的说明
N04 | nocode | 证据界限的说明
N05 | nocode | 执行方自述的错误，来自本会话经过
N06 | nocode | 执行方的建议
```
