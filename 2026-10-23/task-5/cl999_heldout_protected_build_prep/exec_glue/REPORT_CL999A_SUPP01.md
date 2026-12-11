# CL999A 补充 01 报告：留出载入器、配置阶段拒绝、P1 第二版

写于 2026-12-07，会话「留出套用连接」。回应 `SUPPLEMENT_01_CL999A.md`（66e8f4ee）[C01]，其回执末行 RESULT: PASS [C02]。补充（不取代）`REPORT_CL999A.md`（1dd84eb0）[C03]。交付后停下，等「留出线7b」。[N01]

## 0 结论

- **驱动下一版** `apply_heldout_r2.py`，摘要 61dab67d [C04]。**新载入器** `load_heldout.py`，摘要 04643ffd [C05]。已绑模块一个没改。
- **四条裁定都已实现，验收计划增补各行全部通过：**
  - 各行的违规情形全部被拒；
  - 计划摘要 9926007f [C06] 记于首次运行之前：记录时刻 00:40:19 [C07]，241 第一次调用 00:40:28 [C08]。
- **载入器正对照通过。** 三个系统、47 个字段全部逐字节相同，裁定要求的决策时特征与 F0 前 20 列都在内；新结构上没有折字段 [C09][C10][C11]。
- **载入器负对照：** 七种全部被拒 [C12]，对照总判 PASS [C13]。
- **开发集演练：** 在新的一次性目录 r2 跑完，rc 0，合并位 1 [C14][C15]，覆盖 2,915/2,915。
- **封存包比对：** 与 CL965 重试包逐字段比对通过 [C16]，与 r1 比对也通过 [C17]。三个系统的 npz 各 3,272 个数组，与两者逐字节相同；其余差异全在 P1 期的预期差异表里，表未改。
- **P1 第二版：**
  - r2 轨迹零违规 [C18]；
  - 在 r1 已存轨迹上只复跑检查，零违规 [C19]；
  - P1 第一版在 r1 上的 FAIL 原样保留 [C20]，见第 3 节。
- **未碰：** 任何留出输入，以及 243。

## 1 四条裁定怎么落实

**裁定 1：载入器**

`load_heldout.HeldoutInputs` 只调用已绑的这些函数，不读折文件，不读开发特征表，不编折：
- `features_v1` 纯列函数：`window_features`、`mechanical_checks`、`hcv_window`、`ego_precheck`；
- CL131 读取函数（路径守卫照旧）；
- `cl162.core.Dev._hcv`（原样调用）；
- `cl240_core.top1_xy`、`cl244_core.s0_summary`（与 `LabelFree` 用的一样）。

城市只取自逐窗属性行；录制和车日由缓存给出，并与属性行交叉核对。真实模式在配置阶段核批准草稿（816d8a18）和已签记录（14ecc30a）的摘要。这一项的验收见 L3：P8 通过 [C21]，三种违规都被拒，进程级也被拒 [C22]。

载入器正对照的证据是"读根不含特征表和折文件"：r2 正式演练的 Landlock 读根只有缓存和账本目录（`config_loader.json` 的 `read_roots`）。P1 v2 也证明，r2 轨迹里没有读打开落到读根之外 [C18]。

**裁定 2：顺序**

`load_config` 在打开任何输入之前依次核对：
1. 配置摘要；
2. 模式；
3. 所列输入齐全；
4. 路径；
5. 批准摘要（只在真实模式）；
6. 载入器规格（纯检查）；
7. 每个所列文件的摘要（交接物只算摘要，不解码）；
8. 公开回执对交接物和绑定的摘要；
9. 受保护回执的字段。

载入器自身由此前的 `verify_code` 按内嵌摘要核过。交接物要等该系统的载入器跑过之后才解码。

进程级证据（P8，strace）：
- **批准草稿摘要改一位：** rc 3，三份交接物打开次数都是 0，缓存、账本、参照资产目录下零次打开；
- **交接物摘要改一位：** rc 3，每份交接物只打开一次（算摘要），缓存、账本目录零次打开 [C22]。

**裁定 3：回执**

字段名由配置项 `protected_receipt_fields` 给出，三个角色（`safe_keys_sha256`、`coverage`、`source`）必须给全，回执里按名取，缺字段即拒，驱动不自定字段名。安全键格式仍是 `protected_eligibility.py`（ecf79acd）的格式 [C23]。

演练用的字段名就是 P1 期替身回执里的名字。CL999B 生产脚本定名后，只需改配置，不改驱动。

**裁定 4：P1**

按方案 A 写了第二版检查：
- 代码根下的文件按绑定摘要表逐路径精确比对；
- 其余路径（含解释器环境）只做片段检查，片段只用派发写的那些：`truth`、`真值`、`sealed`、`封存`、`confirmation`、`judgement`（派发约束 3），加 `.h5`（派发约束 1「不读留出场景或 H5」）；
- scenarionet 的两个文件（`.pth` 与编辑安装查找器）读到了，也做了片段检查，没有命中 [C18]。

## 2 验收计划增补的结果

| 行 | 结果 | 证据 |
| --- | --- | --- |
| L1 正对照 | PASS。三个系统各 47 个字段都相等。耗时：`LabelFree` 238–309 s，`HeldoutInputs` 30–160 s | [C09][C10][C11] |
| L2 负对照（七种） | 全部以 `HeldoutRefused` 被拒 | [C12] |
| L3 批准摘要 | 真实替身配置通过；草稿改一位、已签副本改一字节、缺批准项，三种都被拒 | [C21] |
| L4 前提顺序 | 配置层四种违规都被拒；进程级两次都是 rc 3，打开次数如第 1 节所述 | [C21][C22] |
| L5 回执按名 | 映射到不存在的字段名、映射缺角色，两种都被拒；正式演练 rc 0 | [C21][C14] |
| P0 | 35 个文件（34 个绑定模块加驱动）全部相符；载入器翻转一位、多一个 `numpy.py`，两种都被拒 | [C24][C25] |
| P1 v2（r2） | 零违规，拒绝探针一次 `EACCES`；三种植入都被检出；配置加 `.h5` 读根被拒 | [C18] |
| P1 v2（r1 轨迹，只复跑检查） | 零违规；三种植入都被检出 | [C19] |
| P2 | PASS | [C26] |
| P3 与流拒绝 | PASS；流拒绝时 rc 3，标准输出 0 字节，零次打开输入 | [C27][C28] |
| P4 | PASS | [C29] |
| P5 | PASS；在载入器副本里植入 `import postlabel`，被检出 | [C30] |
| R 比对 | 两组都是 `COMPARE02 PASS`。拒绝情形：第一次失败（自身工具缺陷，见第 3 节），改为 `cmpneg_02` 后通过，植入的数组与 `system` 值都被点名 | [C16][C17][C31] |

落盘时（P0 之前），三份 r1 替身按原法重建，与 r1 逐字节相同 [C32]。

## 3 自身工具问题与偏离

1. **P1 第一版在 r1 上 FAIL**（自查片段 `label` 命中 `prelabel.py`）[C20]。按裁定 4 不改它，结果保留；第二版是新文件里的新检查。
2. **`acceptance_checks_02.py cmpneg` 第一次运行失败**（#6201 末尾 `exit 1`）[C33]。原因：比较器 `compare_packages_02.main` 里调用了 `sys.stdout.reconfigure`，被我在 StringIO 重定向下调用就报 AttributeError。这是检查工具自身的缺陷，与被验代码和期望值无关。处理：新写 `tools/cmpneg_02.py`（1308d897）[C34]，植入方式和期望结果都不变，改为把比较器当独立进程调用。在新目录 `checks/cmp_plant_02` 里跑，PASS [C31]。旧检查与它的失败输出都保留。
3. **两次越界操作，均如实记下：**
   - 一次手误，起了一个空的交互式 python：heredoc 里没有代码，什么也没执行；
   - 一次用 `python -c` 汇总已存的比较输出：这违反了"检查一律写成脚本"的规矩。已改为 `tools/summarize_compare.py`（de90522f）[C35]，在同一份已存输出上重跑，数字相同。
4. **工程处理：**
   - 先跑载入器对照，通过后才启动驱动，以免载入器有错白跑一次演练；
   - P8、流拒绝和 r1 轨迹的复跑放在启动前（只跑到配置阶段）；
   - 两个等待脚本是手写的，等待上限及其依据写在脚本头 [C36][C37]。

## 4 需要裁定或对齐的事项

1. **城市来源与属性文件字段名。** 载入器读 `window_id`、`recording_id`、`vehicle_day`、`city` 四列，列名取自已绑逐窗清单模板（f4f7f0f5）。有 `model` 列时只取 autobot 行。留出侧这份文件由谁产出、列名是否就这四个，要等 CL999B 交付后对齐（裁定 3 已说由审核方对齐）。
2. **留出库路径命名。** 以下两处守卫都会拒绝留出库路径里含相应片段的情况：
   - CL131 的 `guard_path`：任一路径段为 `confirmation` 或 `sealed\d*`；
   - 驱动所列输入的禁用片段（`label`、`scenario`、`sealed`、`confirmation` 等）。

   留出缓存和账本的目录名需要避开这些片段，否则真实运行会在配置阶段或读取时被拒。已绑模块不改；是否调整驱动的片段表，请裁定。
3. **授权 split 名。** 真实模式的 split 名取自配置项 `authorized_split`：不能是 `dev`、`train`、`synthetic`，并且必须与留出缓存和账本表头里的 split 一致。CL131 缓存 CLI 只认 `dev`、`train`、`synthetic`，因此留出缓存的 split 名怎么产生，属于构建侧的事项。
4. **配置阶段读交接物的字节。** 裁定 2 写的是"只核摘要"。驱动在配置阶段读出三份真实交接物的字节来算摘要，但不解码。如果算摘要也只能放到前提全部核过之后，请指出。
5. **提交检查。** 本报告附了 claims 段，我用自己写的预检（`tools/claims_precheck.py`）核过每一行。但 commit_gate v6 在哪里、怎么运行，我不知道，也没有去搜，所以报告旁暂时没有 CLAIMS 回执。请告知 commit_gate v6 的位置，或由审核方代跑。

## 5 SSH 调用（都经包装器，每次先 `nvidia-smi` 与 `free -g`）

| # | 内容 | 结果 |
| --- | --- | --- |
| 6187、6188 | 只读探查（冻结副本、缓存与账本布局） | rc 0 |
| 6190 | r2 落盘与 P0 | rc 0 [C38] |
| 6191 | 载入器对照，后台启动 | rc 0 |
| 6192 | P8、流拒绝、r1 轨迹的 P1 v2 | rc 0 [C39] |
| 6193 | 等载入器对照结束（上限 40 min） | rc 0 |
| 6197 | 驱动演练，后台启动 | rc 0 [C40] |
| 6198 | 等演练结束（上限 40 min） | rc 0 |
| 6201 | 运行后检查与比对 | rc 0（其中 cmpneg 失败）[C41] |
| 6203 | `cmpneg_02` | rc 0 [C42] |

其间的 #6189、6194–6196、6199、6200、6202 不是本任务的调用：#6189、6202 属于 CL829，#6194–6196 属于 CL999B，其余没有打开。

241 上的写入都在 `/home/thsxw/cl999_glue_rehearsal/r2` 内。r1 只读了已存轨迹，没有写入。没有用 sudo，没有碰别人的进程。

## 6 文件

- **被验代码：**
  - `apply_heldout_r2.py`
  - `load_heldout.py`
- **计划与说明：**
  - `ACCEPTANCE_PLAN_CL999A_SUPP01.md`
  - `WALKTHROUGH_CL999A_SUPP01.md`（444bd173）[C43]
  - `records/PLAN_SUPP01_SHA256.txt`
- **检查工具：**
  - `tools/acceptance_checks_02.py`（a5b18b13）[C44]
  - `tools/loader_controls.py`（af76f5db）[C45]
  - `tools/cmpneg_02.py`
  - `tools/prep_rehearsal_inputs_02.py`
  - `tools/make_launch_02.py`
  - `tools/claims_precheck.py`
  - `tools/summarize_compare.py`
  - `tools/syntax_check_03.py`、`_04.py`
- **241 脚本：** `launch/r2_a`–`r2_i`（摘要写在 `SHA256SUMS_CL999A_SUPP01.txt`）。
- **记录：** `records/ssh_<n>_stdout.txt` 与 `meta.json`，覆盖上表每一次调用；`records/step0_supp01_local.txt`。

P1 期的文件一个没改。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999A.md | 66e8f4eea71304ed06e79f684a3695f67ce064a0136eef820921743376586e4f
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_01_CL999A.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A.md | 1dd84eb0d1d4b4da92f09cd69e67e8a2a988ee93c85d67a02b27d63d2183bf8a
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\ACCEPTANCE_PLAN_CL999A_SUPP01.md | 9926007fb58537593c4b8d41f84013095f174f1b531e8dedc80fcb7bed8dfd5c
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\PLAN_SUPP01_SHA256.txt | 17 | contains "recorded 2026-12-07T00:40:19+0800 before the first run"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\meta.json | 4 | contains "2026-12-07T00:40:28+08:00"
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261006", "unequal": \[\] | exactly 1
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261007", "unequal": \[\] | exactly 1
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | regex "positive": "PASS", "required_by_ruling_all_identical": true, .*"system": "20261008", "unequal": \[\] | exactly 1
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | 12 | contains "{"all_refused": true"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6193_10.4.42.241\stdout.txt | 13 | contains "LOADER_CONTROLS PASS"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\stdout.txt | 10 | contains "RC: 0"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6198_10.4.42.241\stdout.txt | 12 | contains ""expected_rows":2915,"missing":0,"observed_duplicates":0,"observed_rows":2915,"unexpected":0},"exit_status":0,"merged_bit":1"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 27 | contains "COMPARE02 PASS"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 38 | contains "COMPARE02 PASS"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 7 | contains "CHECK p1v2 PASS"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 12 | contains "CHECK p1v2 PASS"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6176_stdout.txt | 7 | contains "CHECK p1 FAIL"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 7 | contains "CHECK p8 PASS"
C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | regex "approval_draft_digest_one_hex": \{"error_last_line": "Refused: approval draft digest is not the signed 816d8a18", "handoff_open_counts": \{[^}]*bin": 0, [^}]*bin": 0, [^}]*bin": 0\}, "opens_under_store_or_asset_dirs": \[\] | exactly 1
C23 | sha | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | 52 | contains "code files: 35 (expected 35)"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | 58 | contains "CHECK p0 PASS"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 9 | contains "CHECK p2 PASS"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 11 | contains "CHECK p3 PASS"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\stdout.txt | 9 | contains "CHECK stream PASS"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 13 | contains "CHECK p4 PASS"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 15 | contains "CHECK p5 PASS"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6203_10.4.42.241\stdout.txt | 8 | contains "CHECK cmpneg_02 PASS"
C32 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\stdout.txt | regex ^same as r1: | exactly 3
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\stdout.txt | 16 | contains "exit 1"
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\cmpneg_02.py | 1308d897b0a64709bdace8127f2f3e9ef6c940db2e315b6315e243d711502a5c
C35 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\summarize_compare.py | de90522f3f440879a14ac884e1b21fbb878009e3704b6c08f7afc2563020300b
C36 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_g_wait_controls_241.sh | f5df8fd76969e299d8f0820e8d3f8d0ac02b474208ab3083d75420018f42709d
C37 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\launch\r2_h_wait_run_241.sh | 72dcc57555660f3b7bc934294220b4a7c98f52262566ec32b7f0ba310d470f6b
C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6190_10.4.42.241\meta.json | 5 | contains "f401a2ab7f34ff911362ab7fc5e4462d4d19251b612cb74f3e573cafbd215a11"
C39 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6192_10.4.42.241\meta.json | 5 | contains "48c6d490d20c22699bd5a7abaeefdc7d1fddfa99cceb3e6659e727663af4d8df"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6197_10.4.42.241\meta.json | 5 | contains "33ad7c2f8b3d3160009729bdb41edc6cbfb6db7c129df376da9dcea6f155567e"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6201_10.4.42.241\meta.json | 5 | contains "41dc328a808a4d13ad39225ce908dbf4e6c66c0fd99cac0889d5c43fa5dbce69"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6203_10.4.42.241\meta.json | 5 | contains "6f83a9947b5c7ef5e15bad7b80f27a517eeebaad223a8c4dcce934574ed055df"
C43 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\WALKTHROUGH_CL999A_SUPP01.md | 444bd1736c89e85b56ecdbc5c8a3925112beb4ba4fcb6dd2d1a51469c3abe7c4
C44 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\acceptance_checks_02.py | a5b18b134348068d5338cd13dff405b93c032365da027ae1e3e746b3626a5754
C45 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\tools\loader_controls.py | af76f5db7af1ed65db664a7b40480d4c27e3cd0ff3d16d126503b8f32251723e
N01 | nocode | executor report: outcome, how each ruling is implemented, acceptance rows, own-tool failures and slips, items for ruling, SSH list and file list
```
