# CL999G 补充 03 交回：开发集正对照 2915 窗，两个字段相同 2915、不同 0；留出构建根打开 0 次；cl149 日志只追加了第 83 条两段 [C01][C06][C07][C08][C10][C18]

Tier 1 - 判错的代价是开发集访问没记或记错；恢复途径：开发集读取只出计数，日志只追加，错了另记更正。本轮没有读留出 H5，没有读任何留出标签。[N01]
Action: none
写于 2026-12-08 20:53，会话「留出套用连接」。补充 03 [C01]，回执 [C02]；负责人裁定 [C03]；上一份交回 [C04]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- **正对照相同。** 选出 2915 窗，新读取器读了 2915 窗 [C06]。轨迹与掩码两个字段，新旧两条路径逐窗相同 2915、不同 0 [C06][C07]。退出码 0 [C08]。[N01]
- **打开次数。** 轨迹里打开绑定开发集 H5 3 次，打开留出构建根 0 次 [C09][C10]。[N01]
- **日志。** cl149 开发集访问日志只追加了第 83 条：先在运行前写标题与 reserved_before_open，运行结束后写 closed [C11][C12][C13]。写入后文件摘要 08538adb [C18]。[N01]
- **引用方式。** 门禁工具不读名字像受保护路径的文件，所以第 83 条的内容引自我写完后存下的三行副本 [C14]。追加工具每次写后都逐字节核对：原内容不变，新增部分与预期相同。日志本身没有被门禁读取。[N01]

## 1 日志第 83 条

- **追加前核过。** 最后一条是第 82 条，且以 closed 结尾，文件里没有第 83 条 [C15]。追加前文件摘要 4cdc4bd7 [C15]。[N01]
- **两段写入。** 只用一个自写的追加工具 [C16]：它只以追加方式写，写后逐字节核对原内容没变、新增部分与预期相同。[N01]
  - 先在本机用合成日志自测七种情形，全部按预期写入或拒绝。拒绝的情形包括：最后一条不是 82、第 82 条未 closed、重复预留、没有预留就 closed [C27][C28]。[N01]

| 段 | 241 运行前后 | 时间戳 | 写入后文件摘要 | 证据 |
|---|---|---|---|---|
| 标题与 reserved_before_open | 运行前（241 时钟 20:47:07 开始） | 2026-12-08T20:46:57 | fb7cd180 | [C17][C12] |
| closed | 运行后（241 时钟 20:51:08 结束） | 2026-12-08T20:51:24 | 08538adb | [C18][C13] |

- **字段。** 两段字段相同，只有 event 与 timestamp 不同：number 83、purpose ho7b_reader_dev_control、split dev、task、登记摘要 dffb3fe8、补充 03 摘要、裁定记录摘要 e89b2b1c、脚本摘要 19f62742 [C12][C13]。[N01]
- **与第 81、82 条的一处不同。** 那两条有 formal_sha256 和 seed。formal_sha256 指的是什么，本轮可读的文件里没有说明，我不猜它的值，所以没写这一项。seed 对本对照不适用，也没写。我另写了显式命名的 registration_sha256 与 script_sha256。若统筹要改，按只追加规则另记更正。[N01]

## 2 正对照运行

- 运行前在本机核过脚本摘要 19f62742 [C05]，用这份脚本原样运行一次（#6517）。[N01]

| 项 | 结果 | 证据 |
|---|---|---|
| 选出窗数（缓存里带 h5_group 的窗，按 UTF-8 字节序） | 2915 | [C06] |
| 新读取器读取窗数 | 2915 | [C06] |
| center_gt_trajs 相同 / 不同 | 2915 / 0 | [C06] |
| center_gt_trajs_mask 相同 / 不同 | 2915 / 0 | [C07] |
| 结构：center_gt_trajs | float32，形状 [60, 4]，2915 窗 | [C19] |
| 结构：center_gt_trajs_mask | float32，形状 [60]，2915 窗 | [C20] |
| 打开绑定开发集 H5 | 3 次 | [C09] |
| 打开留出构建根 | 0 次 | [C10] |
| 开发集 H5 算摘要实测耗时 | 236.715 秒 | [C21] |

- **开发集 H5 打开 3 次，是我按代码推断的组成**，没有逐条读轨迹核对。推断的三次是：读取器算整个文件的摘要 [C22]、读取器打开读两字段、旧路径 H5Truth 打开读全数组 [C23]。[N01]
- **结构元数据。** 形状是旧路径读出的完整数组的形状（60 帧）。新读取器只取前 30 帧，再与旧数组的前 30 帧逐字节比。[N01]
- **耗时。** 实测开发集 H5 算摘要 236.715 秒。补充 01 在替身上测的冷读约 130 MB/s，这次慢得多；241 上两块 GPU 同时有别人的任务在跑 [C24]。本轮没有取开发集 H5 的字节数，所以不换算速率。[N01]
- **输出文件**在演练根 `join_build/dev_control_01`，三个文件的摘要在记录里 [C25]。[N01]

## 3 过程与记录

- 241 上本轮只有一次连接 #6517，先跑了 nvidia-smi 与 free -g [C24]。[N01]
- 本机写入：cl149 日志第 83 条两段、追加工具与它的自测脚本、两段的输出记录、自测记录、第 83 条三行副本、#6517 记录。摘要见清单 [C26]。这份清单取代同目录里不带 `_2` 的第一版，第一版漏了后加的三个文件，原样保留。交回后停下，由统筹再核。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999G.md | 1c5f1fe541641ea5275b81a61004931e85b955450a3cf592f6c6153614d5981b
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_03_CL999G.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_2042.txt | e89b2b1c499f760a691c8a83da66c021a791a67d5f5fe18bba59ebedce1e0638
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP02.md | ec839db57f1cc0caaa6ffd6bd9991674cd692408915a8495208be209bbcd4741
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 19f627426d9051cbd5f6393927a8efbd3b76aba84f80c9b586d8567058426464
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 11 | contains ""traj_diff": 0, "traj_same": 2915, "windows_read_new": 2915"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 11 | contains ""mask_diff": 0, "mask_same": 2915"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 9 | contains "dev control rc 0"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 13 | contains "opens naming the bound dev H5: 3"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 14 | contains "opens naming the held-out build root: 0"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_entry_lines.txt | 1 | contains "## 第 83 条（CL999G，ho7b_reader_dev_control）"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_entry_lines.txt | 2 | contains "{"event": "reserved_before_open", "number": 83, "purpose": "ho7b_reader_dev_control", "registration_sha256": "dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c""
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_entry_lines.txt | 3 | contains "{"event": "closed", "number": 83, "purpose": "ho7b_reader_dev_control""
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_entry_lines.txt | b5282d128383c7e63736829d9d0b178aa33a8fc622ceab0ef32463920a0f9243
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_reserve.txt | 1 | contains "before sha256 4cdc4bd749c0d06e0c4c7e16c26a734d37c8b3b78ae5844c35bd2f473940e2c8"
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\tools\append_log_83.py | f2351bada0fae06009cd26b449e843c7478d3f2681a81035320118ea6a29848f
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_reserve.txt | 3 | contains "after sha256 fb7cd180bd4eca7b0f5f81e19913e5f357bbcd86652291bba5551d666b0b14f0"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_close.txt | 3 | contains "after sha256 08538adbe20e4cef2e68e3cedd04b94cda840b103213454f8a83c47e955a089e"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 11 | contains ""center_gt_trajs": [{"dtype": "float32", "shape": [60, 4], "windows": 2915}]"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 11 | contains ""center_gt_trajs_mask": [{"dtype": "float32", "shape": [60], "windows": 2915}]"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 11 | contains "{"h5_digest_seconds": 236.715"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 255 | contains "if common.sha256_file(h5_path) != binding.dev_h5_sha256:"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\dev_control_compare.py | 81 | contains "old = H5Truth('dev', binding.dev_h5_path, cache_dir, purpose=purpose, unlock=unlock)"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 3 | contains "0, 6923 MiB, 100 %"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6517_stdout.txt | 16 | contains "925a76765c98dfcb44ff0ddd05cd62496989d608c4e5b01206e90de2c588a3bc"
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\SHA256SUMS_CL999G_SUPP03_2.txt | 1a6b75c8b2c2bccfff257d2b2f5a221bfc995ef67d0bd15dbb8f3d8139bd8a67
C27 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\log83_selftest.txt | 8 | contains "SELFTEST 7/7 PASS"
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\tools\selftest_append_log_83.sh | d11f29d67480c12207bf65baf20f2ccae9cac8d49a62830882efbba74edb5a8c
N01 | nocode | supplement 03 delivery of CL999G: log entry 83, dev control result, process and stop
```
