# CROSS-REVIEW PACKET v6 — CL108: cross-family review before freezing v3 (repacked training roots)

All paths are relative to the project root `task-5/`. Section A was written by the forwarding agent and states facts only. Each fact names its source file. Section B holds the material under review. Full attachments are pasted byte-for-byte, with the SHA-256 in each heading. Excerpts carry the file's line numbers as a `NNNNN| ` prefix on each line; that prefix is the only change made to them. Section C holds the questions.

Most source documents are written in Chinese. They are attached unchanged.

## A. Background (facts only, each with its source)

1. **Project.** The project is formal AutoBot training on full nuPlan, as stated by the user in `cl108_cross_review/PROMPT_CL108_cross_review_v3_local.md` line 15. It uses 20 training roots and 705,832 samples (`cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` lines 76 and 78; `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md` line 104).
2. **Why repack.** The data disk `/mnt/disk1` is rotational (ROTA 1). Sequential read is 240.89 MB/s. The training read path reaches only 22.6 samples/s with workers 0 and 29.8 samples/s with workers 2, because it reads samples in random order (`plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md` line 3).
3. **What the repack changes.** Each root's `0.h5` is rewritten in training read order. Content is meant to be equivalent; physical layout and whole-file SHA change (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` lines 9–24).
4. **New run, no resume.** Training restarts from scratch: no parent, no F8② resume, and no checkpoint from the old run `formal-s20261006-main` (`FORMAL_RUN_APPLICATION_v3_DRAFT.md` lines 5–7 and 106).
5. **Per-root content check.** Each root was checked with `verify_repack.py --root`. All 20 roots show `passed=true` and `problem_count=0` (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` lines 18, 37, 77).
6. **Order evidence comes in three rings.** The addendum gives each ring its own stated scope (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` §5, lines 72–78):
   - **Ring ① — precheck `--order-only`.** It ran once, at 2026-11-06 23:14:22 CST, in the precheck of the rest phase. It read only the original `file_list` inputs and replayed 705,832 rows with seed 20261006 against the old manifest (`a5a28b88…`), finding 0 mismatches. Output `order_only.jsonl` has SHA-256 `5aa2b4b5…`. It read none of the new files. The `order_only_same_inputs` entry in each root's done record is a copy of this one result: all 20 have the same `output_sha256`. They are not per-root re-checks (line 76).
   - **Ring ② — per-root `verify --root`.** It checks that the new `file_list.pkl` keeps the old keys and key order (`verify_repack.py` lines 160–161), and that the data content is equivalent. It does not go through the formal training read path (line 77).
   - **Ring ③ — sequence identity on the formal read path.** This means building the 705,832 `(root_id, h5_name, record_key)` rows with the v3 config and the rev10 read path, then comparing them row by row with the old manifest. It is **pending the prerun** (`job_prerun.py`, `PRERUN_REQUEST_DRAFT.md`) and has not run (line 78).
   - No full post-repack order check of the new files on the training read path has been run yet.
7. **Pilot (root 0007).** The repacked file read at 146.70 samples/s against 37.30 samples/s for the original. Each run read 20,000 samples, with workers 2, batch 128, in request order. The pilot's `--root` check found 0 problems and its `--order-only` passed on 705,832 rows (`cl104_repack/REPORT_CL106r2.md` lines 11–17).
8. **Rest phase and ledger.** The rest phase ended `completed_verified` at 2026-11-07 21:14:59 CST (server time). The local copy of `terminal.json` has SHA-256 `28cf6e12…` (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` lines 66–69). All 20 roots are COMMITTED in the ledger. COMMITTED means the space is settled, not that the data is accepted (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` line 28).
9. **HDF5 versions.** The server ran repack and verify on HDF5 2.0.0, as read through h5py and recorded in verify's `hdf5_version` field. Local tests used HDF5 1.10.7 (WSL, h5py 3.6.0, numpy 1.21.5) and cover logic only (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` line 24).

### A.10 The user's existing rulings

**(i) Repack ruling, full original text** (`plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`, SHA-256 cca4c20341a177d267362f0cacffa664644600b3c62d0a0ad312b73ed1edddd1):

```markdown
# 用户裁定原文：2026-11-06 11:57（UTC+08:00），按训练顺序重写 H5、从头跑、账本、等价核对

- 背景：I/O 诊断（cl102_postrun/IO_DIAG_FETCH_REPORT_02.md）：/mnt/disk1 为机械盘（ROTA 1）；顺序读 240.89 MB/s；训练路径随机取样 22.6（w0）/29.8（w2）样本/秒。审查方提出四点：①按训练顺序重写 H5（样本、顺序、字节不变）；②从头跑；③恢复账本服务并为新数据申请 H5 额度；④逐 group/dataset 字节等价核对并补冻结等价登记。
- 用户原文（逐字）：

我支持按训练顺序重写 H5、从头跑，账本以及等价核对。这四点我都同意，可以推进
```

The user's verbatim words, from line 5 of that file, translate as: "I support rewriting the H5 in training order, running from scratch, the ledger, and the equivalence check. I agree with all four points; they can go ahead."

No local file holds the user's own words for rulings (ii)–(iv) below. Each is quoted verbatim from the document that records it.

**(ii) B.2, option a: a new root table.** Recorded in `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md` line 18:
> 用户本日对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建。

Gloss: the user ruled option a for B.2. The root table, the root-table binding in `run_formal.py` and `exp_name` change, and the run name, deploy directory and write domain are all new.

**(iii) Ledger/acceptance pair and basis.** Recorded in `FORMAL_RUN_APPLICATION_v3_DRAFT.md` line 110:
> 账本状态与验收状态的配对（2026-11-07 已裁定）。 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 仍指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。…

Gloss: all 20 new roots are written as (ledger COMMITTED, acceptance COMMITTED). `basis` points to the signed equivalence addendum. The pair check at run_t8.py:191 is unchanged. The same ruling is also recorded in `cl107_formal_v3/REPORT_CL107.md` line 94.

**(iv) `load_num_workers` 2 → 4, to be confirmed by prerun measurement.** Recorded in `cl107_formal_v3/PROMPT_CL107_formal_v3_local.md` line 7:
> 用户 11-07 10:16 另行同意：`load_num_workers` 由 2 改为 4，并在预跑中测量确认。

The same change is recorded in `FORMAL_RUN_APPLICATION_v3_DRAFT.md` lines 17 and 27.

**(v) Writing rule for the order evidence.** The user has ruled that the order evidence is written as the three rings of addendum §5, with ring ③ "pending prerun". It must not be described as a full post-repack order check. This rule is given in the user's instruction for this packet.

## B. Material under review

### B1. `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` (full text, SHA-256 fe2e2a427da182f8ef48a99deaa911e0b2f8245af7f982f4f47890c9650e69d8)

```markdown
# 冻结等价补充 v0（草稿，2026-11-07，未签字）

本补充附于 `plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md`（`ea217f1d…`），说明重排后的 20 个训练根与原冻结根之间的对应关系。它只汇总已有证据，不改变原冻结记录，也不构成对新根的任何认可。本稿是草稿，签字栏空着。

依据：裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；正式申请 v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（`943b222c…`）；重排工具 `cl104_repack/FINAL_SHA_CL104r2.txt`（`9834d109…`）与 `cl104_repack/FINAL_SHA_CL106r2.txt`（`479f4f14…`）；旧运行 `sample_manifest.jsonl`（`a5a28b88…`，只用其 SHA）。

按用户 2026-11-07 对 B.2 的裁定，本补充签字后的版本 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 将成为 `T8_ROOTS_V3.json` 中每根的验收依据（`basis`）。它由正式 v3 启动以只读方式部署到 `P/code/task_CL107_formal_v3/frozen/`，路径和 SHA 都受绑定。签字之前，根表中的 `basis` SHA 是占位值，不得冻结。这是本稿和 v3 根表中唯一的占位。

## 1. 等价的定义

一个新根与对应的旧根「等价」，指下面四条同时成立：

1. HDF5 组的集合与组名（键）相同。
2. 每个数据集的 dtype、shape 和数据字节都相同。
3. 根组的 attrs 相同。
4. `file_list.pkl` 的键和键顺序相同。每行只有 `h5_path` 不同，从旧目录 `P/data/h5/<root_id>/0.h5` 改成新目录 `P/data/h5_trainorder/<root_id>/0.h5`。

这四条由 `verify_repack.py`（`9a38222f…`）逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d15…`）只改 `h5_path`，保留 `file_list.pkl` 的键和键顺序。

## 2. 不等价之处（披露）

1. **物理布局和整文件 SHA 不同。** 新 `0.h5` 按训练读取顺序重排，整文件字节和 SHA-256 都与旧文件不同。所以 `artifact_sha256` 需要一张新旧映射表（第 4 节）；旧值仍是 application v2 中 `train_roots[*].artifact_sha256` 的值。`file_list.pkl` 也因为 `h5_path` 改变而有新的 SHA。
2. **小数据集的存放位置有偏移。** 小于 2,048 B 的数据集由 HDF5 的小数据聚合器放置，可能离本样本的大数据有一段距离。这里只报告偏移量（count、max、p99、median，单位 MiB），不作判定。它只是存放位置不同，数值没有差别。20 根中最大的 max 是 52.64 MiB（根 0006-r2）。
3. **HDF5 版本不同。** 服务器上重排和 verify 用的是 HDF5 2.0.0（verify 输出的 `hdf5_version` 字段）。本机测试用的是 HDF5 1.10.7（WSL，h5py 3.6.0，numpy 1.21.5）。本机测试只覆盖逻辑，不能代替服务器上的结果。

## 3. 账本口径

账本中的 COMMITTED 只表示这块空间已结算，不表示数据已被认可。每根的 done 记录也写着 `"ledger": "COMMITTED (space only, not data acceptance)"`。

## 4. 等价表

逐根的表由 `make_addendum.py`（`74648398…`）生成，只读取 `cl104_repack/evidence/` 下的状态读取证据。每个文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；旧 SHA 必须与 application v2 逐一相等，否则脚本停下，什么也不写。

- `EQUIVALENCE_TABLE.json`（本轮生成：`473776f77c8e4c72eb799fd37721074392918e8c27e1a617518722b28cdcc3f0`）
- `EQUIVALENCE_TABLE.md`（本轮生成：`526738ecb0cfec7c3d328faa522befb0ff53b2a5098844e2a996a04494f4f6a6`）

本轮状态：20 根全部已填（0007 来自 pilot，其余来自剩余阶段），没有待填。依据截至剩余阶段 read_05。20 根都满足：verify `passed=true`、`problem_count=0`、同输入 order-only `passed=true`、`u_before_close = u_after_close`。服务器 HDF5 都是 2.0.0，committed 合计 481,355,632,640 B。

每根的原依据（v2 根表 `T8_ROOTS_FINAL.json`，`8b6c1a8a…`，中该根的 basis）也写在等价表里：18 根是 BATCH_RECEIPT 或 D_PARENT_RECEIPT，0001 和 0008 是 ACCEPTANCE_*.json。

| 根 | 原依据路径 | 原依据 SHA-256 | 注 |
|---|---|---|---|
| train-s02-batch-0001-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json` | `2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85` | 原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| train-s02-batch-0002-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json` | `c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2` |  |
| train-s02-batch-0003-autobot-full-r2 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json` | `1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725` |  |
| train-s02-batch-0004-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json` | `6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8` |  |
| train-s02-batch-0005-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json` | `1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4` |  |
| train-s02-batch-0006-autobot-full-r2 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json` | `a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172` |  |
| train-s02-batch-0007-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json` | `2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899` |  |
| train-s02-batch-0008-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json` | `e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d` | 原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| train-s02-batch-0009-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json` | `d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba` |  |
| train-s02-batch-0010-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json` | `acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4` |  |
| train-s02-batch-0011-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json` | `c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b` |  |
| train-s02-batch-0012-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json` | `2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7` |  |
| train-s02-batch-0013-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json` | `f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5` |  |
| train-s02-batch-0014-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json` | `970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db` |  |
| train-s02-batch-0015-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json` | `c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280` |  |
| train-s02-batch-0016-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json` | `c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f` |  |
| train-s02-batch-0017-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json` | `122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064` |  |
| train-s02-batch-0018-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json` | `06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6` |  |
| train-s02-batch-0019-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json` | `15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78` |  |
| train-s02-batch-0020-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json` | `f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7` |  |

## 5. 剩余阶段终态与顺序证据

**剩余阶段终态：** `completed_verified`。
- 服务器路径：`P/code/task_CL106_repack_rest_s01/job/terminal.json`
- 本地证据：`cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/ee974d2665995e3d_terminal.json`，SHA-256 `28cf6e1207a0d6c1c7da2f4484a41e31ce117b00b821061887b7cad99751c99a`
- 服务器时间：2026-11-07 21:14:59 CST
- 读取这份证据的是 rest 状态读取 read_05，其 `rows.jsonl` 的 SHA 为 `4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d`。

**顺序证据分三环，各自的范围如下。每一环只证明它那一栏写的范围；第 ③ 环要等预跑。**

| 环 | 内容 | 证据 | 范围 |
|---|---|---|---|
| ① 预检 `--order-only` | 2026-11-06 23:14:22 CST，剩余阶段预检时运行一次。只读原始的 `file_list`，按 seed 20261006 重放 705,832 行，与旧 manifest（`a5a28b88…`）对比，0 处不一致 | `order_only.jsonl` `5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543` | 只覆盖原始输入，不读任何新文件。各根 done 记录中的 `order_only_same_inputs` 都是这一次结果的副本（20 根的 `output_sha256` 都是 `5aa2b4b5…`），不是逐根重新核对 |
| ② 各根 `verify --root` | 核对新 `file_list.pkl` 的键和键顺序与原来相同（`verify_repack.py` 第 160–161 行：`list(new_list) != list(old_list)` 就记一处问题）。20 根都是 `passed=true`、`problem_count=0` | 各根的 verify 输出，见第 4 节和等价表 | 只核对 `file_list` 的键与键顺序，以及数据内容的等价，不经过正式训练的读取路径 |
| ③ 正式读取路径上的序列身份 | 用 v3 配置和 rev10 读取路径构建 705,832 行，与旧 manifest 逐行比较 `(root_id, h5_name, record_key)` | 待预跑（`job_prerun.py`，见 `PRERUN_REQUEST_DRAFT.md`） | 待预跑 |

## 6. 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 用户 | | |
| 审查方 | | |
```

### B2. `cl107_formal_v3/EQUIVALENCE_TABLE.md` (full text, SHA-256 526738ecb0cfec7c3d328faa522befb0ff53b2a5098844e2a996a04494f4f6a6)

```markdown
# 冻结等价表（由 make_addendum.py 生成，草稿，不是验收）

生成依据：application v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3）；证据目录 8 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 20 根，待填 0 根。

| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | `train-s02-batch-0001-autobot-full` | 15772 | `0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486` | `80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6` | `29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd` | `afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861` | True / 0 | True | 236580 / 22.74 / 1.3 / 1.526e-05 | 10747768832 / 10747768832 | 10756526080 | `38c461be8f734afea03d5d11f7b188cf` / `2ac9008374584d85a472e2d6ac06e1a3` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json` (`2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85`)；原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| 1 | `train-s02-batch-0002-autobot-full` | 37292 | `38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947` | `72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae` | `330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e` | `ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95` | True / 0 | True | 559380 / 11.77 / 1.3 / 1.526e-05 | 25413627904 / 25413627904 | 25432616960 | `e724ea167c754cfaaf360b8f39f43d77` / `99af2a7d3dd0466b987a275402adbece` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json` (`c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2`) |
| 2 | `train-s02-batch-0003-autobot-full-r2` | 37194 | `60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf` | `2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5` | `76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee` | `417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e` | True / 0 | True | 557910 / 15.6 / 1.3 / 1.526e-05 | 25346850816 / 25346850816 | 25365155840 | `76472d646b864801bfa853daa8db5500` / `05a65dd4366943bca270137d321d240b` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json` (`1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725`) |
| 3 | `train-s02-batch-0004-autobot-full` | 33900 | `19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8` | `012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e` | `74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e` | `32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d` | True / 0 | True | 508500 / 29.89 / 1.3 / 1.526e-05 | 23100903424 / 23100903424 | 23117455360 | `f78ba5584254467596347cc0cb9e8721` / `4ffcc40d9eb147b4a306641f88967b80` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json` (`6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8`) |
| 4 | `train-s02-batch-0005-autobot-full` | 34287 | `12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d` | `ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643` | `0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e` | `4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58` | True / 0 | True | 514305 / 11.05 / 1.3 / 1.526e-05 | 23364616192 / 23364616192 | 23382786048 | `3d8f55eb9e9a4aee9ad30a8d732e4602` / `ec9311159bdb4c3aa9d18e42659ed1b8` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json` (`1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4`) |
| 5 | `train-s02-batch-0006-autobot-full-r2` | 41600 | `6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f` | `ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468` | `3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4` | `d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980` | True / 0 | True | 624000 / 52.64 / 1.3 / 1.526e-05 | 28349108224 / 28349108224 | 28371779584 | `a26b2c56a5ab43c78d2476b92514be99` / `102dff4cc3c54804b47495b9b60324ef` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json` (`a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172`) |
| 6 | `train-s02-batch-0007-autobot-full` | 38063 | `5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd` | `c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af` | `49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354` | `de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770` | True / 0 | True | 570945 / 11.29 / 1.3 / 1.526e-05 | 25938993152 / 25938993152 | 25958170624 | `507669f9926d45b5b1c224bbf33d6279` / `922b677799dc4b92990259b9e6ba3d90` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json` (`2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899`) |
| 7 | `train-s02-batch-0008-autobot-full` | 33590 | `1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68` | `2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22` | `8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace` | `844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3` | True / 0 | True | 503850 / 24.05 / 1.3 / 1.526e-05 | 22889660416 / 22889660416 | 22905294848 | `68bd31e30de34eed8d801648f2bb77fb` / `0568e34dccc444a6bde9912c217fd33e` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json` (`e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d`)；原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| 8 | `train-s02-batch-0009-autobot-full` | 35485 | `2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15` | `285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e` | `6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3` | `2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f` | True / 0 | True | 532275 / 19.5 / 1.3 / 1.526e-05 | 24180916224 / 24180916224 | 24198602752 | `a52a069a4d264ab08936d9b42139603a` / `ceea42b74c474fcd8fa86a00e62bef1e` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json` (`d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba`) |
| 9 | `train-s02-batch-0010-autobot-full` | 35179 | `1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936` | `f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129` | `30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd` | `2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785` | True / 0 | True | 527685 / 20.82 / 1.3 / 1.526e-05 | 23972409344 / 23972409344 | 23990845440 | `68c469d8f2584f8496f27355c1b34e2f` / `e1b8c335cb0c4eea9c236b5cb1dae3e8` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json` (`acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4`) |
| 10 | `train-s02-batch-0011-autobot-full` | 34902 | `9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3` | `1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31` | `ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd` | `1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97` | True / 0 | True | 523530 / 33.23 / 1.3 / 1.526e-05 | 23783657472 / 23783657472 | 23800254464 | `6ed040b806114cf58acbea01901bdf3e` / `73b4be0e354443558009e67852d61d80` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json` (`c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b`) |
| 11 | `train-s02-batch-0012-autobot-full` | 35005 | `a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335` | `9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46` | `33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95` | `b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c` | True / 0 | True | 525075 / 31.84 / 1.3 / 1.526e-05 | 23853830144 / 23853830144 | 23871201280 | `88c563a23f6e42f3a78fe44a8af4c3c4` / `cf89fa6c5cf043b7b61c3760b276975a` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json` (`2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7`) |
| 12 | `train-s02-batch-0013-autobot-full` | 33947 | `fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08` | `d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd` | `c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927` | `89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8` | True / 0 | True | 509205 / 26 / 1.3 / 1.526e-05 | 23132938240 / 23132938240 | 23149350912 | `15eb1d56c350496bb48cefcbe5d74436` / `da1e0d18ea724ded83f462f0f488ee23` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json` (`f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5`) |
| 13 | `train-s02-batch-0014-autobot-full` | 35426 | `45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699` | `2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49` | `0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8` | `a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb` | True / 0 | True | 531390 / 19.5 / 1.3 / 1.526e-05 | 24140693504 / 24140693504 | 24158142464 | `7d6def9bb77f452394a4ecef092a030b` / `708252d39eb143eeb6eae5ba54b477cb` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json` (`970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db`) |
| 14 | `train-s02-batch-0015-autobot-full` | 43764 | `d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426` | `7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc` | `b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01` | `6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc` | True / 0 | True | 656460 / 17.55 / 1.3 / 1.526e-05 | 29823639552 / 29823639552 | 29847076864 | `c186858950a84941a37e0c6257091dbe` / `451f232756eb4769a7cdbc246183fa0b` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json` (`c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280`) |
| 15 | `train-s02-batch-0016-autobot-full` | 31464 | `2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d` | `02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e` | `3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947` | `fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994` | True / 0 | True | 471960 / 18.21 / 1.3 / 1.526e-05 | 21441007616 / 21441007616 | 21455101952 | `5dde4ce7d41f4b0fbb1839c3f1a98ceb` / `8ced0c5c3c6f4754a07a76da4658baf5` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json` (`c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f`) |
| 16 | `train-s02-batch-0017-autobot-full` | 42567 | `28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b` | `c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13` | `e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9` | `1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c` | True / 0 | True | 638505 / 34.31 / 1.3 / 1.526e-05 | 29008015360 / 29008015360 | 29031796736 | `fca064ec80f442bc81104b62acc242f2` / `39fce0e7faea487fb90a38eea971dd2a` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json` (`122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064`) |
| 17 | `train-s02-batch-0018-autobot-full` | 37754 | `94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d` | `6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0` | `cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6` | `548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469` | True / 0 | True | 566310 / 10.48 / 1.3 / 1.526e-05 | 25728450560 / 25728450560 | 25748590592 | `c7526d067fbe4c21962fc57ecb061e04` / `b9d20b25fab8427db55c908ec35764f7` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json` (`06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6`) |
| 18 | `train-s02-batch-0019-autobot-full` | 37185 | `fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c` | `98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50` | `c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8` | `d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8` | True / 0 | True | 557775 / 40.63 / 1.3 / 1.526e-05 | 25340723200 / 25340723200 | 25360031744 | `6f6f3907f90b4f8f9ade0d84661f3f4a` / `1476bcbaa311449b8d349f057e9e8d35` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json` (`15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78`) |
| 19 | `train-s02-batch-0020-autobot-full` | 31456 | `7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37` | `4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544` | `9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee` | `03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52` | True / 0 | True | 471840 / 16.25 / 1.3 / 1.526e-05 | 21435568128 / 21435568128 | 21454852096 | `e7b74c46fd2f421cbe702cc076d1cc9d` / `6d877bfd093f47759db94ebbde3fb2a9` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json` (`f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7`) |

## 证据文件

| root_id | done | verify | rows |
|---|---|---|---|
| `train-s02-batch-0001-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json` (`37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl` (`3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0002-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json` (`62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl` (`832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0003-autobot-full-r2` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json` (`534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl` (`d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0004-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json` (`3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl` (`af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0005-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json` (`183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl` (`411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0006-autobot-full-r2` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json` (`782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl` (`92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0007-autobot-full` | `cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json` (`1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475`) | `cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl` (`a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8`) | `cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/4d4e9fd00f10aa07_rows.jsonl` (`4eb77973f37f0669bb28d3dffac81a92329d716c56e5efdd52933c37b85cc3c2`) |
| `train-s02-batch-0008-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json` (`75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl` (`a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0009-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json` (`5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl` (`342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0010-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json` (`db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl` (`46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0011-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json` (`125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl` (`2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0012-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json` (`e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl` (`4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0013-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json` (`4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl` (`261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33`) | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0`) |
| `train-s02-batch-0014-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json` (`e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl` (`aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710`) |
| `train-s02-batch-0015-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json` (`9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl` (`bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710`) |
| `train-s02-batch-0016-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json` (`a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba`) | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl` (`d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d`) | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710`) |
| `train-s02-batch-0017-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json` (`006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979`) | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl` (`a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2`) | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05`) |
| `train-s02-batch-0018-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json` (`f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29`) | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl` (`08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77`) | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05`) |
| `train-s02-batch-0019-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json` (`a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457`) | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl` (`40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7`) | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d`) |
| `train-s02-batch-0020-autobot-full` | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json` (`bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d`) | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl` (`209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f`) | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl` (`4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d`) |

## 待填

（无）

账本 COMMITTED 只代表空间，不代表数据验收。small_data_drift 是小数据集存放位置的偏移，只报告。
```

### B3. `cl107_formal_v3/make_addendum.py` (full text, SHA-256 74648398b1d9c69ff8f8fde57e40d1d0e5b59da6ff5b564c9105c94f73ef61a8)

```python
# -*- coding: utf-8 -*-
"""CL107 part A: the freeze equivalence table, built only from the repack status evidence already on this machine.

Reads, for each evidence directory (.../read_NN/attempt_NN/files), its FILE_NAME_MAP.json, and through it the done records,
the verify outputs and rows.jsonl the status reads saved; every saved file is checked against the SHA-256 and size the map
gives before it is used.  The old 0.h5 SHA of every root must equal train_roots[*].artifact_sha256 of the formal application
v2, or the script stops and writes nothing.  Each row also carries the root's original basis (原依据) from the v2 roots table
T8_ROOTS_FINAL.json (SHA-checked): basis path and SHA, and for a CLOSED_RESIDUAL root accepted by ruling the fixed note.  A root with no done record is written as 待填 with the reason; nothing is guessed.
Rerun after the rest phase ends to fill the rest.  Local only: no server, no H5 read.

usage: python -B make_addendum.py [--evidence DIR ...] [--application PATH --application-sha SHA] [--roots-table PATH --roots-sha SHA] [--out DIR]
exit: 0 table written; 3 stopped (a binding or a check failed; nothing written)."""
import argparse
import glob
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
APPLICATION_REL = 'cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md'
APPLICATION_SHA = '943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3'
ROOTS_TABLE_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'  # read for each root's original basis (原依据)
ROOTS_TABLE_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8_ROOTS_FINAL.json, what each done record binds
OLD_MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'  # formal-s20261006-main sample_manifest.jsonl
EVIDENCE_GLOBS = ('cl104_repack/evidence/repack_status_pilot/read_*/attempt_*/files',
                  'cl104_repack/evidence/repack_status_rest/read_*/attempt_*/files')
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
NEW_BASE = P + '/data/h5_trainorder/'
PENDING = '待填'
CLOSED_RESIDUAL_NOTE = '原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件'
SCHEMA = 'cl107-equivalence-table-v0'


class Stop(Exception):
    pass


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def read_json_lines(path):
    with open(path, 'rb') as fh:
        return [json.loads(line) for line in fh.read().decode('utf-8').splitlines() if line.strip()]


def application_roots(path, want_sha):
    """train_roots[i].{root_id,artifact_sha256,h_count} from the a3 table of the application text, in its order."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('application %s SHA %s, bound %s' % (path, got, want_sha))
    cells = {}
    pat = re.compile(r'^\| `\[(\d+)\]\.(root_id|artifact_sha256|h_count)` \| `(.*)` \|\s*$')
    with open(path, 'rb') as fh:
        for line in fh.read().decode('utf-8').splitlines():
            m = pat.match(line)
            if m:
                key = (int(m.group(1)), m.group(2))
                if key in cells:
                    raise Stop('application: %s[%d] written twice' % (m.group(2), key[0]))
                cells[key] = json.loads(m.group(3))
    n = 1 + max([i for i, _ in cells] or [-1])
    roots = []
    for i in range(n):
        try:
            roots.append({'index': i, 'root_id': cells[(i, 'root_id')], 'artifact_sha256': cells[(i, 'artifact_sha256')], 'h_count': cells[(i, 'h_count')]})
        except KeyError as exc:
            raise Stop('application: train_roots[%d] lacks %s' % (i, exc.args[0][1]))
    if not roots:
        raise Stop('application: no train_roots rows found')
    return roots


def original_bases(path, want_sha):
    """root_id -> the v2 roots table's basis for that root (原依据), with the states it was taken under."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('roots table %s SHA %s, bound %s' % (path, got, want_sha))
    with open(path, 'rb') as fh:
        doc = json.loads(fh.read().decode('utf-8'))
    out = {}
    for r in doc['roots']:
        basis = r.get('basis') or {}
        row = {'path': basis.get('path'), 'sha256': basis.get('sha256'), 'basis_kind': r.get('basis_kind'), 'ledger_state': r.get('ledger_state'),
               'acceptance_state': r.get('acceptance_state')}
        if (r.get('ledger_state'), r.get('acceptance_state')) == ('CLOSED_RESIDUAL', 'ACCEPTED'):
            row['note'] = CLOSED_RESIDUAL_NOTE
        out[r['root_id']] = row
    return out


def default_evidence():
    found = []
    for pattern in EVIDENCE_GLOBS:
        found += sorted(glob.glob(os.path.join(T5, pattern)))
    return found


class Evidence:
    """One files/ directory: every map entry is checked before use."""

    def __init__(self, files_dir):
        self.dir = os.path.abspath(files_dir)
        self.map_path = os.path.join(self.dir, 'FILE_NAME_MAP.json')
        with open(self.map_path, 'rb') as fh:
            self.map = json.loads(fh.read().decode('utf-8'))
        self.map_sha = sha_file(self.map_path)
        self.checked = {}
        for remote, spec in sorted(self.map.items()):
            local = os.path.join(self.dir, spec['saved_name'])
            if os.path.basename(spec['saved_name']) != spec['saved_name']:
                raise Stop('%s: saved name %r is not a plain file name' % (self.map_path, spec['saved_name']))
            if not os.path.isfile(local):
                raise Stop('%s: %s is listed but missing' % (self.map_path, spec['saved_name']))
            got, size = sha_file(local), os.path.getsize(local)
            if got != spec['sha256'] or size != spec['size']:
                raise Stop('%s: %s has SHA %s size %d, the map says %s size %d' % (self.map_path, spec['saved_name'], got, size, spec['sha256'], spec['size']))
            self.checked[remote] = {'local': local, 'sha256': got, 'size': size}

    def by_suffix(self, suffix):
        return [(remote, v) for remote, v in self.checked.items() if remote.endswith(suffix)]


def rel(path):
    try:
        return os.path.relpath(path, T5).replace(os.sep, '/')
    except ValueError:
        return path


def collect(evidences):
    done, verify_by_sha, committed, reserved = {}, {}, {}, {}
    for ev in evidences:
        for remote, v in ev.by_suffix('.json'):
            if '/done/' not in remote:
                continue
            rid = os.path.basename(remote)[:-len('.json')]
            prev = done.get(rid)
            if prev and prev['sha256'] != v['sha256']:
                raise Stop('%s: two different done records (%s, %s)' % (rid, prev['local'], v['local']))
            if not prev:
                done[rid] = dict(v, remote=remote)
        for remote, v in ev.by_suffix('.jsonl'):
            if '/verify/' in remote:
                verify_by_sha.setdefault(v['sha256'], dict(v, remote=remote))
            elif remote.endswith('/rows.jsonl'):
                for row in read_json_lines(v['local']):
                    rid = row.get('root_id')
                    if row.get('kind') == 'committed':
                        item = {'row': row, 'file': dict(v, remote=remote)}
                        prev = committed.get(rid)
                        if prev and prev['row'] != row:
                            raise Stop('%s: two different committed rows' % rid)
                        committed.setdefault(rid, item)
                    elif row.get('kind') == 'reserved':
                        reserved.setdefault(rid, row)
    return done, verify_by_sha, committed, reserved


def root_row(app_root, done, verify_by_sha, committed, reserved, original):
    rid = app_root['root_id']
    base = {'root_id': rid, 'h_count': app_root['h_count'], 'old_h5_sha256_application_v2': app_root['artifact_sha256'], 'original_basis': original}
    if rid not in done:
        if rid in committed:
            why = '已 committed（token %s），证据中尚无 done 记录与 verify 输出' % committed[rid]['row'].get('token')
        elif rid in reserved:
            why = '已 reserved（token %s），证据中尚无 committed、done 与 verify' % reserved[rid].get('token')
        else:
            why = '证据中没有该根的任何记录（剩余阶段尚未处理到或尚未读取）'
        return dict(base, status=PENDING, pending_reason=why)
    d_file = done[rid]
    with open(d_file['local'], 'rb') as fh:
        d = json.loads(fh.read().decode('utf-8'))
    problems = []
    if d.get('root_id') != rid:
        problems.append('done root_id %r' % d.get('root_id'))
    if d.get('roots_table_sha256') != ROOTS_TABLE_SHA or d.get('manifest_sha256') != OLD_MANIFEST_SHA:
        problems.append('done binds roots table %s / manifest %s' % (d.get('roots_table_sha256'), d.get('manifest_sha256')))
    v_file = verify_by_sha.get((d.get('verify') or {}).get('output_sha256'))
    if v_file is None:
        problems.append('the verify output bound by the done record (%s) is not in the evidence' % (d.get('verify') or {}).get('output_sha256'))
    if problems:
        raise Stop('%s: %s' % (rid, '; '.join(problems)))
    vrows = read_json_lines(v_file['local'])
    summary = [r for r in vrows if r.get('root_id') == rid and 'old_h5_sha256' in r]
    verdict = [r for r in vrows if r.get('kind') == 'verdict']
    if len(summary) != 1 or len(verdict) != 1:
        raise Stop('%s: verify output has %d summary rows and %d verdict rows' % (rid, len(summary), len(verdict)))
    s, vd = summary[0], verdict[0]
    if s['old_h5_sha256'] != app_root['artifact_sha256']:
        raise Stop('%s: old 0.h5 SHA %s differs from application v2 artifact_sha256 %s' % (rid, s['old_h5_sha256'], app_root['artifact_sha256']))
    if s.get('samples') != app_root['h_count']:
        raise Stop('%s: verify read %r samples, application h_count %d' % (rid, s.get('samples'), app_root['h_count']))
    if s.get('new_h5_sha256') != (d.get('repack') or {}).get('new_h5_sha256'):
        raise Stop('%s: new 0.h5 SHA differs between verify (%s) and the done record (%s)' % (rid, s.get('new_h5_sha256'), (d.get('repack') or {}).get('new_h5_sha256')))
    c = committed.get(rid)
    if c is None or c['row'].get('token') != d.get('token') or (c['row'].get('result') or {}).get('token') != d.get('token'):
        raise Stop('%s: no committed row with the done record token %s' % (rid, d.get('token')))
    new_dir = (c['row'].get('result') or {}).get('path')
    if new_dir != NEW_BASE + rid:
        raise Stop('%s: committed path %r is not %s' % (rid, new_dir, NEW_BASE + rid))
    oo = d.get('order_only_same_inputs') or {}
    occ = d.get('occupancy_close') or {}
    drift = s.get('small_data_drift') or {}
    return dict(base, status='filled',
                old_h5_sha256=s['old_h5_sha256'], new_h5_sha256=s['new_h5_sha256'],
                old_file_list_sha256=s.get('old_file_list_sha256'), new_file_list_sha256=s.get('new_file_list_sha256'),
                new_h5_dir=new_dir, new_train_data_path='data/%s/h5_trainorder' % rid,
                verify_passed=s.get('passed'), verify_verdict_passed=vd.get('passed'), verify_problem_count=s.get('problem_count'),
                order_only_same_inputs_passed=oo.get('passed'), order_only_returncode=oo.get('returncode'), order_only_output_sha256=oo.get('output_sha256'),
                small_data_drift_mib={'count': drift.get('count'), 'max': drift.get('max_mib'), 'p99': drift.get('p99_mib'), 'median': drift.get('median_mib')},
                u_before_close=occ.get('u_before_close'), u_after_close=occ.get('u_after_close'),
                committed_bytes=(c['row'].get('result') or {}).get('committed_bytes'), done_actual_bytes=d.get('actual_bytes'),
                ledger_artifact_id=(c['row'].get('result') or {}).get('artifact_id'), ledger_token=d.get('token'), ledger_note=d.get('ledger'),
                hdf5_version_server=s.get('hdf5_version'),
                evidence={'done': {'path': rel(d_file['local']), 'sha256': d_file['sha256'], 'server_path': d_file['remote']},
                          'verify': {'path': rel(v_file['local']), 'sha256': v_file['sha256'], 'server_path': v_file['remote']},
                          'rows': {'path': rel(c['file']['local']), 'sha256': c['file']['sha256'], 'server_path': c['file']['remote']}})


def fmt(v):
    if v is None:
        return '—'
    if isinstance(v, float):
        return '%.4g' % v
    return str(v)


def markdown(doc):
    out = ['# 冻结等价表（由 make_addendum.py 生成，草稿，不是验收）', '',
           '生成依据：application v2 `%s`（%s）；证据目录 %d 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 %d 根，待填 %d 根。' % (
               doc['application']['path'], doc['application']['sha256'], len(doc['sources']), doc['counts']['filled'], doc['counts']['pending']), '',
           '| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(doc['roots']):
        o = r['original_basis']
        orig = '`%s` (`%s`)%s' % (o['path'], o['sha256'], '；' + o['note'] if o.get('note') else '')
        if r['status'] != 'filled':
            out.append('| %d | `%s` | %d | `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                i, r['root_id'], r['h_count'], r['old_h5_sha256_application_v2'], *([PENDING] * 9), orig))
            continue
        d = r['small_data_drift_mib']
        out.append('| %d | `%s` | %d | `%s` | `%s` | `%s` | `%s` | %s / %s | %s | %s / %s / %s / %s | %s / %s | %s | `%s` / `%s` | %s |' % (
            i, r['root_id'], r['h_count'], r['old_h5_sha256'], r['new_h5_sha256'], r['old_file_list_sha256'], r['new_file_list_sha256'],
            fmt(r['verify_passed']), fmt(r['verify_problem_count']), fmt(r['order_only_same_inputs_passed']),
            fmt(d['count']), fmt(d['max']), fmt(d['p99']), fmt(d['median']), fmt(r['u_before_close']), fmt(r['u_after_close']),
            fmt(r['committed_bytes']), r['ledger_artifact_id'], r['ledger_token'], orig))
    out += ['', '## 证据文件', '', '| root_id | done | verify | rows |', '|---|---|---|---|']
    for r in doc['roots']:
        if r['status'] == 'filled':
            e = r['evidence']
            out.append('| `%s` | `%s` (`%s`) | `%s` (`%s`) | `%s` (`%s`) |' % (r['root_id'], e['done']['path'], e['done']['sha256'], e['verify']['path'], e['verify']['sha256'], e['rows']['path'], e['rows']['sha256']))
    out += ['', '## 待填', '']
    pend = [r for r in doc['roots'] if r['status'] != 'filled']
    out += ['- `%s`：%s' % (r['root_id'], r['pending_reason']) for r in pend] or ['（无）']
    out += ['', '账本 COMMITTED 只代表空间，不代表数据验收。small_data_drift 是小数据集存放位置的偏移，只报告。', '']
    return '\n'.join(out).encode('utf-8')


def build(evidence_dirs, application, application_sha, roots_table, roots_sha):
    app_roots = application_roots(application, application_sha)
    originals = original_bases(roots_table, roots_sha)
    missing = [r['root_id'] for r in app_roots if r['root_id'] not in originals]
    if missing:
        raise Stop('roots missing from the v2 roots table: %s' % missing)
    evidences = [Evidence(d) for d in evidence_dirs]
    done, verify_by_sha, committed, reserved = collect(evidences)
    known = {r['root_id'] for r in app_roots}
    extra = sorted(set(done) - known)
    if extra:
        raise Stop('done records for roots outside application v2: %s' % extra)
    rows = [root_row(r, done, verify_by_sha, committed, reserved, originals[r['root_id']]) for r in app_roots]
    filled = sum(r['status'] == 'filled' for r in rows)
    return {'schema': SCHEMA, 'notice': '草稿：只汇总证据，不是验收；待填项不猜', 'pending_marker': PENDING,
            'application': {'path': rel(application), 'sha256': application_sha},
            'binds': {'roots_table_sha256': ROOTS_TABLE_SHA, 'old_manifest_sha256': OLD_MANIFEST_SHA},
            'original_basis_source': {'path': rel(roots_table), 'sha256': roots_sha},
            'sources': [{'files_dir': rel(e.dir), 'file_name_map_sha256': e.map_sha, 'entries': len(e.map)} for e in evidences],
            'counts': {'roots': len(rows), 'filled': filled, 'pending': len(rows) - filled},
            'v3_freezable': filled == len(rows),
            'roots': rows}


def write_new_or_replace(path, data):
    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        fh.write(data)
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--evidence', nargs='*', default=None)
    ap.add_argument('--application', default=os.path.join(T5, APPLICATION_REL))
    ap.add_argument('--application-sha', default=APPLICATION_SHA)
    ap.add_argument('--roots-table', default=os.path.join(T5, ROOTS_TABLE_REL))
    ap.add_argument('--roots-sha', default=ROOTS_TABLE_SHA)
    ap.add_argument('--out', default=HERE)
    a = ap.parse_args(argv)
    dirs = a.evidence if a.evidence is not None else default_evidence()
    try:
        doc = build(dirs, a.application, a.application_sha, a.roots_table, a.roots_sha)
    except Stop as exc:
        print(json.dumps({'kind': 'stopped', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.json'), data)
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.md'), markdown(doc))
    print(json.dumps({'kind': 'written', 'filled': doc['counts']['filled'], 'pending': doc['counts']['pending'], 'v3_freezable': doc['v3_freezable'],
                      'table_sha256': hashlib.sha256(data).hexdigest()}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

### B4. `cl104_repack/verify_repack.py` (full text, SHA-256 9a38222fc54052925f5a2ae464a09d1dcdb91f7c262243107ee29bd0d40e6f12)

```python
#!/usr/bin/env python3
"""CL104r1 verify: check repacked roots against the originals.  Independent of repack_h5.py (shares no code with it).

Two modes, exactly one per run:
--order-only  reads the roots table, the manifest and the 20 ORIGINAL file_list.pkl (SHA-checked), no H5 at all:
              np.random.seed(20261006), then per root in table order np.random.shuffle(list(file_list.items())) as upstream
              base_dataset.py line 528 does; the keys so produced, root after root, must equal the manifest row by row.
--root ID     one root only, and only that root's files are hashed.  Passing it does NOT check the order: --order-only
              on the same inputs must pass as well.
              * its own manifest rows: exactly 4 fields, the table's artifact_sha256, h5_name 0.h5, h_count rows, and
                the same key set as the original file_list;
              * storage: every top-level key and group member of the original and the new 0.h5 is a hard link; every dataset (original and
                new) is contiguous or compact with no external storage; no original group (root included) tracks link
                or attribute creation order (member order is not compared: the consumer reads by name);
              * the new file_list is read once as bytes, hashed and unpickled from those bytes; the new 0.h5 is hashed
                before and after the check and must not change;
              * original file_list: every value a dict; every h5_path resolves (realpath) to h5_dir/0.h5;
              * new file_list: same keys in the same order; values dicts with the same field names in the same order;
                h5_path absolute and resolving to the new 0.h5; every other field equal (supported types only: str,
                bytes, int, float, bool, unstructured numeric or bool numpy scalars/arrays without dtype metadata;
                floats bitwise);
              * top level: the original and the new 0.h5 each hold exactly the manifest keys of this root;
              * root group attrs, group attrs, dataset attrs: names, HDF5 type and values equal;
              * per dataset: supported type only (fixed numeric or bool, fixed bytes, variable-length bytes/str); HDF5 type,
                dtype, shape, layout, chunks, compression and SHA-256 of the bytes equal; new datasets unchunked, uncompressed;
              * physical order (a locality proxy for large data only): extents [offset, offset + storage_size).  Datasets
                with storage_size >= 2,048 B are large: the largest large end of sample i must be <= the smallest large
                offset of sample i+1; a sample with no large dataset fails.  Datasets with 0 < storage_size < 2,048 B are
                small (HDF5 pools them in a shared block by default): never a failure, only their distance to their own
                sample's large range is reported per root (max, median, P99 in MiB).  storage_size > 0 without an offset
                fails; datasets with storage_size 0 are skipped and counted.
Usage: verify_repack.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 NEW_BASE (--order-only | --root ROOT_ID)
JSON lines out, the last one the verdict.  Exit 0 only if everything passed.  Only MAX_LISTED problems are listed."""
import argparse
import hashlib
import json
import os
import pickle
import statistics
import struct
import sys

import h5py
import numpy as np

SEED = 20261006
H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20
LARGE_BYTES = 2048  # HDF5's default small-data block size
MIB = float(1 << 20)


def drift_stats(distances):
    """Max, median and P99 (nearest rank) in MiB of small-data distances to their own sample's large range."""
    if not distances:
        return {'count': 0, 'max_mib': None, 'median_mib': None, 'p99_mib': None}
    d = sorted(distances)
    rank = max(1, -(-99 * len(d) // 100))
    return {'count': len(d), 'max_mib': d[-1] / MIB, 'median_mib': statistics.median(d) / MIB, 'p99_mib': d[rank - 1] / MIB}


class Problems:
    def __init__(self):
        self.count, self.listed = 0, []

    def add(self, msg):
        self.count += 1
        if len(self.listed) < MAX_LISTED:
            self.listed.append(msg)


def file_sha(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def checked_bytes(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s %s: SHA-256 differs from %s' % (what, path, want))
    return data


def supported_dtype(dt):
    """Fixed numeric or bool, fixed-length bytes, variable-length bytes/str.  Anything else is not supported."""
    if dt.fields is not None or dt.subdtype is not None or h5py.check_enum_dtype(dt) is not None:
        return False
    if dt.kind in 'biufS':
        return True
    return dt.kind == 'O' and h5py.check_string_dtype(dt) is not None and h5py.check_string_dtype(dt).length is None


def value_bytes(value, dt):
    """Bytes of a value of a supported dtype; variable-length elements are length-prefixed."""
    if dt.kind != 'O':
        return np.ascontiguousarray(np.asarray(value, dtype=dt)).tobytes()
    out = []
    for item in np.asarray(value, dtype=object).ravel():
        b = item if isinstance(item, bytes) else item.encode('utf-8')
        out.append(len(b).to_bytes(8, 'little') + b)
    return b''.join(out)


def compare_attrs(old_obj, new_obj, where, P):
    if sorted(old_obj.attrs) != sorted(new_obj.attrs):
        P.add('%s: attr names differ: %s vs %s' % (where, sorted(old_obj.attrs), sorted(new_obj.attrs)))
        return
    for name in sorted(old_obj.attrs):
        oa, na = (h5py.h5a.open(o.id, name.encode('utf-8')) for o in (old_obj, new_obj))
        if not oa.get_type().equal(na.get_type()):
            P.add('%s attr %s: HDF5 type differs' % (where, name))
            continue
        if not supported_dtype(oa.dtype):
            P.add('%s attr %s: unsupported type %s' % (where, name, oa.dtype))
            continue
        if oa.get_space().get_simple_extent_type() == h5py.h5s.NULL or na.get_space().get_simple_extent_type() == h5py.h5s.NULL:
            if oa.get_space().get_simple_extent_type() != na.get_space().get_simple_extent_type():
                P.add('%s attr %s: dataspace differs' % (where, name))
            continue
        vals = []
        for a in (oa, na):
            buf = np.empty(a.shape, dtype=a.dtype)
            a.read(buf)
            vals.append((a.shape, value_bytes(buf, a.dtype)))
        if vals[0] != vals[1]:
            P.add('%s attr %s: value differs' % (where, name))


def field_problem(a, b):
    """None if equal; floats and numpy values compared bitwise (so an identical NaN is equal)."""
    def supported(x):
        if type(x) in (str, bytes, int, float, bool):
            return True
        return ((isinstance(x, np.generic) or type(x) is np.ndarray) and x.dtype.fields is None
                and x.dtype.kind in 'biuf' and x.dtype.metadata is None)
    if not supported(a) or not supported(b):
        return 'unsupported type %s / %s' % (type(a).__name__, type(b).__name__)
    if type(a) is not type(b):
        return 'type %s vs %s' % (type(a).__name__, type(b).__name__)
    if type(a) is float:
        return None if struct.pack('<d', a) == struct.pack('<d', b) else 'value differs'
    if isinstance(a, (np.generic, np.ndarray)):
        same = a.dtype == b.dtype and np.shape(a) == np.shape(b) and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()
        return None if same else 'value differs'
    return None if a == b else 'value differs'


def check_file_lists(old_list, new_list, old_h5, new_h5, P):
    old_real, new_real = os.path.realpath(old_h5), os.path.realpath(new_h5)
    for k, old in old_list.items():
        if old is None or not isinstance(old, dict):
            P.add('original file_list key %s: value is %s' % (k, 'None' if old is None else 'not a dict'))
        elif not isinstance(old.get('h5_path'), str) or os.path.realpath(old['h5_path']) != old_real:
            P.add('original file_list key %s: h5_path %r is not %s' % (k, old.get('h5_path'), old_h5))
    if list(new_list) != list(old_list):
        P.add('new file_list: key order or key set differs from the original (%d vs %d keys)' % (len(new_list), len(old_list)))
    for k, old in old_list.items():
        if k not in new_list:
            P.add('new file_list key %s: missing' % k)
            continue
        new = new_list[k]
        if new is None or not isinstance(new, dict):
            P.add('new file_list key %s: value is %s' % (k, 'None' if new is None else 'not a dict'))
            continue
        if not isinstance(old, dict):
            continue
        if list(new) != list(old):
            P.add('new file_list key %s: fields %s, original %s' % (k, list(new), list(old)))
            continue
        if not isinstance(new.get('h5_path'), str) or os.path.realpath(new['h5_path']) != new_real:
            P.add('new file_list key %s: h5_path %r is not %s' % (k, new.get('h5_path'), new_h5))
        elif not os.path.isabs(new['h5_path']):
            P.add('new file_list key %s: h5_path %r is not absolute' % (k, new['h5_path']))
        for f in old:
            if f != 'h5_path':
                why = field_problem(old[f], new[f])
                if why:
                    P.add('new file_list key %s field %s: %s' % (k, f, why))


def compare_dataset(key, name, od, nd, P):
    if not od.id.get_type().equal(nd.id.get_type()):
        P.add('key %s dataset %s: HDF5 type differs' % (key, name))
        return
    if not supported_dtype(od.dtype):
        P.add('key %s dataset %s: unsupported type %s' % (key, name, od.dtype))
        return
    views = []
    for ds in (od, nd):
        digest = 'empty' if ds.shape is None else hashlib.sha256(value_bytes(ds[()], ds.dtype)).hexdigest()
        views.append({'dtype': str(ds.dtype), 'shape': ds.shape, 'layout': ds.id.get_create_plist().get_layout(),
                      'chunks': ds.chunks, 'compression': ds.compression, 'sha256': digest})
    for field in views[0]:
        if views[0][field] != views[1][field]:
            P.add('key %s dataset %s: %s differs (%r vs %r)' % (key, name, field, views[0][field], views[1][field]))
    if nd.chunks is not None or nd.compression is not None:
        P.add('key %s dataset %s: new dataset is chunked or compressed' % (key, name))
    compare_attrs(od, nd, 'key %s dataset %s' % (key, name), P)


def layout_problem(ds):
    """Only contiguous or compact storage inside the file itself: no virtual, chunked-elsewhere or external storage."""
    plist = ds.id.get_create_plist()
    if plist.get_layout() not in (h5py.h5d.CONTIGUOUS, h5py.h5d.COMPACT):
        return 'layout %d is not contiguous or compact' % plist.get_layout()
    if plist.get_external_count() != 0:
        return 'has %d external storage files' % plist.get_external_count()
    return None


def creation_order_problem(group):
    plist = group.id.get_create_plist()
    if plist.get_link_creation_order() or plist.get_attr_creation_order():
        return 'link or attribute creation order tracking is enabled'
    return None


def check_manifest_rows(root, rows, old_list, P):
    """--root checks its own manifest rows: 4 fields, the table's artifact SHA, 0.h5, h_count rows, the original key set."""
    for n, row in enumerate(rows):
        if set(row) != set(ROW_KEYS):
            P.add('manifest row %d of root %s has fields %s' % (n, root['root_id'], sorted(row)))
        elif row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            P.add('manifest row %d of root %s names %s/%s, roots table has %s/%s' % (
                n, root['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
    if len(rows) != root['h_count']:
        P.add('manifest has %d rows for root %s, h_count %d' % (len(rows), root['root_id'], root['h_count']))
    keys = {row.get('record_key') for row in rows}
    if keys != set(old_list):
        P.add('manifest key set of root %s differs from the original file_list (%d only in manifest, %d only in file_list)' % (
            root['root_id'], len(keys - set(old_list)), len(set(old_list) - keys)))


def check_root(root, rows, new_dir, old_list):
    rid, P, zero, drift = root['root_id'], Problems(), 0, []
    keys = [row.get('record_key') for row in rows]
    old_h5 = os.path.join(root['h5_dir'], H5_NAME)
    new_h5, new_fl = os.path.join(new_dir, H5_NAME), os.path.join(new_dir, 'file_list.pkl')
    h5_sha_before = file_sha(new_h5)
    with open(new_fl, 'rb') as fh:
        new_fl_bytes = fh.read()
    new_fl_sha = hashlib.sha256(new_fl_bytes).hexdigest()
    new_list = pickle.loads(new_fl_bytes)
    check_manifest_rows(root, rows, old_list, P)
    check_file_lists(old_list, new_list, old_h5, new_h5, P)

    last_end = None
    with h5py.File(old_h5, 'r') as old_f, h5py.File(new_h5, 'r') as new_f:
        for label, f in (('original', old_f), ('new', new_f)):
            names = set(f.keys())
            if names != set(keys):
                P.add('%s 0.h5 top level: %d objects not in the manifest (e.g. %s), %d manifest keys absent (e.g. %s)' % (
                    label, len(names - set(keys)), sorted(names - set(keys))[:1], len(set(keys) - names), sorted(set(keys) - names)[:1]))
        soft = set()
        for label, f in (('original', old_f), ('new', new_f)):
            for n in sorted(f.keys()):
                link = f.get(n, getlink=True)
                if not isinstance(link, h5py.HardLink):
                    soft.add(n)
                    P.add('%s 0.h5 top-level %s is a %s, not a hard link' % (label, n, type(link).__name__))
        why = creation_order_problem(old_f)
        if why:
            P.add('original file root group: %s' % why)
        compare_attrs(old_f, new_f, 'file root group', P)
        for key in keys:
            if key in soft:
                continue
            if key not in old_f or key not in new_f:
                P.add('key %s: group missing in %s 0.h5' % (key, 'original' if key not in old_f else 'new'))
                continue
            og, ng = old_f[key], new_f[key]
            if not isinstance(og, h5py.Group) or not isinstance(ng, h5py.Group):
                P.add('key %s: not a group' % key)
                continue
            why = creation_order_problem(og)
            if why:
                P.add('original key %s: %s' % (key, why))
            compare_attrs(og, ng, 'key %s' % key, P)
            if set(og.keys()) != set(ng.keys()):
                P.add('key %s: dataset names differ: original %s, new %s' % (key, sorted(og.keys()), sorted(ng.keys())))
            large, small = [], []
            for name in sorted(set(og.keys()) & set(ng.keys())):
                links = [(label, g.get(name, getlink=True)) for label, g in (('original', og), ('new', ng))]
                for label, link in links:
                    if not isinstance(link, h5py.HardLink):
                        P.add('key %s member %s: %s is a %s, not a hard link' % (key, name, label, type(link).__name__))
                if any(not isinstance(link, h5py.HardLink) for _l, link in links):
                    continue
                od, nd = og[name], ng[name]
                if not isinstance(od, h5py.Dataset) or not isinstance(nd, h5py.Dataset):
                    P.add('key %s dataset %s: not a dataset' % (key, name))
                    continue
                bad = [(label, layout_problem(ds)) for label, ds in (('original', od), ('new', nd)) if layout_problem(ds)]
                for label, why in bad:
                    P.add('key %s dataset %s: %s %s' % (key, name, label, why))
                if bad:
                    continue
                compare_dataset(key, name, od, nd, P)
                size = nd.id.get_storage_size()
                if size == 0:
                    zero += 1
                    continue
                off = nd.id.get_offset()
                if off is None:
                    P.add('key %s dataset %s: storage_size %d but no offset' % (key, name, size))
                    continue
                (large if size >= LARGE_BYTES else small).append((off, off + size))
            if not large:
                P.add('key %s: no large dataset (>= %d B) with an offset; physical order cannot be checked' % (key, LARGE_BYTES))
                continue
            lo, hi = min(e[0] for e in large), max(e[1] for e in large)
            if last_end is not None and last_end > lo:
                P.add('physical order: key %s large data starts at %d, before the previous sample ends (%d)' % (key, lo, last_end))
            last_end = hi
            drift.extend(max(0, lo - start, end - hi) for start, end in small)

    h5_sha_after = file_sha(new_h5)
    if h5_sha_after != h5_sha_before:
        P.add('new 0.h5 changed during the check: SHA-256 %s before, %s after' % (h5_sha_before, h5_sha_after))
    return {'root_id': rid, 'samples': len(keys), 'old_h5_sha256': root['artifact_sha256'],
            'old_file_list_sha256': root['file_list_sha256'], 'new_file_list_sha256': new_fl_sha,
            'new_h5_sha256': h5_sha_before, 'zero_storage_datasets': zero, 'small_data_drift': drift_stats(drift),
            'hdf5_version': h5py.version.hdf5_version, 'note': '--root passing does not check the order; --order-only on the same inputs must pass too',
            'passed': P.count == 0, 'problem_count': P.count, 'problems': P.listed}


def load_old_list(r):
    return pickle.loads(checked_bytes(os.path.join(r['h5_dir'], 'file_list.pkl'), r['file_list_sha256'],
                                      'root %s original file_list.pkl' % r['root_id']))


def order_only(table, roots, manifest):
    np.random.seed(SEED)
    replay = []
    for r in roots:
        data_list = list(load_old_list(r).items())
        np.random.shuffle(data_list)
        replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) for k, _v in data_list)
    mismatched, first = 0, []
    for i in range(min(len(replay), len(manifest))):
        if replay[i] != manifest[i]:
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    expected_n = table.get('n', sum(r['h_count'] for r in roots))
    return {'kind': 'order_replay', 'seed': SEED, 'replay_rows': len(replay), 'manifest_rows': len(manifest),
            'expected_rows': expected_n, 'mismatched_rows': mismatched, 'first_mismatches': first,
            'passed': len(replay) == len(manifest) == expected_n and not mismatched}


def main(argv=None):
    p = argparse.ArgumentParser()
    for name in ('roots_table', 'roots_table_sha256', 'manifest', 'manifest_sha256', 'new_base'):
        p.add_argument(name)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--order-only', action='store_true')
    mode.add_argument('--root')
    a = p.parse_args(argv)
    table = json.loads(checked_bytes(a.roots_table, a.roots_table_sha256, 'roots table').decode('utf-8'))
    roots = table['roots']
    rows = [json.loads(line) for line in checked_bytes(a.manifest, a.manifest_sha256, 'manifest').decode('utf-8').splitlines()]
    manifest = [tuple(r.get(k) for k in ROW_KEYS) for r in rows]
    if a.order_only:
        row = order_only(table, roots, manifest)
    else:
        found = [r for r in roots if r['root_id'] == a.root]
        if not found:
            raise SystemExit('unknown root %s' % a.root)
        r = found[0]
        old_h5 = os.path.join(r['h5_dir'], H5_NAME)
        if file_sha(old_h5) != r['artifact_sha256']:
            raise SystemExit('root %s: original %s SHA-256 differs from the roots table' % (r['root_id'], old_h5))
        own_rows = [m for m in rows if m.get('root_id') == r['root_id']]
        row = check_root(r, own_rows, os.path.join(a.new_base, r['root_id']), load_old_list(r))
    print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps({'kind': 'verdict', 'mode': 'order-only' if a.order_only else 'root', 'root': a.root, 'passed': row['passed']}), flush=True)
    return 0 if row['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
```

### B5. `cl104_repack/repack_h5.py` (full text, SHA-256 36560d152b3ca4362db97fda7747055abeb0a57d90b1c796e87079ba99e77aec)

```python
#!/usr/bin/env python3
"""CL104 repack: rewrite each frozen root's 0.h5 with its groups in training order.

The order is read, never computed: the sample_manifest.jsonl the formal run formal-s20261006-main wrote (one canonical row
per dataset index: root_id, artifact_sha256, h5_name, record_key).  For every root the groups are copied in the order its
rows appear there.  Group names, dataset names, dtypes, shapes, bytes, layout and attrs come over unchanged (h5py
Group.copy, which is H5Ocopy); the file root group attrs are copied with their exact HDF5 type.  file_list.pkl keeps
its keys and key order; only h5_path changes.

Reads only the original files; writes only <out_base>/<root_id>/ (must not exist; out_base absolute; root_id a member of
the roots table and a single safe path component; the output's realpath directly under out_base); the new 0.h5 is
created exclusively ('w-'); fsyncs what it writes and the parent of each new root directory; deletes nothing.
Before anything is written, the source profile is checked for the whole root (profile_root; ProfileStop, nothing created):
top-level links hard; groups and datasets without attrs; members hard links to white-listed datasets that are contiguous
or compact with no external storage; no shared objects; variable-length string elements <= 4 KiB; root group attrs of
non-variable-length types only, their storage <= 64 KiB in total.  The bounds below are upper bounds only inside this
profile; the metadata written when the file is closed and the file system's rounding are not bounded here: the pilot
measures them (u_before_close, u_after_close, final_used_bytes).
--max-allocated-bytes N, checked BEFORE each write: U = per entry max(st_blocks x 512, st_size rounded up to 4 KiB) plus
the directory itself, measured after dst.flush().  Start: C + 1 MiB <= N before the directory is made.  Root attrs:
U + (attr storage + 64 B per variable-length element + 64 KiB) + C <= N; each group: U + (storage + variable-length
element bytes + 64 B per variable-length element + 4 KiB per dataset + 64 KiB) + C <= N, with C = 64 MiB + P + 8 KiB
and P the length of the new file_list pickle, built in memory first;
file_list: U + P + 8 KiB <= N.  Otherwise OverrunStop before that write.  At the end, final occupancy > N gives
final_over_limit=true in the printed row and OverrunStop (files kept).
Usage: repack_h5.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 OUT_BASE [--root ROOT_ID ...] [--max-allocated-bytes N]
Prints one JSON line per root and a final summary line.  Any problem raises."""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time

import h5py
import numpy as np

H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
FOUR_KIB, EIGHT_KIB, SIXTY_FOUR_KIB, ONE_MIB = 4096, 8192, 65536, 1 << 20
VLEN_HEAP_OVERHEAD = 64  # bytes per variable-length element in the global heap
CLOSE_METADATA_RESERVE = 64 << 20  # metadata written when the new 0.h5 is closed


class RepackError(RuntimeError):
    pass


class OverrunStop(RepackError):
    def __init__(self, msg, result=None):
        super().__init__(msg)
        self.result = result


class ProfileStop(RepackError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def read_checked(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise RepackError('%s %s: SHA-256 %s, expected %s' % (what, path, got, want))
    return data


def load_roots(data):
    roots = json.loads(data.decode('utf-8'))['roots']
    for r in roots:
        for k in ('root_id', 'h5_dir', 'artifact_sha256', 'file_list_sha256', 'h_count'):
            if k not in r:
                raise RepackError('roots table row %r has no %s' % (r.get('root_id'), k))
    return roots


def manifest_order(data, roots):
    """root_id -> its record keys in manifest order.  A row that cannot locate a group stops the run."""
    by_id = {r['root_id']: r for r in roots}
    order = {r['root_id']: [] for r in roots}
    seen = set()
    for n, line in enumerate(data.decode('utf-8').splitlines(), 1):
        row = json.loads(line)
        if set(row) != set(ROW_KEYS):
            raise RepackError('manifest line %d has fields %s, need %s' % (n, sorted(row), list(ROW_KEYS)))
        root = by_id.get(row['root_id'])
        if root is None:
            raise RepackError('manifest line %d: root %s is not in the roots table' % (n, row['root_id']))
        if row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            raise RepackError('manifest line %d: root %s names %s/%s, table has %s/%s' % (
                n, row['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
        ident = (row['root_id'], row['record_key'])
        if ident in seen:
            raise RepackError('manifest line %d: root %s key %s repeats' % (n, row['root_id'], row['record_key']))
        seen.add(ident)
        order[row['root_id']].append(row['record_key'])
    for r in roots:
        if len(order[r['root_id']]) != r['h_count']:
            raise RepackError('root %s: manifest has %d rows, h_count %d' % (r['root_id'], len(order[r['root_id']]), r['h_count']))
    return order


def fsync_path(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def used_bytes(out_dir):
    """U: per entry max(st_blocks x 512, st_size rounded up to 4 KiB), plus the directory's own st_blocks x 512."""
    total = os.lstat(out_dir).st_blocks * 512
    for name in os.listdir(out_dir):
        st = os.lstat(os.path.join(out_dir, name))
        total += max(st.st_blocks * 512, -(-st.st_size // FOUR_KIB) * FOUR_KIB)
    return total


class Gate:
    """Checks before each write that U + the write's upper bound + reserve stays within the limit (None: no checks)."""

    def __init__(self, rid, out_dir, limit, reserve):
        self.rid, self.out_dir, self.limit, self.reserve = rid, out_dir, limit, reserve
        self.max_used, self.max_total, self.checks = None, None, 0

    def check(self, bound, where):
        if self.limit is None:
            return
        used = used_bytes(self.out_dir)
        total = used + bound + self.reserve
        self.checks += 1
        self.max_used = used if self.max_used is None else max(self.max_used, used)
        self.max_total = total if self.max_total is None else max(self.max_total, total)
        if total > self.limit:
            raise OverrunStop('root %s: before %s, U %d + bound %d + reserve %d = %d B > limit %d B; nothing more written' % (
                self.rid, where, used, bound, self.reserve, total, self.limit))


def supported_dtype(dt):
    """Fixed numeric or bool, fixed-length bytes, variable-length bytes/str (same white list as verify_repack)."""
    if dt.fields is not None or dt.subdtype is not None or h5py.check_enum_dtype(dt) is not None:
        return False
    if dt.kind in 'biufS':
        return True
    return dt.kind == 'O' and h5py.check_string_dtype(dt) is not None and h5py.check_string_dtype(dt).length is None


def profile_root(src, keys, rid):
    """Source profile check, before anything is written; returns each group's write bound.

    Top-level links hard; each manifest key a group without attrs; every member a hard link to a dataset without attrs, of
    a white-listed type, contiguous or compact, no external storage; no object (group or dataset) reachable twice;
    variable-length string elements <= 4 KiB; root group attrs not variable-length, their storage <= 64 KiB in total.
    Bound per group = storage + variable-length element bytes + 64 B per variable-length element + 4 KiB per dataset
    + 64 KiB."""
    where = 'root %s: source profile' % rid
    for name in src.keys():
        if not isinstance(src.get(name, getlink=True), h5py.HardLink):
            raise ProfileStop('%s: top-level %s is a %s, not a hard link' % (where, name, type(src.get(name, getlink=True)).__name__))
    attr_storage = 0
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        dt = aid.dtype
        if dt.kind == 'O':
            raise ProfileStop('%s: root group attr %s is variable-length (%s)' % (where, name, dt))
        if (dt.kind not in 'biufS' or dt.fields is not None or dt.subdtype is not None
                or h5py.check_enum_dtype(dt) is not None):  # kind 'V' (compound, void) and anything else
            raise ProfileStop('%s: root group attr %s has dtype %s: only unstructured numeric, bool or fixed-length bytes' % (
                where, name, dt))
        attr_storage += aid.get_storage_size()
    if attr_storage > SIXTY_FOUR_KIB:
        raise ProfileStop('%s: root group attrs take %d B (> 64 KiB)' % (where, attr_storage))
    seen, bounds = {}, {}
    for key in keys:
        if key not in src or not isinstance(src[key], h5py.Group):
            raise ProfileStop('%s: key %s is not a group' % (where, key))
        group = src[key]
        if len(group.attrs):
            raise ProfileStop('%s: group %s has attrs %s' % (where, key, sorted(group.attrs)))
        objects = [(key, group)]
        total = count = 0
        for name in group:
            if not isinstance(group.get(name, getlink=True), h5py.HardLink):
                raise ProfileStop('%s: key %s member %s is not a hard link' % (where, key, name))
            ds = group[name]
            if not isinstance(ds, h5py.Dataset):
                raise ProfileStop('%s: key %s member %s is not a dataset' % (where, key, name))
            if len(ds.attrs):
                raise ProfileStop('%s: key %s dataset %s has attrs %s' % (where, key, name, sorted(ds.attrs)))
            if not supported_dtype(ds.dtype):
                raise ProfileStop('%s: key %s dataset %s has unsupported type %s' % (where, key, name, ds.dtype))
            plist = ds.id.get_create_plist()  # same rule as verify_repack.layout_problem
            if plist.get_layout() not in (h5py.h5d.CONTIGUOUS, h5py.h5d.COMPACT):
                raise ProfileStop('%s: key %s dataset %s has layout %d, not contiguous or compact' % (where, key, name, plist.get_layout()))
            if plist.get_external_count() != 0:
                raise ProfileStop('%s: key %s dataset %s has %d external storage files' % (where, key, name, plist.get_external_count()))
            objects.append(('%s/%s' % (key, name), ds))
            total += ds.id.get_storage_size()
            count += 1
            if ds.dtype.kind == 'O' and ds.shape is not None:
                for item in np.asarray(ds[()], dtype=object).ravel():
                    size = len(item if isinstance(item, bytes) else item.encode('utf-8'))
                    if size > FOUR_KIB:
                        raise ProfileStop('%s: key %s dataset %s has a %d B variable-length element (> 4 KiB)' % (where, key, name, size))
                    total += size + VLEN_HEAP_OVERHEAD
        for path, obj in objects:
            ident = hash(obj.id)  # h5py: file number + object address
            if ident in seen:
                raise ProfileStop('%s: %s is the same object as %s' % (where, path, seen[ident]))
            seen[ident] = path
        bounds[key] = total + FOUR_KIB * count + SIXTY_FOUR_KIB
    return bounds


def attrs_bound(obj):
    total = SIXTY_FOUR_KIB
    for n in obj.attrs:
        aid = h5py.h5a.open(obj.id, n.encode('utf-8'))
        total += aid.get_storage_size()
        if aid.dtype.kind == 'O':  # refused by profile_root for the root group; kept for the stated bound
            total += VLEN_HEAP_OVERHEAD * int(np.prod(aid.shape or ()))
    return total


def safe_out_dir(rid, out_base, table_ids):
    """root_id must be in the SHA-checked roots table and a single safe path component; the output must stay under out_base."""
    if not os.path.isabs(out_base):
        raise RepackError('out_base %s is not an absolute path' % out_base)
    if rid not in table_ids:
        raise RepackError('root %r is not in the roots table' % (rid,))
    if not rid or '/' in rid or '\\' in rid or rid in ('.', '..') or os.path.isabs(rid):
        raise RepackError('root %r is not a single safe path component' % (rid,))
    out_dir = os.path.join(out_base, rid)
    base_real, out_real = os.path.realpath(out_base), os.path.realpath(out_dir)
    if os.path.dirname(out_real) != base_real:
        raise RepackError('root %s: output %s resolves to %s, not directly under %s' % (rid, out_dir, out_real, base_real))
    return out_dir


def copy_root_attrs(src, dst):
    """File root group attrs with their exact HDF5 type and dataspace, raw values read and written as stored."""
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        new = h5py.h5a.create(dst.id, name.encode('utf-8'), aid.get_type(), aid.get_space())
        if aid.get_space().get_simple_extent_type() != h5py.h5s.NULL:
            buf = np.empty(aid.shape, dtype=aid.dtype)
            aid.read(buf)
            new.write(buf)


def repack_root(root, keys, out_base, limit, table_ids):
    rid = root['root_id']
    out_dir = safe_out_dir(rid, out_base, table_ids)
    src_h5 = os.path.join(root['h5_dir'], H5_NAME)
    src_fl = os.path.join(root['h5_dir'], 'file_list.pkl')
    t0 = time.time()
    if sha256_file(src_h5) != root['artifact_sha256']:
        raise RepackError('root %s: %s SHA-256 differs from the roots table' % (rid, src_h5))
    t_hash = time.time() - t0
    file_list = pickle.loads(read_checked(src_fl, root['file_list_sha256'], 'root %s file_list.pkl' % rid))
    if set(file_list) != set(keys):
        raise RepackError('root %s: file_list.pkl keys and manifest keys differ (%d only in file_list, %d only in manifest)' % (
            rid, len(set(file_list) - set(keys)), len(set(keys) - set(file_list))))

    with h5py.File(src_h5, 'r') as src:
        bounds = profile_root(src, keys, rid)

    new_h5 = os.path.join(out_dir, H5_NAME)
    pickled = pickle.dumps({k: dict(v, h5_path=new_h5) for k, v in file_list.items()})  # P, built before any write
    gate = Gate(rid, out_dir, limit, CLOSE_METADATA_RESERVE + len(pickled) + EIGHT_KIB)
    if limit is not None and gate.reserve + ONE_MIB > limit:
        raise OverrunStop('root %s: C %d B + 1 MiB > limit %d B; nothing created' % (rid, gate.reserve, limit))

    os.mkdir(out_dir)  # raises FileExistsError if it exists
    fsync_path(os.path.dirname(out_dir))
    t1 = time.time()
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w-') as dst:
        if limit is not None:
            dst.flush()
        gate.check(attrs_bound(src), 'the root attrs')
        copy_root_attrs(src, dst)
        for key in keys:
            if key not in src:
                raise RepackError('root %s: key %s is not a group in %s' % (rid, key, src_h5))
            if limit is not None:
                dst.flush()
            gate.check(bounds[key], 'group %s' % key)
            src.copy(src[key], dst, name=key)
        if limit is not None:  # same convention as the gate: flush only when a limit is set
            dst.flush()
        u_before_close = used_bytes(out_dir)
    fsync_path(new_h5)
    t_copy = time.time() - t1
    u_after_close = used_bytes(out_dir)

    def make_row(final_used, new_fl_bytes, stopped_before):
        h5_bytes, src_bytes, mb = os.path.getsize(new_h5), os.path.getsize(src_h5), 1e6
        return {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
                'final_over_limit': limit is not None and final_used > limit, 'stopped_before': stopped_before,
                'src_h5_sha256': root['artifact_sha256'], 'new_h5_sha256': sha256_file(new_h5),
                'hdf5_version': h5py.version.hdf5_version, 'limit_bytes': limit, 'gate_checks': gate.checks,
                'max_used_bytes': gate.max_used, 'max_check_bytes': gate.max_total, 'final_used_bytes': final_used,
                'u_before_close': u_before_close, 'u_after_close': u_after_close,
                'new_file_list_bytes': new_fl_bytes, 'sha_check_s': round(t_hash, 3),
                'sha_check_read_mb_s': round(src_bytes / mb / t_hash, 2) if t_hash else None,
                'copy_s': round(t_copy, 3), 'copy_write_mb_s': round(h5_bytes / mb / t_copy, 2) if t_copy else None,
                'new_h5': new_h5}

    gate.reserve = 0
    try:
        gate.check(len(pickled) + EIGHT_KIB, 'file_list.pkl')
    except OverrunStop as stop:  # 0.h5 is closed: report what was measured, keep the files
        stop.result = make_row(used_bytes(out_dir), None, 'file_list.pkl')
        print(json.dumps(stop.result, sort_keys=True), flush=True)
        raise
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        fh.write(pickled)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)
    final_used = used_bytes(out_dir)

    row = make_row(final_used, os.path.getsize(new_fl), None)
    if row['final_over_limit']:
        print(json.dumps(row, sort_keys=True), flush=True)
        raise OverrunStop('root %s: final occupancy %d B > limit %d B; files kept' % (rid, final_used, limit), result=row)
    return row


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('roots_table')
    p.add_argument('roots_table_sha256')
    p.add_argument('manifest')
    p.add_argument('manifest_sha256')
    p.add_argument('out_base')
    p.add_argument('--root', action='append', help='only these roots (default: all, in table order)')
    p.add_argument('--max-allocated-bytes', type=int, default=None, help='per new root directory, st_blocks x 512')
    a = p.parse_args(argv)
    if not os.path.isabs(a.out_base):
        raise RepackError('out_base %s is not an absolute path' % a.out_base)
    roots = all_roots = load_roots(read_checked(a.roots_table, a.roots_table_sha256, 'roots table'))
    order = manifest_order(read_checked(a.manifest, a.manifest_sha256, 'manifest'), roots)
    if a.root:
        unknown = set(a.root) - {r['root_id'] for r in roots}
        if unknown:
            raise RepackError('unknown roots %s' % sorted(unknown))
        roots = [r for r in roots if r['root_id'] in a.root]
    if not os.path.isdir(a.out_base):
        raise RepackError('out_base %s is not an existing directory' % a.out_base)
    table_ids = {r['root_id'] for r in all_roots}
    for r in roots:
        out = safe_out_dir(r['root_id'], a.out_base, table_ids)
        if os.path.lexists(out):
            raise RepackError('root %s: output %s already exists' % (r['root_id'], out))
    start, total = time.time(), 0
    for r in roots:
        row = repack_root(r, order[r['root_id']], a.out_base, a.max_allocated_bytes, table_ids)
        total += row['new_h5_bytes']
        print(json.dumps(row, sort_keys=True), flush=True)
    wall = time.time() - start
    print(json.dumps({'kind': 'summary', 'roots': len(roots), 'new_h5_bytes': total, 'wall_s': round(wall, 3)}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

### B6. `cl104_repack/compare_manifest_identity.py` (full text, SHA-256 93cae7ff97e500d2fda21a0efb0437efd43b39fa621ac2ac30fe8dc53ce2fd27)

```python
#!/usr/bin/env python3
"""CL104r1: identity check of two sample_manifest.jsonl (for formal training v3, before it starts).

(root_id, h5_name, record_key) must be the same sequence, row by row.  artifact_sha256 is not compared; instead the
old -> new correspondence is printed, and within each root it must be unique (one old SHA, one new SHA).
Usage: compare_manifest_identity.py OLD_MANIFEST OLD_SHA256 NEW_MANIFEST NEW_SHA256.  Exit 0 only if it passed."""
import hashlib
import json
import sys

ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s: SHA-256 differs from %s' % (path, want))
    rows = [json.loads(line) for line in data.decode('utf-8').splitlines()]
    for n, row in enumerate(rows, 1):
        if set(row) != set(ROW_KEYS):
            raise SystemExit('%s line %d: fields %s' % (path, n, sorted(row)))
    return rows


def main(argv=None):
    old_path, old_sha, new_path, new_sha = argv if argv is not None else sys.argv[1:]
    old, new = load(old_path, old_sha), load(new_path, new_sha)
    ident = lambda r: (r['root_id'], r['h5_name'], r['record_key'])  # noqa: E731
    mismatched, first = 0, []
    for i in range(min(len(old), len(new))):
        if ident(old[i]) != ident(new[i]):
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    pairs = {}
    for o, n in zip(old, new):
        pairs.setdefault(o['root_id'], set()).add((o['artifact_sha256'], n['artifact_sha256']))
    not_unique = sorted(root for root, s in pairs.items() if len(s) != 1)
    passed = len(old) == len(new) and not mismatched and not not_unique
    print(json.dumps({'kind': 'identity', 'old_rows': len(old), 'new_rows': len(new), 'mismatched_rows': mismatched,
                      'first_mismatches': first, 'roots_not_unique': not_unique,
                      'mapping': {root: sorted(s) for root, s in pairs.items()}, 'passed': passed}, sort_keys=True))
    return 0 if passed else 1


if __name__ == '__main__':
    sys.exit(main())
```

### B7. `cl107_formal_v3/T8_ROOTS_V3.json` (full text, SHA-256 8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5)

```json
{
 "basis_table": {
  "path": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
  "sha256": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67"
 },
 "equivalence_table": {
  "path": "cl107_formal_v3/EQUIVALENCE_TABLE.json",
  "sha256": "473776f77c8e4c72eb799fd37721074392918e8c27e1a617518722b28cdcc3f0"
 },
 "freeze_record": {
  "path": "plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md",
  "sha256": "ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416"
 },
 "n": 705832,
 "notice": "v3 roots: each new root replaces its v2 root one for one; v2 values per root under \"v2\"; COMMITTED is space only",
 "pair_ruling": "2026-11-07: (ledger COMMITTED, acceptance COMMITTED) for all 20 new roots; run_t8.py:191 unchanged",
 "pending_roots": [],
 "roots": [
  {
   "A": 15772,
   "H_rule": "H=S (v0.74)",
   "S": 15772,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0001",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full",
   "h_count": 15772,
   "key_pattern": "^train-s02-batch-0001_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742",
   "repack": {
    "committed_bytes": 10756526080,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0001-autobot-full.json",
      "sha256": "37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0001-autobot-full.jsonl",
      "sha256": "3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf"
     }
    },
    "ledger_artifact_id": "38c461be8f734afea03d5d11f7b188cf"
   },
   "root_id": "train-s02-batch-0001-autobot-full",
   "token": "2ac9008374584d85a472e2d6ac06e1a3",
   "train_data_path": "data/train-s02-batch-0001-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "ACCEPTED",
    "artifact_sha256": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json",
     "sha256": "2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85"
    },
    "basis_kind": "acceptance record, PASS",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
    "ledger_state": "CLOSED_RESIDUAL",
    "provenance_sha256": "7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742",
    "token": "675f6a5dba724b13a7c382cb01884083",
    "train_data_path": "data/train-s02-batch-0001-autobot-full/h5"
   }
  },
  {
   "A": 37291,
   "H_rule": "H=S (v0.74)",
   "S": 37292,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0002",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full",
   "h_count": 37292,
   "key_pattern": "^train-s02-batch-0002_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab",
   "repack": {
    "committed_bytes": 25432616960,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0002-autobot-full.json",
      "sha256": "62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0002-autobot-full.jsonl",
      "sha256": "832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9"
     }
    },
    "ledger_artifact_id": "e724ea167c754cfaaf360b8f39f43d77"
   },
   "root_id": "train-s02-batch-0002-autobot-full",
   "token": "99af2a7d3dd0466b987a275402adbece",
   "train_data_path": "data/train-s02-batch-0002-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json",
     "sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab",
    "token": "5e3dbde305b14ebca3652c817aadcb1c",
    "train_data_path": "data/train-s02-batch-0002-autobot-full/h5"
   }
  },
  {
   "A": 37193,
   "H_rule": "H=S (v0.74)",
   "S": 37194,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0003",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2",
   "h_count": 37194,
   "key_pattern": "^train-s02-batch-0003_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c",
   "repack": {
    "committed_bytes": 25365155840,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0003-autobot-full-r2.json",
      "sha256": "534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0003-autobot-full-r2.jsonl",
      "sha256": "d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d"
     }
    },
    "ledger_artifact_id": "76472d646b864801bfa853daa8db5500"
   },
   "root_id": "train-s02-batch-0003-autobot-full-r2",
   "token": "05a65dd4366943bca270137d321d240b",
   "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c",
    "token": "0036955e581146be8aafd24fdc754831",
    "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5"
   }
  },
  {
   "A": 33900,
   "H_rule": "H=S (v0.74)",
   "S": 33900,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0004",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full",
   "h_count": 33900,
   "key_pattern": "^train-s02-batch-0004_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df",
   "repack": {
    "committed_bytes": 23117455360,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0004-autobot-full.json",
      "sha256": "3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0004-autobot-full.jsonl",
      "sha256": "af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd"
     }
    },
    "ledger_artifact_id": "f78ba5584254467596347cc0cb9e8721"
   },
   "root_id": "train-s02-batch-0004-autobot-full",
   "token": "4ffcc40d9eb147b4a306641f88967b80",
   "train_data_path": "data/train-s02-batch-0004-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df",
    "token": "f8a54212aa8648dfb508a644498c3ea8",
    "train_data_path": "data/train-s02-batch-0004-autobot-full/h5"
   }
  },
  {
   "A": 34286,
   "H_rule": "H=S (v0.74)",
   "S": 34287,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0005",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full",
   "h_count": 34287,
   "key_pattern": "^train-s02-batch-0005_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f",
   "repack": {
    "committed_bytes": 23382786048,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0005-autobot-full.json",
      "sha256": "183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0005-autobot-full.jsonl",
      "sha256": "411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1"
     }
    },
    "ledger_artifact_id": "3d8f55eb9e9a4aee9ad30a8d732e4602"
   },
   "root_id": "train-s02-batch-0005-autobot-full",
   "token": "ec9311159bdb4c3aa9d18e42659ed1b8",
   "train_data_path": "data/train-s02-batch-0005-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f",
    "token": "302bfd89ec9e42c28bd9e2a0a7756247",
    "train_data_path": "data/train-s02-batch-0005-autobot-full/h5"
   }
  },
  {
   "A": 41600,
   "H_rule": "H=S (v0.74)",
   "S": 41600,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0006",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2",
   "h_count": 41600,
   "key_pattern": "^train-s02-batch-0006_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c",
   "repack": {
    "committed_bytes": 28371779584,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0006-autobot-full-r2.json",
      "sha256": "782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0006-autobot-full-r2.jsonl",
      "sha256": "92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312"
     }
    },
    "ledger_artifact_id": "a26b2c56a5ab43c78d2476b92514be99"
   },
   "root_id": "train-s02-batch-0006-autobot-full-r2",
   "token": "102dff4cc3c54804b47495b9b60324ef",
   "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json",
     "sha256": "a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172"
    },
    "basis_kind": "committed receipt in the supplement ledger",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c",
    "token": "c8f9bda2e52743e59083faea2f10922b",
    "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5"
   }
  },
  {
   "A": 38063,
   "H_rule": "H=S (v0.74)",
   "S": 38063,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0007",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full",
   "h_count": 38063,
   "key_pattern": "^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8",
   "repack": {
    "committed_bytes": 25958170624,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0007-autobot-full.json",
      "sha256": "1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/4d4e9fd00f10aa07_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_pilot_s01/job/rows.jsonl",
      "sha256": "4eb77973f37f0669bb28d3dffac81a92329d716c56e5efdd52933c37b85cc3c2"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0007-autobot-full.jsonl",
      "sha256": "a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8"
     }
    },
    "ledger_artifact_id": "507669f9926d45b5b1c224bbf33d6279"
   },
   "root_id": "train-s02-batch-0007-autobot-full",
   "token": "922b677799dc4b92990259b9e6ba3d90",
   "train_data_path": "data/train-s02-batch-0007-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json",
     "sha256": "2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899"
    },
    "basis_kind": "committed receipt in the supplement ledger",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8",
    "token": "12840f22610844b9badbc95aaf087d91",
    "train_data_path": "data/train-s02-batch-0007-autobot-full/h5"
   }
  },
  {
   "A": 33589,
   "H_rule": "H=S (v0.74)",
   "S": 33590,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0008",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full",
   "h_count": 33590,
   "key_pattern": "^train-s02-batch-0008_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75",
   "repack": {
    "committed_bytes": 22905294848,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0008-autobot-full.json",
      "sha256": "75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0008-autobot-full.jsonl",
      "sha256": "a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae"
     }
    },
    "ledger_artifact_id": "68bd31e30de34eed8d801648f2bb77fb"
   },
   "root_id": "train-s02-batch-0008-autobot-full",
   "token": "0568e34dccc444a6bde9912c217fd33e",
   "train_data_path": "data/train-s02-batch-0008-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "ACCEPTED",
    "artifact_sha256": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json",
     "sha256": "e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d"
    },
    "basis_kind": "acceptance record, PASS",
    "content_sha_label": "registered in the local ledger",
    "file_list_sha256": "8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
    "ledger_state": "CLOSED_RESIDUAL",
    "provenance_sha256": "d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75",
    "token": "b7e7505aaaf54087aa1aa77c625496bf",
    "train_data_path": "data/train-s02-batch-0008-autobot-full/h5"
   }
  },
  {
   "A": 35485,
   "H_rule": "H=S (v0.74)",
   "S": 35485,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0009",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full",
   "h_count": 35485,
   "key_pattern": "^train-s02-batch-0009_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0",
   "repack": {
    "committed_bytes": 24198602752,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0009-autobot-full.json",
      "sha256": "5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0009-autobot-full.jsonl",
      "sha256": "342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639"
     }
    },
    "ledger_artifact_id": "a52a069a4d264ab08936d9b42139603a"
   },
   "root_id": "train-s02-batch-0009-autobot-full",
   "token": "ceea42b74c474fcd8fa86a00e62bef1e",
   "train_data_path": "data/train-s02-batch-0009-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0",
    "token": "042bb61d2fa040a5b80f414a3c616fe0",
    "train_data_path": "data/train-s02-batch-0009-autobot-full/h5"
   }
  },
  {
   "A": 35179,
   "H_rule": "H=S (v0.74)",
   "S": 35179,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0010",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full",
   "h_count": 35179,
   "key_pattern": "^train-s02-batch-0010_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c",
   "repack": {
    "committed_bytes": 23990845440,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0010-autobot-full.json",
      "sha256": "db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0010-autobot-full.jsonl",
      "sha256": "46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed"
     }
    },
    "ledger_artifact_id": "68c469d8f2584f8496f27355c1b34e2f"
   },
   "root_id": "train-s02-batch-0010-autobot-full",
   "token": "e1b8c335cb0c4eea9c236b5cb1dae3e8",
   "train_data_path": "data/train-s02-batch-0010-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c",
    "token": "e64828b75550468bb093560428bddd9b",
    "train_data_path": "data/train-s02-batch-0010-autobot-full/h5"
   }
  },
  {
   "A": 34902,
   "H_rule": "H=S (v0.74)",
   "S": 34902,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0011",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full",
   "h_count": 34902,
   "key_pattern": "^train-s02-batch-0011_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557",
   "repack": {
    "committed_bytes": 23800254464,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0011-autobot-full.json",
      "sha256": "125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0011-autobot-full.jsonl",
      "sha256": "2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6"
     }
    },
    "ledger_artifact_id": "6ed040b806114cf58acbea01901bdf3e"
   },
   "root_id": "train-s02-batch-0011-autobot-full",
   "token": "73b4be0e354443558009e67852d61d80",
   "train_data_path": "data/train-s02-batch-0011-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557",
    "token": "808f2a5cd6414e3e9007564e1751554d",
    "train_data_path": "data/train-s02-batch-0011-autobot-full/h5"
   }
  },
  {
   "A": 35005,
   "H_rule": "H=S (v0.74)",
   "S": 35005,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0012",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full",
   "h_count": 35005,
   "key_pattern": "^train-s02-batch-0012_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95",
   "repack": {
    "committed_bytes": 23871201280,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0012-autobot-full.json",
      "sha256": "e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0012-autobot-full.jsonl",
      "sha256": "4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044"
     }
    },
    "ledger_artifact_id": "88c563a23f6e42f3a78fe44a8af4c3c4"
   },
   "root_id": "train-s02-batch-0012-autobot-full",
   "token": "cf89fa6c5cf043b7b61c3760b276975a",
   "train_data_path": "data/train-s02-batch-0012-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95",
    "token": "c9111d2465f944c785809d2706cbd8f6",
    "train_data_path": "data/train-s02-batch-0012-autobot-full/h5"
   }
  },
  {
   "A": 33946,
   "H_rule": "H=S (v0.74)",
   "S": 33947,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0013",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full",
   "h_count": 33947,
   "key_pattern": "^train-s02-batch-0013_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00",
   "repack": {
    "committed_bytes": 23149350912,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0013-autobot-full.json",
      "sha256": "4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0013-autobot-full.jsonl",
      "sha256": "261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33"
     }
    },
    "ledger_artifact_id": "15eb1d56c350496bb48cefcbe5d74436"
   },
   "root_id": "train-s02-batch-0013-autobot-full",
   "token": "da1e0d18ea724ded83f462f0f488ee23",
   "train_data_path": "data/train-s02-batch-0013-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00",
    "token": "af531d2c53d34bc090a8ff281031c1a0",
    "train_data_path": "data/train-s02-batch-0013-autobot-full/h5"
   }
  },
  {
   "A": 35426,
   "H_rule": "H=S (v0.74)",
   "S": 35426,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0014",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full",
   "h_count": 35426,
   "key_pattern": "^train-s02-batch-0014_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74",
   "repack": {
    "committed_bytes": 24158142464,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0014-autobot-full.json",
      "sha256": "e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0014-autobot-full.jsonl",
      "sha256": "aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be"
     }
    },
    "ledger_artifact_id": "7d6def9bb77f452394a4ecef092a030b"
   },
   "root_id": "train-s02-batch-0014-autobot-full",
   "token": "708252d39eb143eeb6eae5ba54b477cb",
   "train_data_path": "data/train-s02-batch-0014-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74",
    "token": "54d0f2e6740742678c759182d164d76e",
    "train_data_path": "data/train-s02-batch-0014-autobot-full/h5"
   }
  },
  {
   "A": 43764,
   "H_rule": "H=S (v0.74)",
   "S": 43764,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0015",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full",
   "h_count": 43764,
   "key_pattern": "^train-s02-batch-0015_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa",
   "repack": {
    "committed_bytes": 29847076864,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0015-autobot-full.json",
      "sha256": "9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0015-autobot-full.jsonl",
      "sha256": "bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a"
     }
    },
    "ledger_artifact_id": "c186858950a84941a37e0c6257091dbe"
   },
   "root_id": "train-s02-batch-0015-autobot-full",
   "token": "451f232756eb4769a7cdbc246183fa0b",
   "train_data_path": "data/train-s02-batch-0015-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa",
    "token": "49b59e15c8c5428a885ce9fec6f75fe4",
    "train_data_path": "data/train-s02-batch-0015-autobot-full/h5"
   }
  },
  {
   "A": 31464,
   "H_rule": "H=S (v0.74)",
   "S": 31464,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0016",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full",
   "h_count": 31464,
   "key_pattern": "^train-s02-batch-0016_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239",
   "repack": {
    "committed_bytes": 21455101952,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0016-autobot-full.json",
      "sha256": "a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0016-autobot-full.jsonl",
      "sha256": "d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d"
     }
    },
    "ledger_artifact_id": "5dde4ce7d41f4b0fbb1839c3f1a98ceb"
   },
   "root_id": "train-s02-batch-0016-autobot-full",
   "token": "8ced0c5c3c6f4754a07a76da4658baf5",
   "train_data_path": "data/train-s02-batch-0016-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239",
    "token": "644dd476104d4a52989b7910de3391cd",
    "train_data_path": "data/train-s02-batch-0016-autobot-full/h5"
   }
  },
  {
   "A": 42567,
   "H_rule": "H=S (v0.74)",
   "S": 42567,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0017",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full",
   "h_count": 42567,
   "key_pattern": "^train-s02-batch-0017_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1",
   "repack": {
    "committed_bytes": 29031796736,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0017-autobot-full.json",
      "sha256": "006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0017-autobot-full.jsonl",
      "sha256": "a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2"
     }
    },
    "ledger_artifact_id": "fca064ec80f442bc81104b62acc242f2"
   },
   "root_id": "train-s02-batch-0017-autobot-full",
   "token": "39fce0e7faea487fb90a38eea971dd2a",
   "train_data_path": "data/train-s02-batch-0017-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1",
    "token": "3c48bef48ff145f2945d556939ef674b",
    "train_data_path": "data/train-s02-batch-0017-autobot-full/h5"
   }
  },
  {
   "A": 37754,
   "H_rule": "H=S (v0.74)",
   "S": 37754,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0018",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full",
   "h_count": 37754,
   "key_pattern": "^train-s02-batch-0018_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568",
   "repack": {
    "committed_bytes": 25748590592,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0018-autobot-full.json",
      "sha256": "f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0018-autobot-full.jsonl",
      "sha256": "08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77"
     }
    },
    "ledger_artifact_id": "c7526d067fbe4c21962fc57ecb061e04"
   },
   "root_id": "train-s02-batch-0018-autobot-full",
   "token": "b9d20b25fab8427db55c908ec35764f7",
   "train_data_path": "data/train-s02-batch-0018-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568",
    "token": "f1f06e51df35423592590990c87e6a79",
    "train_data_path": "data/train-s02-batch-0018-autobot-full/h5"
   }
  },
  {
   "A": 37184,
   "H_rule": "H=S (v0.74)",
   "S": 37185,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0019",
   "class_I": 1,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full",
   "h_count": 37185,
   "key_pattern": "^train-s02-batch-0019_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f",
   "repack": {
    "committed_bytes": 25360031744,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0019-autobot-full.json",
      "sha256": "a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0019-autobot-full.jsonl",
      "sha256": "40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7"
     }
    },
    "ledger_artifact_id": "6f6f3907f90b4f8f9ade0d84661f3f4a"
   },
   "root_id": "train-s02-batch-0019-autobot-full",
   "token": "1476bcbaa311449b8d349f057e9e8d35",
   "train_data_path": "data/train-s02-batch-0019-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f",
    "token": "4f3adddcd188461c85d48e6cb183c63a",
    "train_data_path": "data/train-s02-batch-0019-autobot-full/h5"
   }
  },
  {
   "A": 31456,
   "H_rule": "H=S (v0.74)",
   "S": 31456,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
    "sha256": "__CL107_PENDING_USER_SIGNATURE__"
   },
   "basis_kind": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)",
   "batch": "0020",
   "class_I": 0,
   "content_sha_label": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)",
   "file_list_sha256": "03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52",
   "file_list_sha_label": "new file_list.pkl SHA-256 from the repack verify output",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full",
   "h_count": 31456,
   "key_pattern": "^train-s02-batch-0020_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708",
   "repack": {
    "committed_bytes": 21454852096,
    "evidence": {
     "done": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0020-autobot-full.json",
      "sha256": "bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d"
     },
     "rows": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
      "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
     },
     "verify": {
      "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl",
      "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0020-autobot-full.jsonl",
      "sha256": "209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f"
     }
    },
    "ledger_artifact_id": "e7b74c46fd2f421cbe702cc076d1cc9d"
   },
   "root_id": "train-s02-batch-0020-autobot-full",
   "token": "6d877bfd093f47759db94ebbde3fb2a9",
   "train_data_path": "data/train-s02-batch-0020-autobot-full/h5_trainorder",
   "v2": {
    "acceptance_state": "COMMITTED",
    "artifact_sha256": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
    "basis": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7"
    },
    "basis_kind": "batch receipt, PASS + COMMITTED",
    "content_sha_label": "本次当前读取的登记值",
    "file_list_sha256": "9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee",
    "file_list_sha_label": "本次当前读取的登记值",
    "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
    "ledger_state": "COMMITTED",
    "provenance_sha256": "79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708",
    "token": "015b0a94d77f4d8ba169ef0a00304ff1",
    "train_data_path": "data/train-s02-batch-0020-autobot-full/h5"
   }
  }
 ],
 "schema": "cl98-t8-roots-v1",
 "signature_pending": true,
 "status": "DRAFT_NOT_FREEZABLE",
 "steps": 5515,
 "tail": 40,
 "v2_csha": {
  "judgement": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/CSHA_STATUS_JUDGEMENT.json",
   "sha256": "c59d2bd43c5a7370cf310d60e137eeec63caabceb7e6429fbe50e4b7ac1550a6"
  },
  "results": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl",
   "sha256": "459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee"
  }
 }
}
```

### B8. `cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json` (full text, SHA-256 8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67)

```json
{
 "basis_table": {
  "path": "cl98_server_test_d0_tools/tpack_t8r1/T8_ROOTS_PENDING.json",
  "sha256": "f2fbfd9df1723217bd198e53b51b47f4b21db35e8a86c301de20f498a7dc0b1d"
 },
 "csha": {
  "judgement": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/CSHA_STATUS_JUDGEMENT.json",
   "sha256": "c59d2bd43c5a7370cf310d60e137eeec63caabceb7e6429fbe50e4b7ac1550a6"
  },
  "results": {
   "path": "cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl",
   "sha256": "459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee"
  }
 },
 "freeze_record": {
  "path": "plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md",
  "sha256": "ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416"
 },
 "n": 705832,
 "roots": [
  {
   "A": 15772,
   "H_rule": "H=S (v0.74)",
   "S": 15772,
   "acceptance_state": "ACCEPTED",
   "artifact_sha256": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json",
    "sha256": "2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85"
   },
   "basis_kind": "acceptance record, PASS",
   "batch": "0001",
   "class_I": 0,
   "content_sha_label": "registered in the local ledger",
   "file_list_sha256": "29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
   "h_count": 15772,
   "key_pattern": "^train-s02-batch-0001_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "CLOSED_RESIDUAL",
   "provenance_sha256": "7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742",
   "root_id": "train-s02-batch-0001-autobot-full",
   "token": "675f6a5dba724b13a7c382cb01884083",
   "train_data_path": "data/train-s02-batch-0001-autobot-full/h5"
  },
  {
   "A": 37291,
   "H_rule": "H=S (v0.74)",
   "S": 37292,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json",
    "sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0002",
   "class_I": 1,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
   "h_count": 37292,
   "key_pattern": "^train-s02-batch-0002_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "b4a8b70dd3a92130d6cdcdd32145969ecb15474ee4f10b09080dfde47af3e7ab",
   "root_id": "train-s02-batch-0002-autobot-full",
   "token": "5e3dbde305b14ebca3652c817aadcb1c",
   "train_data_path": "data/train-s02-batch-0002-autobot-full/h5"
  },
  {
   "A": 37193,
   "H_rule": "H=S (v0.74)",
   "S": 37194,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json",
    "sha256": "1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0003",
   "class_I": 1,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
   "h_count": 37194,
   "key_pattern": "^train-s02-batch-0003_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "98d8165bb3644d720e3239a9981c5a6471117d0bae5bf7e5d147708d8e82cd2c",
   "root_id": "train-s02-batch-0003-autobot-full-r2",
   "token": "0036955e581146be8aafd24fdc754831",
   "train_data_path": "data/train-s02-batch-0003-autobot-full-r2/h5"
  },
  {
   "A": 33900,
   "H_rule": "H=S (v0.74)",
   "S": 33900,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json",
    "sha256": "6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0004",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
   "h_count": 33900,
   "key_pattern": "^train-s02-batch-0004_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f8380d9a51be86c4d8aa4852a4671bd929a31ab56a9a20a01cd88b2a6ba5f9df",
   "root_id": "train-s02-batch-0004-autobot-full",
   "token": "f8a54212aa8648dfb508a644498c3ea8",
   "train_data_path": "data/train-s02-batch-0004-autobot-full/h5"
  },
  {
   "A": 34286,
   "H_rule": "H=S (v0.74)",
   "S": 34287,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json",
    "sha256": "1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0005",
   "class_I": 1,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
   "h_count": 34287,
   "key_pattern": "^train-s02-batch-0005_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "d4a1f8d335e61c6c45234cf40950b009b0a15b9dd5715811c713befb3202d49f",
   "root_id": "train-s02-batch-0005-autobot-full",
   "token": "302bfd89ec9e42c28bd9e2a0a7756247",
   "train_data_path": "data/train-s02-batch-0005-autobot-full/h5"
  },
  {
   "A": 41600,
   "H_rule": "H=S (v0.74)",
   "S": 41600,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json",
    "sha256": "a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172"
   },
   "basis_kind": "committed receipt in the supplement ledger",
   "batch": "0006",
   "class_I": 0,
   "content_sha_label": "registered in the local ledger",
   "file_list_sha256": "3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
   "h_count": 41600,
   "key_pattern": "^train-s02-batch-0006_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "f385d5e23c345b22aaf4da930d74d1d2eb3e629f1b1e8efb9a7921288aad363c",
   "root_id": "train-s02-batch-0006-autobot-full-r2",
   "token": "c8f9bda2e52743e59083faea2f10922b",
   "train_data_path": "data/train-s02-batch-0006-autobot-full-r2/h5"
  },
  {
   "A": 38063,
   "H_rule": "H=S (v0.74)",
   "S": 38063,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json",
    "sha256": "2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899"
   },
   "basis_kind": "committed receipt in the supplement ledger",
   "batch": "0007",
   "class_I": 0,
   "content_sha_label": "registered in the local ledger",
   "file_list_sha256": "49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
   "h_count": 38063,
   "key_pattern": "^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "381b8502285ee427ac1625028d36e6c4ac362a8d6d0303952515c7ad02dc7ce8",
   "root_id": "train-s02-batch-0007-autobot-full",
   "token": "12840f22610844b9badbc95aaf087d91",
   "train_data_path": "data/train-s02-batch-0007-autobot-full/h5"
  },
  {
   "A": 33589,
   "H_rule": "H=S (v0.74)",
   "S": 33590,
   "acceptance_state": "ACCEPTED",
   "artifact_sha256": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json",
    "sha256": "e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d"
   },
   "basis_kind": "acceptance record, PASS",
   "batch": "0008",
   "class_I": 1,
   "content_sha_label": "registered in the local ledger",
   "file_list_sha256": "8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
   "h_count": 33590,
   "key_pattern": "^train-s02-batch-0008_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "CLOSED_RESIDUAL",
   "provenance_sha256": "d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75",
   "root_id": "train-s02-batch-0008-autobot-full",
   "token": "b7e7505aaaf54087aa1aa77c625496bf",
   "train_data_path": "data/train-s02-batch-0008-autobot-full/h5"
  },
  {
   "A": 35485,
   "H_rule": "H=S (v0.74)",
   "S": 35485,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0009",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
   "h_count": 35485,
   "key_pattern": "^train-s02-batch-0009_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "c4a26d476234cabefa7556f7792206bd193952dc3daea76ec74ac0d99c9080d0",
   "root_id": "train-s02-batch-0009-autobot-full",
   "token": "042bb61d2fa040a5b80f414a3c616fe0",
   "train_data_path": "data/train-s02-batch-0009-autobot-full/h5"
  },
  {
   "A": 35179,
   "H_rule": "H=S (v0.74)",
   "S": 35179,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0010",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
   "h_count": 35179,
   "key_pattern": "^train-s02-batch-0010_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "11f29abbc11b618ead6c6341e47c14cd5313dcdf77d74ac1da8923d91e6e2c5c",
   "root_id": "train-s02-batch-0010-autobot-full",
   "token": "e64828b75550468bb093560428bddd9b",
   "train_data_path": "data/train-s02-batch-0010-autobot-full/h5"
  },
  {
   "A": 34902,
   "H_rule": "H=S (v0.74)",
   "S": 34902,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0011",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
   "h_count": 34902,
   "key_pattern": "^train-s02-batch-0011_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "8faa710fff678281ce8d81dcd09d70dd90af813f50f68f5e129205df38aab557",
   "root_id": "train-s02-batch-0011-autobot-full",
   "token": "808f2a5cd6414e3e9007564e1751554d",
   "train_data_path": "data/train-s02-batch-0011-autobot-full/h5"
  },
  {
   "A": 35005,
   "H_rule": "H=S (v0.74)",
   "S": 35005,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0012",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
   "h_count": 35005,
   "key_pattern": "^train-s02-batch-0012_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9bf50cb73e180b1cc7e9b0a8d73f78c2d6d61e3dc917f7ede968249268860a95",
   "root_id": "train-s02-batch-0012-autobot-full",
   "token": "c9111d2465f944c785809d2706cbd8f6",
   "train_data_path": "data/train-s02-batch-0012-autobot-full/h5"
  },
  {
   "A": 33946,
   "H_rule": "H=S (v0.74)",
   "S": 33947,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0013",
   "class_I": 1,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
   "h_count": 33947,
   "key_pattern": "^train-s02-batch-0013_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "fd2d78b55b6b99b72983d720fcecb6c7e303b340919895006b0ad9c65540cf00",
   "root_id": "train-s02-batch-0013-autobot-full",
   "token": "af531d2c53d34bc090a8ff281031c1a0",
   "train_data_path": "data/train-s02-batch-0013-autobot-full/h5"
  },
  {
   "A": 35426,
   "H_rule": "H=S (v0.74)",
   "S": 35426,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0014",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
   "h_count": 35426,
   "key_pattern": "^train-s02-batch-0014_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "62b134639b724e19e18784845e78f2af687a57f567267f8824e791eccbfe6d74",
   "root_id": "train-s02-batch-0014-autobot-full",
   "token": "54d0f2e6740742678c759182d164d76e",
   "train_data_path": "data/train-s02-batch-0014-autobot-full/h5"
  },
  {
   "A": 43764,
   "H_rule": "H=S (v0.74)",
   "S": 43764,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0015",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
   "h_count": 43764,
   "key_pattern": "^train-s02-batch-0015_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "41d370a166be50941c33c83fef3dae2ee22807605eb98ffa7cf3acd81e6597fa",
   "root_id": "train-s02-batch-0015-autobot-full",
   "token": "49b59e15c8c5428a885ce9fec6f75fe4",
   "train_data_path": "data/train-s02-batch-0015-autobot-full/h5"
  },
  {
   "A": 31464,
   "H_rule": "H=S (v0.74)",
   "S": 31464,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0016",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
   "h_count": 31464,
   "key_pattern": "^train-s02-batch-0016_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "e46b992eb2f30c82c30c38e6fa7a5899fb3e423bf48dc2f0fa3e03075fcc4239",
   "root_id": "train-s02-batch-0016-autobot-full",
   "token": "644dd476104d4a52989b7910de3391cd",
   "train_data_path": "data/train-s02-batch-0016-autobot-full/h5"
  },
  {
   "A": 42567,
   "H_rule": "H=S (v0.74)",
   "S": 42567,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0017",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
   "h_count": 42567,
   "key_pattern": "^train-s02-batch-0017_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "eed6476bc981efce1e551676d79e708871243c24fe11be6ab9f61c769ca004e1",
   "root_id": "train-s02-batch-0017-autobot-full",
   "token": "3c48bef48ff145f2945d556939ef674b",
   "train_data_path": "data/train-s02-batch-0017-autobot-full/h5"
  },
  {
   "A": 37754,
   "H_rule": "H=S (v0.74)",
   "S": 37754,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0018",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
   "h_count": 37754,
   "key_pattern": "^train-s02-batch-0018_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "9143e815302366d51fd3fd32eb2bd786e3dc5779fa79a04983ddb5560b9b4568",
   "root_id": "train-s02-batch-0018-autobot-full",
   "token": "f1f06e51df35423592590990c87e6a79",
   "train_data_path": "data/train-s02-batch-0018-autobot-full/h5"
  },
  {
   "A": 37184,
   "H_rule": "H=S (v0.74)",
   "S": 37185,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0019",
   "class_I": 1,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
   "h_count": 37185,
   "key_pattern": "^train-s02-batch-0019_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "5a3761b844ee95f30c40187c500909a260d93c02edf8df438597319e79f76a2f",
   "root_id": "train-s02-batch-0019-autobot-full",
   "token": "4f3adddcd188461c85d48e6cb183c63a",
   "train_data_path": "data/train-s02-batch-0019-autobot-full/h5"
  },
  {
   "A": 31456,
   "H_rule": "H=S (v0.74)",
   "S": 31456,
   "acceptance_state": "COMMITTED",
   "artifact_sha256": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
   "basis": {
    "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json",
    "sha256": "f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7"
   },
   "basis_kind": "batch receipt, PASS + COMMITTED",
   "batch": "0020",
   "class_I": 0,
   "content_sha_label": "本次当前读取的登记值",
   "file_list_sha256": "9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee",
   "file_list_sha_label": "本次当前读取的登记值",
   "h5_dir": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
   "h_count": 31456,
   "key_pattern": "^train-s02-batch-0020_sample-[0-9]+-[0-9]+-[0-9]+$",
   "ledger_state": "COMMITTED",
   "provenance_sha256": "79bb1eb1b32802333750029488d024d0630a69fa5a491b2a1d485547c731f708",
   "root_id": "train-s02-batch-0020-autobot-full",
   "token": "015b0a94d77f4d8ba169ef0a00304ff1",
   "train_data_path": "data/train-s02-batch-0020-autobot-full/h5"
  }
 ],
 "schema": "cl98-t8-roots-v1",
 "status": "FINAL",
 "steps": 5515,
 "tail": 40
}
```

### B9. `cl107_formal_v3/DIFF_run_formal_v2_to_v3.diff` (full text, SHA-256 1d9b03419c89878936dd6cb3dc5c33e275fc81bae0f5c6d5e07735717e484271)

```diff
--- cl99_formal/run_formal.py
+++ cl107_formal_v3/run_formal_v3.py
@@ -1,5 +1,5 @@
 # -*- coding: utf-8 -*-
-"""CL v0.99 formal run, the start runner: one SSH that checks, deploys, starts the detached job and ends.  From run_t8.py.  Not approved:
+"""CL107 formal run v3 (cl99_formal/run_formal.py with the ruled edits of make_run_formal_v3.py; ruling B.2 a), the start runner: one SSH that checks, deploys, starts the detached job and ends.  From run_t8.py.  Not approved:
 only local development is (PROMPT_CL_v0_99_FORMAL_local_DRAFT.md); the server step needs its own approval, after the formal run application
 writes every value in DECISIONS.  Until then this runner stops at the local check: no stdin can be made, and there is no stdin SHA to approve.
 argv: run_formal.py "<approval line>" [--confirmed "<the words of the approval>"]
@@ -12,18 +12,18 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-sys.path.insert(0, str(HERE.parent))
+sys.path.insert(0, str(HERE.parent / 'cl98_server_test_d0_tools'))  # CL107: this copy lives in cl107_formal_v3
 import runner_common_cl98 as C  # noqa: E402
 
-APPROVAL_LINE = '批准 CL v0.99：正式运行等卡脱离启动'
-EXPECTED_STDIN_SHA = '91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd'  # stdin binding for the 2026-11-04 formal application
+APPROVAL_LINE = '批准 CL107：正式运行 v3 等卡脱离启动'  # CL107: the v2 line must not start v3
+EXPECTED_STDIN_SHA = 'PENDING'  # CL107: no stdin until T8_ROOTS_V3.json has every root and the signed addendum
 PENDING = '__PENDING_DECISION__'
 # Written by the formal run application, nowhere else (prompt sections 3.2, 3.4, 5).  No default; null is allowed where marked, as a written decision.
 RULING_1758 = 'plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md'  # 90d61588...d46d
 DECISIONS = {
     'others_on_card_policy': 'continue_disclose',  # 17:58 point 3
     'run_wait_s': 1814400,              # 2026-11-04: check limit, not a forced end; nothing is signalled and the run may go on
-    'load_num_workers': 2,              # 2026-11-04: WK r2 selection
+    'load_num_workers': 4,              # 2026-11-07 10:16 user: 2 -> 4, measured by the CL107 prerun first
     'gpu_allocator_limit_mib': None,    # 17:58 point 3: F10 null
     'formal_stage_cap_bytes': 17179869184,  # 17:58 point 1: autobot_training, shared with the tests; room is the live ledger at the start
     'memory_constraint_f8_3': '无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理',  # 17:58 point 3, recorded only
@@ -41,8 +41,8 @@
 SRC_REL = TOOL_REL + '/rev10/src'
 TEMPLATE_REL = TOOL_REL + '/rev10/RUN_CONFIG_TEMPLATE_v2.json'
 T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
-ROOTS_REL = T8_REL + '/T8_ROOTS_FINAL.json'
-ROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8 delivery, verified 340/340 (tpack_t8r2)
+ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
+ROOTS_SHA = '8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5'  # filled by make_run_formal_v3.py from the current table
 ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
 ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
 T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
@@ -63,8 +63,8 @@
 REV10_SHA = {'entry_budget.py': '54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf', 'entry_checkpoint.py': 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400', 'entry_config.py': '64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b', 'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884', 'entry_ledger.py': '5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452', 'entry_stop.py': '6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9', 'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': '4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329'}  # the rev10 import closure as delivered, written by make_final_sha.py
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
 UR = P + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
-PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL99_formal',
-         'write_domain': P + '/runtime/task_CL99_formal', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
+PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'unitraj_root': UR, 'deploy_dir': P + '/code/task_CL107_formal_v3',
+         'write_domain': P + '/runtime/task_CL107_formal_v3', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock', 'cache_path': P + '/data'}
 MIB, GIB = 1 << 20, 1 << 30
 STAGE = 'autobot_training'
 FOUR_TB_FLOOR = 4000000000000
@@ -74,8 +74,8 @@
 GPU_TARGET = {'index': 0, 'bus_id': '00000000:01:00.0', 'name': 'NVIDIA GeForce RTX 5090', 'visible': '0', 'order': 'PCI_BUS_ID', 'logical': 0, 'proc_root': '/proc', 'unattributed_mib': 1024}
 MPS_NAME = 'nvidia-cuda-mps-server'
 LOGIND = {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}
-EXP_NAME = 'cl99-formal-s20261006'
-RUN_ID = 'formal-s20261006-main'
+EXP_NAME = 'cl107-formal-v3-s20261006'  # ruling B.2
+RUN_ID = 'formal-s20261006-v3'
 # 17:58 point 2: 4 GiB per run, the 1,280 MiB log sub-reserve inside it, not on top.
 RESERVATION = 4 * GIB
 SUB_RESERVES = {'budget_save_hard_limit_bytes': 128 * MIB, 'budget_log_reserve_bytes': 1280 * MIB, 'budget_recovery_copy_reserve_bytes': 128 * MIB, 'budget_failure_retention_reserve_bytes': 64 * MIB, 'budget_verification_reserve_bytes': 16 * MIB}
@@ -189,9 +189,24 @@
     deploy = deploy_files(src_dir, job_script)
     job_bytes = json_bytes(job_payload(paths, template, t1_config, entries, deploy, roots, decisions, wait, gpu_target, samples, batch, run_mode, parent))
     static = {'formal_application.json': (json_bytes(application(paths, decisions)), 'frozen/'), 'job_payload.json': (job_bytes, '')}
+    static[ADDENDUM_NAME] = (signed_addendum(roots), 'frozen/')  # CL107 ruling B.2 a: the acceptance basis, written 0444 by the start
     return {'tool_version': C.TOOL_VERSION, 'gate': 'formal', 'account': account, 'hostname': hostname, 'python': paths['interpreter'], 'interpreter': paths['interpreter'], 'project_root': paths['project_root'], 'remote_script_sha256': script_sha, 'deploy': {'dir': paths['deploy_dir'], 'files': deploy}, 'write_domain': paths['write_domain'],
             'ledger': {'socket': paths['socket'], 'stage': STAGE, 'cap_bytes': decisions['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0, 'floor_bytes': floor, 'deploy_ceiling_bytes': DEPLOY_CEILING}, 'roots': list(roots), 'samples': samples, 'caps': dict(CAPS), 'gpu_target': dict(gpu_target or GPU_TARGET), 'logind': dict(logind or LOGIND), 'mps_name': MPS_NAME, 'settle_s': settle_s, 'job_payload_sha256': C.sha(job_bytes),
             'run_reservations': [{'id': RUN_ID, 'reservation': RESERVATION}], 'static': {k: dict(file_spec(v[0]), dir=v[1]) for k, v in static.items()}}
+
+
+ADDENDUM_NAME = 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
+ADDENDUM_LOCAL = HERE / ADDENDUM_NAME  # the user-signed copy; absent until it is signed
+
+
+def signed_addendum(roots):
+    """CL107: the signed addendum's bytes; every root's basis must name its deployed path and its SHA, or no payload is made."""
+    data = ADDENDUM_LOCAL.read_bytes()
+    want = {'path': PATHS['deploy_dir'] + '/frozen/' + ADDENDUM_NAME, 'sha256': C.sha(data)}
+    bad = [r['root_id'] for r in roots if r.get('basis') != want]
+    if bad:
+        raise ValueError('acceptance basis is not the signed addendum %s for %s' % (want, bad))
+    return data
 
 
 def binding_checks(root, doc, decisions):
@@ -249,7 +264,7 @@
     return verdict, code
 
 
-GATE = C.Gate('formal', APPROVAL_LINE, HERE / 'remote_formal_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)
+GATE = C.Gate('formal', APPROVAL_LINE, HERE.parent / TOOL_REL / 'remote_formal_start.py', SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build_payload, judge, BINDINGS, socket_send=True)
 
 if __name__ == '__main__':
     raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
```

### B10. `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json` (full text, SHA-256 d87f27bca242c04973ea6be7fe29b632848298479d9799331a54309a030745c8)

```json
{
 "differs": [
  {
   "path": "application.decisions.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "application.runs[0].controlled_stop.control_path",
   "reason": "B.1: run identity, paths, workers",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "application.runs[0].load_num_workers",
   "reason": "B.1: run identity, paths, workers",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "application.runs[0].output_dir",
   "reason": "B.1: run identity, paths, workers",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3"
  },
  {
   "path": "application.runs[0].run_identity",
   "reason": "B.1: run identity, paths, workers",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "config.controlled_stop.control_path",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "config.exp_name",
   "reason": "B.2 ruling: exp_name cl107-formal-v3-s20261006",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "config.formal_run_application.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/formal_application.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/formal_application.json"
  },
  {
   "path": "config.formal_run_application.sha256",
   "reason": "B.1: derived SHA of the changed application",
   "v2": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
   "v3": "739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246"
  },
  {
   "path": "config.frozen_h_manifest.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_h_manifest.jsonl",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl"
  },
  {
   "path": "config.frozen_root_record.path",
   "reason": "B.1: derived from the new deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_roots.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_roots.json"
  },
  {
   "path": "config.load_num_workers",
   "reason": "B.1: workers 2 -> 4 (user 11-07 10:16)",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "config.output_dir",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3"
  },
  {
   "path": "config.run_identity",
   "reason": "B.1: new run identity and output paths",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "config.train_roots[0].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
   "v3": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6"
  },
  {
   "path": "config.train_roots[0].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"
  },
  {
   "path": "config.train_roots[0].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0001-autobot-full/h5",
   "v3": "data/train-s02-batch-0001-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[10].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
   "v3": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31"
  },
  {
   "path": "config.train_roots[10].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"
  },
  {
   "path": "config.train_roots[10].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0011-autobot-full/h5",
   "v3": "data/train-s02-batch-0011-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[11].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
   "v3": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46"
  },
  {
   "path": "config.train_roots[11].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"
  },
  {
   "path": "config.train_roots[11].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0012-autobot-full/h5",
   "v3": "data/train-s02-batch-0012-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[12].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
   "v3": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd"
  },
  {
   "path": "config.train_roots[12].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"
  },
  {
   "path": "config.train_roots[12].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0013-autobot-full/h5",
   "v3": "data/train-s02-batch-0013-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[13].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
   "v3": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49"
  },
  {
   "path": "config.train_roots[13].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"
  },
  {
   "path": "config.train_roots[13].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0014-autobot-full/h5",
   "v3": "data/train-s02-batch-0014-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[14].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
   "v3": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc"
  },
  {
   "path": "config.train_roots[14].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"
  },
  {
   "path": "config.train_roots[14].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0015-autobot-full/h5",
   "v3": "data/train-s02-batch-0015-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[15].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
   "v3": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e"
  },
  {
   "path": "config.train_roots[15].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"
  },
  {
   "path": "config.train_roots[15].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0016-autobot-full/h5",
   "v3": "data/train-s02-batch-0016-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[16].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
   "v3": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13"
  },
  {
   "path": "config.train_roots[16].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"
  },
  {
   "path": "config.train_roots[16].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0017-autobot-full/h5",
   "v3": "data/train-s02-batch-0017-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[17].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
   "v3": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0"
  },
  {
   "path": "config.train_roots[17].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"
  },
  {
   "path": "config.train_roots[17].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0018-autobot-full/h5",
   "v3": "data/train-s02-batch-0018-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[18].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
   "v3": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50"
  },
  {
   "path": "config.train_roots[18].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"
  },
  {
   "path": "config.train_roots[18].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0019-autobot-full/h5",
   "v3": "data/train-s02-batch-0019-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[19].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
   "v3": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544"
  },
  {
   "path": "config.train_roots[19].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"
  },
  {
   "path": "config.train_roots[19].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0020-autobot-full/h5",
   "v3": "data/train-s02-batch-0020-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[1].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
   "v3": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae"
  },
  {
   "path": "config.train_roots[1].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"
  },
  {
   "path": "config.train_roots[1].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0002-autobot-full/h5",
   "v3": "data/train-s02-batch-0002-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[2].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
   "v3": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5"
  },
  {
   "path": "config.train_roots[2].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"
  },
  {
   "path": "config.train_roots[2].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0003-autobot-full-r2/h5",
   "v3": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder"
  },
  {
   "path": "config.train_roots[3].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
   "v3": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e"
  },
  {
   "path": "config.train_roots[3].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"
  },
  {
   "path": "config.train_roots[3].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0004-autobot-full/h5",
   "v3": "data/train-s02-batch-0004-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[4].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
   "v3": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643"
  },
  {
   "path": "config.train_roots[4].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"
  },
  {
   "path": "config.train_roots[4].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0005-autobot-full/h5",
   "v3": "data/train-s02-batch-0005-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[5].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
   "v3": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468"
  },
  {
   "path": "config.train_roots[5].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"
  },
  {
   "path": "config.train_roots[5].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0006-autobot-full-r2/h5",
   "v3": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder"
  },
  {
   "path": "config.train_roots[6].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
   "v3": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af"
  },
  {
   "path": "config.train_roots[6].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"
  },
  {
   "path": "config.train_roots[6].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0007-autobot-full/h5",
   "v3": "data/train-s02-batch-0007-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[7].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
   "v3": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22"
  },
  {
   "path": "config.train_roots[7].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"
  },
  {
   "path": "config.train_roots[7].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0008-autobot-full/h5",
   "v3": "data/train-s02-batch-0008-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[8].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
   "v3": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e"
  },
  {
   "path": "config.train_roots[8].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"
  },
  {
   "path": "config.train_roots[8].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0009-autobot-full/h5",
   "v3": "data/train-s02-batch-0009-autobot-full/h5_trainorder"
  },
  {
   "path": "config.train_roots[9].artifact_sha256",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
   "v3": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129"
  },
  {
   "path": "config.train_roots[9].h5_dir",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"
  },
  {
   "path": "config.train_roots[9].train_data_path",
   "reason": "B.1: new root from the equivalence table (待填 roots keep a placeholder)",
   "v2": "data/train-s02-batch-0010-autobot-full/h5",
   "v3": "data/train-s02-batch-0010-autobot-full/h5_trainorder"
  },
  {
   "path": "config.write_domain",
   "reason": "B.1: new run identity and output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "payload.common.exp_name",
   "reason": "the same three as in the config",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "payload.common.load_num_workers",
   "reason": "the same three as in the config",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "payload.common.write_domain",
   "reason": "the same three as in the config",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "payload.decisions.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "payload.deploy_dir",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3"
  },
  {
   "path": "payload.runs[0].control_path",
   "reason": "B.1: run identity and its control path",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "payload.runs[0].id",
   "reason": "B.1: run identity and its control path",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "payload.steps[0].id",
   "reason": "B.1: run identity",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  },
  {
   "path": "payload.write_domain",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "runner.APPROVAL_LINE",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "批准 CL v0.99：正式运行等卡脱离启动",
   "v3": "批准 CL107：正式运行 v3 等卡脱离启动"
  },
  {
   "path": "runner.BINDINGS[1].path",
   "reason": "B.2 a: the roots table path and SHA",
   "v2": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "v3": "cl107_formal_v3/T8_ROOTS_V3.json"
  },
  {
   "path": "runner.BINDINGS[1].sha256",
   "reason": "B.2 a: the roots table path and SHA",
   "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
   "v3": "8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5"
  },
  {
   "path": "runner.CONTROL_PATH",
   "reason": "derived from the run identity and deploy dir",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json"
  },
  {
   "path": "runner.DECISIONS.load_num_workers",
   "reason": "B.1: decisions.load_num_workers 2 -> 4",
   "v2": 2,
   "v3": 4
  },
  {
   "path": "runner.EXPECTED_STDIN_SHA",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd",
   "v3": "PENDING"
  },
  {
   "path": "runner.EXP_NAME",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "cl99-formal-s20261006",
   "v3": "cl107-formal-v3-s20261006"
  },
  {
   "path": "runner.PATHS.deploy_dir",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3"
  },
  {
   "path": "runner.PATHS.write_domain",
   "reason": "B.1: new output paths",
   "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal",
   "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"
  },
  {
   "path": "runner.ROOTS_REL",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "v3": "cl107_formal_v3/T8_ROOTS_V3.json"
  },
  {
   "path": "runner.ROOTS_SHA",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67",
   "v3": "8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5"
  },
  {
   "path": "runner.RUN_ID",
   "reason": "run identity, roots table binding (B.2 a), derived stdin SHA",
   "v2": "formal-s20261006-main",
   "v3": "formal-s20261006-v3"
  }
 ],
 "frozen_sha_note": "frozen_h_manifest / frozen_root_record SHAs are generated at the start (a4); they will differ from v2 because rows carry the new artifact_sha256 and the record the new file_list SHAs and basis",
 "notice": "made by each runner's own rule; v3 is a draft and not freezable while roots are 待填 or the addendum is unsigned",
 "outside_allowed": [],
 "reproduction_check": {
  "v2_application_text_a4": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
  "v2_formal_application_sha256": "4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971",
  "v2_job_payload_sha256": "847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f",
  "v2_job_payload_text_a4": "847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f",
  "v2_reproduced": true
 },
 "roots_table": {
  "differs": [
   {
    "field": "acceptance_state",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "ACCEPTED",
    "v3": "COMMITTED"
   },
   {
    "field": "artifact_sha256",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486",
    "v3": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6"
   },
   {
    "field": "basis",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json",
     "sha256": "2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "acceptance record, PASS",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd",
    "v3": "afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861"
   },
   {
    "field": "file_list_sha_label",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full"
   },
   {
    "field": "ledger_state",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "CLOSED_RESIDUAL",
    "v3": "COMMITTED"
   },
   {
    "field": "repack",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 10756526080,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0001-autobot-full.json",
       "sha256": "37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0001-autobot-full.jsonl",
       "sha256": "3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf"
      }
     },
     "ledger_artifact_id": "38c461be8f734afea03d5d11f7b188cf"
    }
   },
   {
    "field": "token",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "675f6a5dba724b13a7c382cb01884083",
    "v3": "2ac9008374584d85a472e2d6ac06e1a3"
   },
   {
    "field": "train_data_path",
    "root": 0,
    "root_id": "train-s02-batch-0001-autobot-full",
    "v2": "data/train-s02-batch-0001-autobot-full/h5",
    "v3": "data/train-s02-batch-0001-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947",
    "v3": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae"
   },
   {
    "field": "basis",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json",
     "sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e",
    "v3": "ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95"
   },
   {
    "field": "file_list_sha_label",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full"
   },
   {
    "field": "repack",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25432616960,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0002-autobot-full.json",
       "sha256": "62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0002-autobot-full.jsonl",
       "sha256": "832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9"
      }
     },
     "ledger_artifact_id": "e724ea167c754cfaaf360b8f39f43d77"
    }
   },
   {
    "field": "token",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "5e3dbde305b14ebca3652c817aadcb1c",
    "v3": "99af2a7d3dd0466b987a275402adbece"
   },
   {
    "field": "train_data_path",
    "root": 1,
    "root_id": "train-s02-batch-0002-autobot-full",
    "v2": "data/train-s02-batch-0002-autobot-full/h5",
    "v3": "data/train-s02-batch-0002-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf",
    "v3": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5"
   },
   {
    "field": "basis",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "76bf0bea0156d0f4fa9c857e07d325357c8ae7a17d34e6a5356c38d6089a2aee",
    "v3": "417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e"
   },
   {
    "field": "file_list_sha_label",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2"
   },
   {
    "field": "repack",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25365155840,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0003-autobot-full-r2.json",
       "sha256": "534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0003-autobot-full-r2.jsonl",
       "sha256": "d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d"
      }
     },
     "ledger_artifact_id": "76472d646b864801bfa853daa8db5500"
    }
   },
   {
    "field": "token",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "0036955e581146be8aafd24fdc754831",
    "v3": "05a65dd4366943bca270137d321d240b"
   },
   {
    "field": "train_data_path",
    "root": 2,
    "root_id": "train-s02-batch-0003-autobot-full-r2",
    "v2": "data/train-s02-batch-0003-autobot-full-r2/h5",
    "v3": "data/train-s02-batch-0003-autobot-full-r2/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8",
    "v3": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e"
   },
   {
    "field": "basis",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "74c39920fbc1aec37e3a8989761936429441b4d51774815399cebf5bdcec9f8e",
    "v3": "32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d"
   },
   {
    "field": "file_list_sha_label",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full"
   },
   {
    "field": "repack",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23117455360,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0004-autobot-full.json",
       "sha256": "3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0004-autobot-full.jsonl",
       "sha256": "af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd"
      }
     },
     "ledger_artifact_id": "f78ba5584254467596347cc0cb9e8721"
    }
   },
   {
    "field": "token",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "f8a54212aa8648dfb508a644498c3ea8",
    "v3": "4ffcc40d9eb147b4a306641f88967b80"
   },
   {
    "field": "train_data_path",
    "root": 3,
    "root_id": "train-s02-batch-0004-autobot-full",
    "v2": "data/train-s02-batch-0004-autobot-full/h5",
    "v3": "data/train-s02-batch-0004-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d",
    "v3": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643"
   },
   {
    "field": "basis",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json",
     "sha256": "1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "0177b7dccd12524f5b4f99f9c12496bb6467b8152bda54b748d75ca6c997918e",
    "v3": "4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58"
   },
   {
    "field": "file_list_sha_label",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full"
   },
   {
    "field": "repack",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23382786048,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0005-autobot-full.json",
       "sha256": "183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0005-autobot-full.jsonl",
       "sha256": "411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1"
      }
     },
     "ledger_artifact_id": "3d8f55eb9e9a4aee9ad30a8d732e4602"
    }
   },
   {
    "field": "token",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "302bfd89ec9e42c28bd9e2a0a7756247",
    "v3": "ec9311159bdb4c3aa9d18e42659ed1b8"
   },
   {
    "field": "train_data_path",
    "root": 4,
    "root_id": "train-s02-batch-0005-autobot-full",
    "v2": "data/train-s02-batch-0005-autobot-full/h5",
    "v3": "data/train-s02-batch-0005-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f",
    "v3": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468"
   },
   {
    "field": "basis",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json",
     "sha256": "a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "committed receipt in the supplement ledger",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "3c817b6f746e3f7ae34afa7c9fe8706fbe4d676523fa1148e4c2409139af19b4",
    "v3": "d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980"
   },
   {
    "field": "file_list_sha_label",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2"
   },
   {
    "field": "repack",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 28371779584,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0006-autobot-full-r2.json",
       "sha256": "782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0006-autobot-full-r2.jsonl",
       "sha256": "92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312"
      }
     },
     "ledger_artifact_id": "a26b2c56a5ab43c78d2476b92514be99"
    }
   },
   {
    "field": "token",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "c8f9bda2e52743e59083faea2f10922b",
    "v3": "102dff4cc3c54804b47495b9b60324ef"
   },
   {
    "field": "train_data_path",
    "root": 5,
    "root_id": "train-s02-batch-0006-autobot-full-r2",
    "v2": "data/train-s02-batch-0006-autobot-full-r2/h5",
    "v3": "data/train-s02-batch-0006-autobot-full-r2/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd",
    "v3": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af"
   },
   {
    "field": "basis",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json",
     "sha256": "2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "committed receipt in the supplement ledger",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354",
    "v3": "de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770"
   },
   {
    "field": "file_list_sha_label",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full"
   },
   {
    "field": "repack",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25958170624,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0007-autobot-full.json",
       "sha256": "1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/4d4e9fd00f10aa07_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_pilot_s01/job/rows.jsonl",
       "sha256": "4eb77973f37f0669bb28d3dffac81a92329d716c56e5efdd52933c37b85cc3c2"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0007-autobot-full.jsonl",
       "sha256": "a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8"
      }
     },
     "ledger_artifact_id": "507669f9926d45b5b1c224bbf33d6279"
    }
   },
   {
    "field": "token",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "12840f22610844b9badbc95aaf087d91",
    "v3": "922b677799dc4b92990259b9e6ba3d90"
   },
   {
    "field": "train_data_path",
    "root": 6,
    "root_id": "train-s02-batch-0007-autobot-full",
    "v2": "data/train-s02-batch-0007-autobot-full/h5",
    "v3": "data/train-s02-batch-0007-autobot-full/h5_trainorder"
   },
   {
    "field": "acceptance_state",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "ACCEPTED",
    "v3": "COMMITTED"
   },
   {
    "field": "artifact_sha256",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68",
    "v3": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22"
   },
   {
    "field": "basis",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json",
     "sha256": "e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "acceptance record, PASS",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "registered in the local ledger",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace",
    "v3": "844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3"
   },
   {
    "field": "file_list_sha_label",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full"
   },
   {
    "field": "ledger_state",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "CLOSED_RESIDUAL",
    "v3": "COMMITTED"
   },
   {
    "field": "repack",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 22905294848,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0008-autobot-full.json",
       "sha256": "75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0008-autobot-full.jsonl",
       "sha256": "a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae"
      }
     },
     "ledger_artifact_id": "68bd31e30de34eed8d801648f2bb77fb"
    }
   },
   {
    "field": "token",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "b7e7505aaaf54087aa1aa77c625496bf",
    "v3": "0568e34dccc444a6bde9912c217fd33e"
   },
   {
    "field": "train_data_path",
    "root": 7,
    "root_id": "train-s02-batch-0008-autobot-full",
    "v2": "data/train-s02-batch-0008-autobot-full/h5",
    "v3": "data/train-s02-batch-0008-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15",
    "v3": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e"
   },
   {
    "field": "basis",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "6e573e21e984e525a9a123c819822dc6ed2f51bd77fb3529272f5182e0d769f3",
    "v3": "2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f"
   },
   {
    "field": "file_list_sha_label",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full"
   },
   {
    "field": "repack",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 24198602752,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0009-autobot-full.json",
       "sha256": "5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0009-autobot-full.jsonl",
       "sha256": "342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639"
      }
     },
     "ledger_artifact_id": "a52a069a4d264ab08936d9b42139603a"
    }
   },
   {
    "field": "token",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "042bb61d2fa040a5b80f414a3c616fe0",
    "v3": "ceea42b74c474fcd8fa86a00e62bef1e"
   },
   {
    "field": "train_data_path",
    "root": 8,
    "root_id": "train-s02-batch-0009-autobot-full",
    "v2": "data/train-s02-batch-0009-autobot-full/h5",
    "v3": "data/train-s02-batch-0009-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936",
    "v3": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129"
   },
   {
    "field": "basis",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "30ea4b5258cff99a3cc05b9e08f3201c914ae18275008b9cb9bee9d39d23ecbd",
    "v3": "2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785"
   },
   {
    "field": "file_list_sha_label",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full"
   },
   {
    "field": "repack",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23990845440,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0010-autobot-full.json",
       "sha256": "db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0010-autobot-full.jsonl",
       "sha256": "46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed"
      }
     },
     "ledger_artifact_id": "68c469d8f2584f8496f27355c1b34e2f"
    }
   },
   {
    "field": "token",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "e64828b75550468bb093560428bddd9b",
    "v3": "e1b8c335cb0c4eea9c236b5cb1dae3e8"
   },
   {
    "field": "train_data_path",
    "root": 9,
    "root_id": "train-s02-batch-0010-autobot-full",
    "v2": "data/train-s02-batch-0010-autobot-full/h5",
    "v3": "data/train-s02-batch-0010-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3",
    "v3": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31"
   },
   {
    "field": "basis",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "ddac7e43fb828efc67a716b7a49272c1b84416a8b15318825bcf9d2c4572f9cd",
    "v3": "1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97"
   },
   {
    "field": "file_list_sha_label",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full"
   },
   {
    "field": "repack",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23800254464,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0011-autobot-full.json",
       "sha256": "125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0011-autobot-full.jsonl",
       "sha256": "2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6"
      }
     },
     "ledger_artifact_id": "6ed040b806114cf58acbea01901bdf3e"
    }
   },
   {
    "field": "token",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "808f2a5cd6414e3e9007564e1751554d",
    "v3": "73b4be0e354443558009e67852d61d80"
   },
   {
    "field": "train_data_path",
    "root": 10,
    "root_id": "train-s02-batch-0011-autobot-full",
    "v2": "data/train-s02-batch-0011-autobot-full/h5",
    "v3": "data/train-s02-batch-0011-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335",
    "v3": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46"
   },
   {
    "field": "basis",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "33e36b57facf3e9011a36a89634dfb937b84423ea82646c05b046057ec2bdf95",
    "v3": "b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c"
   },
   {
    "field": "file_list_sha_label",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full"
   },
   {
    "field": "repack",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23871201280,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0012-autobot-full.json",
       "sha256": "e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0012-autobot-full.jsonl",
       "sha256": "4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044"
      }
     },
     "ledger_artifact_id": "88c563a23f6e42f3a78fe44a8af4c3c4"
    }
   },
   {
    "field": "token",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "c9111d2465f944c785809d2706cbd8f6",
    "v3": "cf89fa6c5cf043b7b61c3760b276975a"
   },
   {
    "field": "train_data_path",
    "root": 11,
    "root_id": "train-s02-batch-0012-autobot-full",
    "v2": "data/train-s02-batch-0012-autobot-full/h5",
    "v3": "data/train-s02-batch-0012-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08",
    "v3": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd"
   },
   {
    "field": "basis",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "c36c94281245abaf0c72dc9eefedfa2355707fc33ac7e74847fe6ebf1a58c927",
    "v3": "89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8"
   },
   {
    "field": "file_list_sha_label",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full"
   },
   {
    "field": "repack",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 23149350912,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0013-autobot-full.json",
       "sha256": "4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "22743ba2f6795888f840b92b34de2f1b58623e192edc5557bf231ee82d55efb0"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0013-autobot-full.jsonl",
       "sha256": "261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33"
      }
     },
     "ledger_artifact_id": "15eb1d56c350496bb48cefcbe5d74436"
    }
   },
   {
    "field": "token",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "af531d2c53d34bc090a8ff281031c1a0",
    "v3": "da1e0d18ea724ded83f462f0f488ee23"
   },
   {
    "field": "train_data_path",
    "root": 12,
    "root_id": "train-s02-batch-0013-autobot-full",
    "v2": "data/train-s02-batch-0013-autobot-full/h5",
    "v3": "data/train-s02-batch-0013-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699",
    "v3": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49"
   },
   {
    "field": "basis",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "0e615704cd1c46a7f88f726aaf849077628577fa6cefed93e37fe7f82ea56dd8",
    "v3": "a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb"
   },
   {
    "field": "file_list_sha_label",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full"
   },
   {
    "field": "repack",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 24158142464,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0014-autobot-full.json",
       "sha256": "e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0014-autobot-full.jsonl",
       "sha256": "aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be"
      }
     },
     "ledger_artifact_id": "7d6def9bb77f452394a4ecef092a030b"
    }
   },
   {
    "field": "token",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "54d0f2e6740742678c759182d164d76e",
    "v3": "708252d39eb143eeb6eae5ba54b477cb"
   },
   {
    "field": "train_data_path",
    "root": 13,
    "root_id": "train-s02-batch-0014-autobot-full",
    "v2": "data/train-s02-batch-0014-autobot-full/h5",
    "v3": "data/train-s02-batch-0014-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426",
    "v3": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc"
   },
   {
    "field": "basis",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "b9485ff81d8224a08dea2db65545391fc471918d927f5cc0dd6c936432d55e01",
    "v3": "6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc"
   },
   {
    "field": "file_list_sha_label",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full"
   },
   {
    "field": "repack",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 29847076864,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0015-autobot-full.json",
       "sha256": "9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0015-autobot-full.jsonl",
       "sha256": "bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a"
      }
     },
     "ledger_artifact_id": "c186858950a84941a37e0c6257091dbe"
    }
   },
   {
    "field": "token",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "49b59e15c8c5428a885ce9fec6f75fe4",
    "v3": "451f232756eb4769a7cdbc246183fa0b"
   },
   {
    "field": "train_data_path",
    "root": 14,
    "root_id": "train-s02-batch-0015-autobot-full",
    "v2": "data/train-s02-batch-0015-autobot-full/h5",
    "v3": "data/train-s02-batch-0015-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d",
    "v3": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e"
   },
   {
    "field": "basis",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "3e9a3d41df876dfd80a1e81d1a912dbb3668f24a6808e6b7a99491ad54912947",
    "v3": "fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994"
   },
   {
    "field": "file_list_sha_label",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full"
   },
   {
    "field": "repack",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 21455101952,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0016-autobot-full.json",
       "sha256": "a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "887e3ea833f9bc8c7360080cba3f05bfa649ca2774bd1c29119c8cd5666d4710"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0016-autobot-full.jsonl",
       "sha256": "d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d"
      }
     },
     "ledger_artifact_id": "5dde4ce7d41f4b0fbb1839c3f1a98ceb"
    }
   },
   {
    "field": "token",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "644dd476104d4a52989b7910de3391cd",
    "v3": "8ced0c5c3c6f4754a07a76da4658baf5"
   },
   {
    "field": "train_data_path",
    "root": 15,
    "root_id": "train-s02-batch-0016-autobot-full",
    "v2": "data/train-s02-batch-0016-autobot-full/h5",
    "v3": "data/train-s02-batch-0016-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b",
    "v3": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13"
   },
   {
    "field": "basis",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "e2b60303b9d5957a2ffe6d84d4ac07ad026dd4ba84a43c5af9d82f52bd4321c9",
    "v3": "1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c"
   },
   {
    "field": "file_list_sha_label",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full"
   },
   {
    "field": "repack",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 29031796736,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0017-autobot-full.json",
       "sha256": "006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0017-autobot-full.jsonl",
       "sha256": "a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2"
      }
     },
     "ledger_artifact_id": "fca064ec80f442bc81104b62acc242f2"
    }
   },
   {
    "field": "token",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "3c48bef48ff145f2945d556939ef674b",
    "v3": "39fce0e7faea487fb90a38eea971dd2a"
   },
   {
    "field": "train_data_path",
    "root": 16,
    "root_id": "train-s02-batch-0017-autobot-full",
    "v2": "data/train-s02-batch-0017-autobot-full/h5",
    "v3": "data/train-s02-batch-0017-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d",
    "v3": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0"
   },
   {
    "field": "basis",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "cd1b1f96b6b2a24f7dcd5700459e1e7f876c4f641a39fe47d78a578ebca4d8f6",
    "v3": "548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469"
   },
   {
    "field": "file_list_sha_label",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full"
   },
   {
    "field": "repack",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25748590592,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0018-autobot-full.json",
       "sha256": "f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "2e4d5141261b3fc9e8b2989c432edc14c340523b9a4912585b0ecdf3ae348c05"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0018-autobot-full.jsonl",
       "sha256": "08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77"
      }
     },
     "ledger_artifact_id": "c7526d067fbe4c21962fc57ecb061e04"
    }
   },
   {
    "field": "token",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "f1f06e51df35423592590990c87e6a79",
    "v3": "b9d20b25fab8427db55c908ec35764f7"
   },
   {
    "field": "train_data_path",
    "root": 17,
    "root_id": "train-s02-batch-0018-autobot-full",
    "v2": "data/train-s02-batch-0018-autobot-full/h5",
    "v3": "data/train-s02-batch-0018-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c",
    "v3": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50"
   },
   {
    "field": "basis",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "c73c499aef5304ec0a34e3fd671fdbd95e3fc9aa0e845a4453a613b1d7b012b8",
    "v3": "d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8"
   },
   {
    "field": "file_list_sha_label",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full"
   },
   {
    "field": "repack",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 25360031744,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0019-autobot-full.json",
       "sha256": "a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0019-autobot-full.jsonl",
       "sha256": "40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7"
      }
     },
     "ledger_artifact_id": "6f6f3907f90b4f8f9ade0d84661f3f4a"
    }
   },
   {
    "field": "token",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "4f3adddcd188461c85d48e6cb183c63a",
    "v3": "1476bcbaa311449b8d349f057e9e8d35"
   },
   {
    "field": "train_data_path",
    "root": 18,
    "root_id": "train-s02-batch-0019-autobot-full",
    "v2": "data/train-s02-batch-0019-autobot-full/h5",
    "v3": "data/train-s02-batch-0019-autobot-full/h5_trainorder"
   },
   {
    "field": "artifact_sha256",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37",
    "v3": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544"
   },
   {
    "field": "basis",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json",
     "sha256": "f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7"
    },
    "v3": {
     "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md",
     "sha256": "__CL107_PENDING_USER_SIGNATURE__"
    }
   },
   {
    "field": "basis_kind",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "batch receipt, PASS + COMMITTED",
    "v3": "user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)"
   },
   {
    "field": "content_sha_label",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)"
   },
   {
    "field": "file_list_sha256",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "9f6414405cb9c23905b10b3951421c3042e021cdc45a49164d0e11fb6ec437ee",
    "v3": "03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52"
   },
   {
    "field": "file_list_sha_label",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "本次当前读取的登记值",
    "v3": "new file_list.pkl SHA-256 from the repack verify output"
   },
   {
    "field": "h5_dir",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full",
    "v3": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full"
   },
   {
    "field": "repack",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "<absent>",
    "v3": {
     "committed_bytes": 21454852096,
     "evidence": {
      "done": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/done/train-s02-batch-0020-autobot-full.json",
       "sha256": "bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d"
      },
      "rows": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/8cc2dfc81e8c4c5d_rows.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/rows.jsonl",
       "sha256": "4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d"
      },
      "verify": {
       "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl",
       "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL106_repack/verify/train-s02-batch-0020-autobot-full.jsonl",
       "sha256": "209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f"
      }
     },
     "ledger_artifact_id": "e7b74c46fd2f421cbe702cc076d1cc9d"
    }
   },
   {
    "field": "token",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "015b0a94d77f4d8ba169ef0a00304ff1",
    "v3": "6d877bfd093f47759db94ebbde3fb2a9"
   },
   {
    "field": "train_data_path",
    "root": 19,
    "root_id": "train-s02-batch-0020-autobot-full",
    "v2": "data/train-s02-batch-0020-autobot-full/h5",
    "v3": "data/train-s02-batch-0020-autobot-full/h5_trainorder"
   }
  ],
  "fields_outside_the_ruled_list": [],
  "note": "token and ledger_state follow the new root (remote_formal_start.py:238-241 checks them against the live ledger with the new h5_dir); confirmed by the 2026-11-07 pair ruling; acceptance_state COMMITTED for all 20 (run_t8.py:191 unchanged)",
  "v2": {
   "path": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
   "sha256": "8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67"
  },
  "v3": {
   "path": "cl107_formal_v3/T8_ROOTS_V3.json",
   "sha256": "8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5"
  }
 },
 "same_count": 458,
 "same_paths": [
  "application.decisions.formal_stage_cap_bytes",
  "application.decisions.gpu_allocator_limit_mib",
  "application.decisions.memory_constraint_f8_3",
  "application.decisions.others_on_card_policy",
  "application.decisions.run_wait_s",
  "application.formal_stage_cap_bytes",
  "application.preregistered_recovery_reasons",
  "application.runs[0].budget_failure_retention_reserve_bytes",
  "application.runs[0].budget_log_reserve_bytes",
  "application.runs[0].budget_recovery_copy_reserve_bytes",
  "application.runs[0].budget_reservation_bytes",
  "application.runs[0].budget_save_hard_limit_bytes",
  "application.runs[0].budget_verification_reserve_bytes",
  "application.runs[0].devices",
  "application.runs[0].gpu_allocator_limit_mib",
  "application.runs[0].seed",
  "application.schema",
  "application.stage_name",
  "config.accelerator",
  "config.accumulate_grad_batches",
  "config.approved_environment_exceptions[0].kind",
  "config.approved_environment_exceptions[0].metadata_version",
  "config.approved_environment_exceptions[0].module",
  "config.approved_environment_exceptions[0].real_path",
  "config.approved_environment_exceptions[0].sha256",
  "config.approved_environment_exceptions[0].version_attribute",
  "config.approved_environment_exceptions[1].kind",
  "config.approved_environment_exceptions[1].metadata_version",
  "config.approved_environment_exceptions[1].module",
  "config.approved_environment_exceptions[1].real_path",
  "config.approved_environment_exceptions[1].sha256",
  "config.approved_environment_exceptions[1].version_attribute",
  "config.approved_environment_exceptions[2].kind",
  "config.approved_environment_exceptions[2].module",
  "config.approved_environment_exceptions[2].real_path",
  "config.approved_environment_exceptions[2].sha256",
  "config.approved_environment_exceptions[3].kind",
  "config.approved_environment_exceptions[3].metadata_version",
  "config.approved_environment_exceptions[3].module",
  "config.approved_environment_exceptions[3].real_path",
  "config.approved_environment_exceptions[3].sha256",
  "config.approved_environment_exceptions[3].version_attribute",
  "config.approved_environment_exceptions[4].kind",
  "config.approved_environment_exceptions[4].module",
  "config.approved_environment_exceptions[4].real_path",
  "config.approved_environment_exceptions[4].sha256",
  "config.approved_verification_rule_version",
  "config.bound_import_sha256.lightning_fabric/connector.py",
  "config.bound_import_sha256.lightning_fabric/plugins/io/torch_io.py",
  "config.bound_import_sha256.lightning_fabric/plugins/precision/precision.py",
  "config.bound_import_sha256.lightning_fabric/utilities/data.py",
  "config.bound_import_sha256.lightning_fabric/utilities/seed.py",
  "config.bound_import_sha256.pytorch_lightning/callbacks/model_checkpoint.py",
  "config.bound_import_sha256.pytorch_lightning/plugins/precision/precision.py",
  "config.bound_import_sha256.pytorch_lightning/strategies/single_device.py",
  "config.bound_import_sha256.pytorch_lightning/strategies/strategy.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/accelerator_connector.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/callback_connector.py",
  "config.bound_import_sha256.pytorch_lightning/trainer/connectors/checkpoint_connector.py",
  "config.bound_import_sha256.pytorch_lightning/utilities/data.py",
  "config.bound_import_sha256.torch/optim/adam.py",
  "config.bound_import_sha256.torch/optim/lr_scheduler.py",
  "config.bound_import_sha256.torch/serialization.py",
  "config.bound_import_sha256.torch/utils/data/distributed.py",
  "config.bound_import_sha256.torch/utils/data/sampler.py",
  "config.bound_source_sha256.unitraj/configs/config.yaml",
  "config.bound_source_sha256.unitraj/configs/method/autobot.yaml",
  "config.bound_source_sha256.unitraj/datasets/__init__.py",
  "config.bound_source_sha256.unitraj/datasets/autobot_dataset.py",
  "config.bound_source_sha256.unitraj/datasets/base_dataset.py",
  "config.bound_source_sha256.unitraj/datasets/common_utils.py",
  "config.bound_source_sha256.unitraj/datasets/types.py",
  "config.bound_source_sha256.unitraj/models/__init__.py",
  "config.bound_source_sha256.unitraj/models/autobot/__init__.py",
  "config.bound_source_sha256.unitraj/models/autobot/autobot.py",
  "config.bound_source_sha256.unitraj/models/base_model/__init__.py",
  "config.bound_source_sha256.unitraj/models/base_model/base_model.py",
  "config.bound_source_sha256.unitraj/train.py",
  "config.bound_source_sha256.unitraj/utils/__init__.py",
  "config.bound_source_sha256.unitraj/utils/utils.py",
  "config.bound_source_sha256.unitraj/utils/visualization.py",
  "config.budget_failure_retention_reserve_bytes",
  "config.budget_log_reserve_bytes",
  "config.budget_recovery_copy_reserve_bytes",
  "config.budget_reservation_bytes",
  "config.budget_save_hard_limit_bytes",
  "config.budget_verification_reserve_bytes",
  "config.cache_path",
  "config.checkpoint_monitor",
  "config.coverage_declared",
  "config.debug",
  "config.devices",
  "config.drop_last",
  "config.entry_code_sha256.entry_budget.py",
  "config.entry_code_sha256.entry_checkpoint.py",
  "config.entry_code_sha256.entry_config.py",
  "config.entry_code_sha256.entry_determinism.py",
  "config.entry_code_sha256.entry_env.py",
  "config.entry_code_sha256.entry_launcher.py",
  "config.entry_code_sha256.entry_ledger.py",
  "config.entry_code_sha256.entry_lr_adapter.py",
  "config.entry_code_sha256.entry_samples.py",
  "config.entry_code_sha256.entry_stop.py",
  "config.entry_code_sha256.entry_verification.py",
  "config.entry_code_sha256.lineage_check.py",
  "config.entry_code_sha256.train_entry.py",
  "config.first_seed_lineage_sha256",
  "config.float32_matmul_precision",
  "config.formal_stage_cap_bytes",
  "config.frozen_h_manifest.sha256",
  "config.frozen_root_record.sha256",
  "config.gpu_allocator_limit_mib",
  "config.interpreter_path",
  "config.learning_rate",
  "config.ledger_endpoint.kind",
  "config.ledger_endpoint.path",
  "config.logger",
  "config.lr_scale_with_batch",
  "config.max_epochs",
  "config.method_yaml.path",
  "config.method_yaml.sha256",
  "config.multistep_lr_adapter",
  "config.num_sanity_val_steps",
  "config.parent_roots",
  "config.precision",
  "config.preregistered_recovery_reasons",
  "config.profiler",
  "config.remove_outliers",
  "config.required_process_env.CUBLAS_WORKSPACE_CONFIG",
  "config.required_process_env.CUDA_DEVICE_ORDER",
  "config.required_process_env.CUDA_VISIBLE_DEVICES",
  "config.required_process_env.PYTHONHASHSEED",
  "config.run_phase",
  "config.seed",
  "config.seed_policy.first",
  "config.seed_policy.required_followups",
  "config.segment",
  "config.site_pth_bindings.files.__editable__.metadrive_simulator-0.4.3.pth",
  "config.site_pth_bindings.files.__editable__.scenarionet-0.0.1.pth",
  "config.site_pth_bindings.files._cuda_bindings_redirector.pth",
  "config.site_pth_bindings.files.distutils-precedence.pth",
  "config.site_pth_bindings.purelib",
  "config.stage_name",
  "config.stage_test_cap_bytes",
  "config.strategy",
  "config.test_application",
  "config.train_batch_size",
  "config.train_roots[0].h_count",
  "config.train_roots[0].max_data_num",
  "config.train_roots[0].root_id",
  "config.train_roots[0].starting_frame",
  "config.train_roots[10].h_count",
  "config.train_roots[10].max_data_num",
  "config.train_roots[10].root_id",
  "config.train_roots[10].starting_frame",
  "config.train_roots[11].h_count",
  "config.train_roots[11].max_data_num",
  "config.train_roots[11].root_id",
  "config.train_roots[11].starting_frame",
  "config.train_roots[12].h_count",
  "config.train_roots[12].max_data_num",
  "config.train_roots[12].root_id",
  "config.train_roots[12].starting_frame",
  "config.train_roots[13].h_count",
  "config.train_roots[13].max_data_num",
  "config.train_roots[13].root_id",
  "config.train_roots[13].starting_frame",
  "config.train_roots[14].h_count",
  "config.train_roots[14].max_data_num",
  "config.train_roots[14].root_id",
  "config.train_roots[14].starting_frame",
  "config.train_roots[15].h_count",
  "config.train_roots[15].max_data_num",
  "config.train_roots[15].root_id",
  "config.train_roots[15].starting_frame",
  "config.train_roots[16].h_count",
  "config.train_roots[16].max_data_num",
  "config.train_roots[16].root_id",
  "config.train_roots[16].starting_frame",
  "config.train_roots[17].h_count",
  "config.train_roots[17].max_data_num",
  "config.train_roots[17].root_id",
  "config.train_roots[17].starting_frame",
  "config.train_roots[18].h_count",
  "config.train_roots[18].max_data_num",
  "config.train_roots[18].root_id",
  "config.train_roots[18].starting_frame",
  "config.train_roots[19].h_count",
  "config.train_roots[19].max_data_num",
  "config.train_roots[19].root_id",
  "config.train_roots[19].starting_frame",
  "config.train_roots[1].h_count",
  "config.train_roots[1].max_data_num",
  "config.train_roots[1].root_id",
  "config.train_roots[1].starting_frame",
  "config.train_roots[2].h_count",
  "config.train_roots[2].max_data_num",
  "config.train_roots[2].root_id",
  "config.train_roots[2].starting_frame",
  "config.train_roots[3].h_count",
  "config.train_roots[3].max_data_num",
  "config.train_roots[3].root_id",
  "config.train_roots[3].starting_frame",
  "config.train_roots[4].h_count",
  "config.train_roots[4].max_data_num",
  "config.train_roots[4].root_id",
  "config.train_roots[4].starting_frame",
  "config.train_roots[5].h_count",
  "config.train_roots[5].max_data_num",
  "config.train_roots[5].root_id",
  "config.train_roots[5].starting_frame",
  "config.train_roots[6].h_count",
  "config.train_roots[6].max_data_num",
  "config.train_roots[6].root_id",
  "config.train_roots[6].starting_frame",
  "config.train_roots[7].h_count",
  "config.train_roots[7].max_data_num",
  "config.train_roots[7].root_id",
  "config.train_roots[7].starting_frame",
  "config.train_roots[8].h_count",
  "config.train_roots[8].max_data_num",
  "config.train_roots[8].root_id",
  "config.train_roots[8].starting_frame",
  "config.train_roots[9].h_count",
  "config.train_roots[9].max_data_num",
  "config.train_roots[9].root_id",
  "config.train_roots[9].starting_frame",
  "config.train_shuffle",
  "config.unitraj_root",
  "config.upstream_config_yaml.path",
  "config.upstream_config_yaml.sha256",
  "config.use_cache",
  "config.verification_roots",
  "payload.batch",
  "payload.caps.file_list",
  "payload.caps.other",
  "payload.caps.run_output",
  "payload.common.accumulate_grad_batches",
  "payload.common.approved_environment_exceptions[0].kind",
  "payload.common.approved_environment_exceptions[0].metadata_version",
  "payload.common.approved_environment_exceptions[0].module",
  "payload.common.approved_environment_exceptions[0].real_path",
  "payload.common.approved_environment_exceptions[0].sha256",
  "payload.common.approved_environment_exceptions[0].version_attribute",
  "payload.common.approved_environment_exceptions[1].kind",
  "payload.common.approved_environment_exceptions[1].metadata_version",
  "payload.common.approved_environment_exceptions[1].module",
  "payload.common.approved_environment_exceptions[1].real_path",
  "payload.common.approved_environment_exceptions[1].sha256",
  "payload.common.approved_environment_exceptions[1].version_attribute",
  "payload.common.approved_environment_exceptions[2].kind",
  "payload.common.approved_environment_exceptions[2].module",
  "payload.common.approved_environment_exceptions[2].real_path",
  "payload.common.approved_environment_exceptions[2].sha256",
  "payload.common.approved_environment_exceptions[3].kind",
  "payload.common.approved_environment_exceptions[3].metadata_version",
  "payload.common.approved_environment_exceptions[3].module",
  "payload.common.approved_environment_exceptions[3].real_path",
  "payload.common.approved_environment_exceptions[3].sha256",
  "payload.common.approved_environment_exceptions[3].version_attribute",
  "payload.common.approved_environment_exceptions[4].kind",
  "payload.common.approved_environment_exceptions[4].module",
  "payload.common.approved_environment_exceptions[4].real_path",
  "payload.common.approved_environment_exceptions[4].sha256",
  "payload.common.bound_import_sha256.lightning_fabric/connector.py",
  "payload.common.bound_import_sha256.lightning_fabric/plugins/io/torch_io.py",
  "payload.common.bound_import_sha256.lightning_fabric/plugins/precision/precision.py",
  "payload.common.bound_import_sha256.lightning_fabric/utilities/data.py",
  "payload.common.bound_import_sha256.lightning_fabric/utilities/seed.py",
  "payload.common.bound_import_sha256.pytorch_lightning/callbacks/model_checkpoint.py",
  "payload.common.bound_import_sha256.pytorch_lightning/plugins/precision/precision.py",
  "payload.common.bound_import_sha256.pytorch_lightning/strategies/single_device.py",
  "payload.common.bound_import_sha256.pytorch_lightning/strategies/strategy.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/accelerator_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/callback_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/trainer/connectors/checkpoint_connector.py",
  "payload.common.bound_import_sha256.pytorch_lightning/utilities/data.py",
  "payload.common.bound_import_sha256.torch/optim/adam.py",
  "payload.common.bound_import_sha256.torch/optim/lr_scheduler.py",
  "payload.common.bound_import_sha256.torch/serialization.py",
  "payload.common.bound_import_sha256.torch/utils/data/distributed.py",
  "payload.common.bound_import_sha256.torch/utils/data/sampler.py",
  "payload.common.bound_source_sha256.unitraj/configs/config.yaml",
  "payload.common.bound_source_sha256.unitraj/configs/method/autobot.yaml",
  "payload.common.bound_source_sha256.unitraj/datasets/__init__.py",
  "payload.common.bound_source_sha256.unitraj/datasets/autobot_dataset.py",
  "payload.common.bound_source_sha256.unitraj/datasets/base_dataset.py",
  "payload.common.bound_source_sha256.unitraj/datasets/common_utils.py",
  "payload.common.bound_source_sha256.unitraj/datasets/types.py",
  "payload.common.bound_source_sha256.unitraj/models/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/autobot/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/autobot/autobot.py",
  "payload.common.bound_source_sha256.unitraj/models/base_model/__init__.py",
  "payload.common.bound_source_sha256.unitraj/models/base_model/base_model.py",
  "payload.common.bound_source_sha256.unitraj/train.py",
  "payload.common.bound_source_sha256.unitraj/utils/__init__.py",
  "payload.common.bound_source_sha256.unitraj/utils/utils.py",
  "payload.common.bound_source_sha256.unitraj/utils/visualization.py",
  "payload.common.budget_failure_retention_reserve_bytes",
  "payload.common.budget_log_reserve_bytes",
  "payload.common.budget_recovery_copy_reserve_bytes",
  "payload.common.budget_save_hard_limit_bytes",
  "payload.common.budget_verification_reserve_bytes",
  "payload.common.cache_path",
  "payload.common.debug",
  "payload.common.drop_last",
  "payload.common.first_seed_lineage_sha256",
  "payload.common.float32_matmul_precision",
  "payload.common.formal_stage_cap_bytes",
  "payload.common.gpu_allocator_limit_mib",
  "payload.common.interpreter_path",
  "payload.common.learning_rate",
  "payload.common.ledger_endpoint.kind",
  "payload.common.ledger_endpoint.path",
  "payload.common.logger",
  "payload.common.lr_scale_with_batch",
  "payload.common.method_yaml.path",
  "payload.common.method_yaml.sha256",
  "payload.common.multistep_lr_adapter",
  "payload.common.precision",
  "payload.common.preregistered_recovery_reasons",
  "payload.common.profiler",
  "payload.common.run_phase",
  "payload.common.seed",
  "payload.common.site_pth_bindings.files.__editable__.metadrive_simulator-0.4.3.pth",
  "payload.common.site_pth_bindings.files.__editable__.scenarionet-0.0.1.pth",
  "payload.common.site_pth_bindings.files._cuda_bindings_redirector.pth",
  "payload.common.site_pth_bindings.files.distutils-precedence.pth",
  "payload.common.site_pth_bindings.purelib",
  "payload.common.strategy",
  "payload.common.train_shuffle",
  "payload.common.unitraj_root",
  "payload.common.upstream_config_yaml.path",
  "payload.common.upstream_config_yaml.sha256",
  "payload.common.use_cache",
  "payload.decisions.formal_stage_cap_bytes",
  "payload.decisions.gpu_allocator_limit_mib",
  "payload.decisions.memory_constraint_f8_3",
  "payload.decisions.others_on_card_policy",
  "payload.decisions.run_wait_s",
  "payload.entry_code_sha256.entry_budget.py",
  "payload.entry_code_sha256.entry_checkpoint.py",
  "payload.entry_code_sha256.entry_config.py",
  "payload.entry_code_sha256.entry_determinism.py",
  "payload.entry_code_sha256.entry_env.py",
  "payload.entry_code_sha256.entry_launcher.py",
  "payload.entry_code_sha256.entry_ledger.py",
  "payload.entry_code_sha256.entry_lr_adapter.py",
  "payload.entry_code_sha256.entry_samples.py",
  "payload.entry_code_sha256.entry_stop.py",
  "payload.entry_code_sha256.entry_verification.py",
  "payload.entry_code_sha256.lineage_check.py",
  "payload.entry_code_sha256.train_entry.py",
  "payload.gpu_target.bus_id",
  "payload.gpu_target.index",
  "payload.gpu_target.logical",
  "payload.gpu_target.name",
  "payload.gpu_target.order",
  "payload.gpu_target.proc_root",
  "payload.gpu_target.unattributed_mib",
  "payload.gpu_target.visible",
  "payload.interpreter",
  "payload.ledger.cap_bytes",
  "payload.ledger.fixed_overhead_bytes",
  "payload.ledger.socket",
  "payload.ledger.stage",
  "payload.mps_name",
  "payload.parent",
  "payload.rng_sources",
  "payload.runs[0].accelerator",
  "payload.runs[0].devices",
  "payload.runs[0].env.CUBLAS_WORKSPACE_CONFIG",
  "payload.runs[0].env.CUDA_DEVICE_ORDER",
  "payload.runs[0].env.CUDA_VISIBLE_DEVICES",
  "payload.runs[0].env.PYTHONHASHSEED",
  "payload.runs[0].mode",
  "payload.runs[0].reservation",
  "payload.samples",
  "payload.schema",
  "payload.steps[0].kind",
  "payload.target_epochs",
  "payload.wait.interval",
  "payload.wait.limit",
  "payload.wait.poll",
  "payload.wait.sample",
  "runner.BATCH",
  "runner.BINDINGS[0].path",
  "runner.BINDINGS[0].sha256",
  "runner.BINDINGS[2].path",
  "runner.BINDINGS[2].sha256",
  "runner.BINDINGS[3].path",
  "runner.BINDINGS[3].sha256",
  "runner.BINDINGS[4].path",
  "runner.BINDINGS[4].sha256",
  "runner.BINDINGS[5].path",
  "runner.BINDINGS[5].sha256",
  "runner.BINDINGS[6].path",
  "runner.BINDINGS[6].sha256",
  "runner.BINDINGS[7].path",
  "runner.BINDINGS[7].sha256",
  "runner.BINDINGS[8].path",
  "runner.BINDINGS[8].sha256",
  "runner.BINDINGS[9].path",
  "runner.BINDINGS[9].sha256",
  "runner.CAPS.file_list",
  "runner.CAPS.other",
  "runner.CAPS.run_output",
  "runner.DECISIONS.formal_stage_cap_bytes",
  "runner.DECISIONS.gpu_allocator_limit_mib",
  "runner.DECISIONS.memory_constraint_f8_3",
  "runner.DECISIONS.others_on_card_policy",
  "runner.DECISIONS.run_wait_s",
  "runner.GPU_ENV.CUBLAS_WORKSPACE_CONFIG",
  "runner.GPU_ENV.CUDA_DEVICE_ORDER",
  "runner.GPU_ENV.CUDA_VISIBLE_DEVICES",
  "runner.GPU_ENV.PYTHONHASHSEED",
  "runner.GPU_TARGET.bus_id",
  "runner.GPU_TARGET.index",
  "runner.GPU_TARGET.logical",
  "runner.GPU_TARGET.name",
  "runner.GPU_TARGET.order",
  "runner.GPU_TARGET.proc_root",
  "runner.GPU_TARGET.unattributed_mib",
  "runner.GPU_TARGET.visible",
  "runner.N_SAMPLES",
  "runner.PARENT",
  "runner.PATHS.cache_path",
  "runner.PATHS.interpreter",
  "runner.PATHS.project_root",
  "runner.PATHS.socket",
  "runner.PATHS.unitraj_root",
  "runner.RESERVATION",
  "runner.REV10_SHA.entry_budget.py",
  "runner.REV10_SHA.entry_checkpoint.py",
  "runner.REV10_SHA.entry_config.py",
  "runner.REV10_SHA.entry_determinism.py",
  "runner.REV10_SHA.entry_env.py",
  "runner.REV10_SHA.entry_launcher.py",
  "runner.REV10_SHA.entry_ledger.py",
  "runner.REV10_SHA.entry_lr_adapter.py",
  "runner.REV10_SHA.entry_samples.py",
  "runner.REV10_SHA.entry_stop.py",
  "runner.REV10_SHA.entry_verification.py",
  "runner.REV10_SHA.lineage_check.py",
  "runner.REV10_SHA.train_entry.py",
  "runner.RUN_MODE",
  "runner.SRC_REL",
  "runner.SSH_TIMEOUT_S",
  "runner.STAGE",
  "runner.SUB_RESERVES.budget_failure_retention_reserve_bytes",
  "runner.SUB_RESERVES.budget_log_reserve_bytes",
  "runner.SUB_RESERVES.budget_recovery_copy_reserve_bytes",
  "runner.SUB_RESERVES.budget_save_hard_limit_bytes",
  "runner.SUB_RESERVES.budget_verification_reserve_bytes",
  "runner.TARGET_EPOCHS",
  "runner.TEMPLATE_REL",
  "runner.TOOL_REL",
  "runner.WAIT"
 ],
 "schema": "cl107-config-diff-v2-to-v3-v1",
 "v3_freezable": false,
 "v3_pending_roots": []
}
```

### B11. `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md` (full text, SHA-256 93306d2f4deff50626d2ecb9e417b06870644c7b70b317e6e4c92fad90268dd1)

```markdown
# 正式运行申请 v3 草稿（2026-11-07，不可冻结，启动未授权）

本草稿申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。

**这次是从头运行：**
- `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
- 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。

**本草稿目前不可冻结，只剩一个原因：** 冻结等价补充还没有签字，20 根的 `basis` SHA 是占位值。这是唯一的占位。

20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。在签字之前，`run_formal_v3.py` 在本地检查这一步就会拒绝，做不出 stdin，所以也没有可批准的 stdin SHA。

本草稿沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`：共 96 处不同，458 处相同，`outside_allowed` 为空。

依据：
- 裁定 `RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；
- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；
- 用户本日对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建。

## (a) 配置：与 v2 不同的全部字段

### a1. 启动作业与已裁定值

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行，不与旧运行冲突 |
| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；以预跑判定 `workers4_confirmed` 为前提 |
| `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
| `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `8aca303b…`（本稿版本，签字后会变） | 裁定 B.2 a |
| stdin SHA | `91fcfb1f…` | 暂无（`PENDING`） | 见上 |

其余 a1 值都与 v2 相同：`target_epochs`、`samples`、`batch`、`expected_steps_per_epoch`、`expected_tail_samples`、`SSH_TIMEOUT_S`、`stage`、`reservation_bytes`、`deploy_ceiling_bytes`、`floor_bytes`、`account`、`hostname`、`rng_sources`、`decisions` 的其余 5 项、`paths` 的其余项、`wait.*`、`caps.*`、`gpu_target.*`、`logind.*`。

### a2. 入口配置：63 个字段中不同的字段

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `exp_name` | `"cl99-formal-s20261006"` | `"cl107-formal-v3-s20261006"` | 裁定 B.2 |
| `load_num_workers` | `2` | `4` | 同上 |
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行 |
| `output_dir` | `…/runtime/task_CL99_formal/formal-s20261006-main` | `…/runtime/task_CL107_formal_v3/formal-s20261006-v3` | 新写入域 |
| `write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新写入域 |
| `controlled_stop.control_path` | `…/task_CL99_formal/control/formal-s20261006-main.stop_request.json` | `…/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json` | 本运行专用，在写入域之外 |
| `formal_run_application.path` | `…/task_CL99_formal/frozen/formal_application.json` | `…/task_CL107_formal_v3/frozen/formal_application.json` | 由部署目录派生 |
| `formal_run_application.sha256` | `4e3e74bf…6971` | `739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246` | 机器申请改了运行身份、路径和 workers，SHA 随之改变 |
| `frozen_h_manifest.path`、`frozen_root_record.path` | `…/task_CL99_formal/frozen/…` | `…/task_CL107_formal_v3/frozen/…` | 由部署目录派生 |
| `frozen_h_manifest.sha256`、`frozen_root_record.sha256` | 启动时生成 | 启动时生成 | 规则不变（a4）。v3 的内容会与 v2 不同：manifest 行带新 `artifact_sha256`，根记录带新 `file_list_sha256` 和新 `basis` |
| `train_roots[i].h5_dir` | `P/data/h5/<root_id>` | `P/data/h5_trainorder/<root_id>` | 新根（20 根已填） |
| `train_roots[i].train_data_path` | `data/<root_id>/h5` | `data/<root_id>/h5_trainorder` | 经 `train_entry.py:277–291` 解析，正好得到新 `h5_dir` |
| `train_roots[i].artifact_sha256` | 旧 `0.h5` SHA | 新 `0.h5` SHA | 来自等价表（20 根已填） |

其余字段都与 v2 相同，包括：
- `entry_code_sha256`（rev10 的 13 个文件一个都没改）；
- `train_roots[i]` 的 `root_id`、`h_count`、`max_data_num`、`starting_frame` 和根的顺序；
- seed、batch、学习率、精度；
- 全部 bound SHA 和环境例外；
- 预算子预留。

本草稿的完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1…`）。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。

### a3. 根表（新文件 `T8_ROOTS_V3.json`，旧表不动）

每根写入以下内容：

| 字段 | v3 的值 |
|---|---|
| `h5_dir`、`train_data_path` | 新值 |
| `artifact_sha256` | 新 `0.h5` 的 SHA |
| `file_list_sha256` | 新 `file_list.pkl` 的 SHA |
| `ledger_state` / `acceptance_state` | `COMMITTED` / `COMMITTED`，20 根一律如此（v2 普通根的约定；0001、0008 在 v2 中是 (CLOSED_RESIDUAL, ACCEPTED)，在 v3 中也改为这一组合） |
| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: <签字后的 SHA>}`。签字前写占位值 `__CL107_PENDING_USER_SIGNATURE__` |
| `v2` | v2 的原值，原样保留 |
| `repack` | 账本 `artifact_id` 和证据 |

签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷。

`token` 与 `ledger_state` 写的是新根在证据中的实际值：重排 token，状态 COMMITTED。启动的账本检查（`remote_formal_start.py:238–241`）会用新 `h5_dir` 去核对实时账本。这一写法已获用户确认。

### a4. 冻结文件与 stdin 绑定

| 项 | 状态 |
|---|---|
| 冻结清单的生成规则 | 不变，仍是 `remote_formal_start.py:493–529` 和 `637–639`，文件未改，0 行改动 |
| 启动作业 `job_formal.py` | 不变，`de7f8d0d…` |
| `formal_application.json` | SHA `739f4681…` |
| stdin | 暂无 |

## (b) 披露：沿用 v2 的 1–9 条，以下几处补充或改变

1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见 `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`：
   - 组、键、dtype、shape、字节、根 attrs 和 `file_list.pkl` 的键顺序都相同；
   - 物理布局和整文件 SHA 不同；
   - 小数据集的存放位置有偏移，只报告。

   服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。改为 4 是用户的同意，并以预跑判定为前提。预跑的判定规则如下：
   - samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2；
   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`。

   测量顺序固定为先 2 后 4，所以存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
3. **身份：** 启动前，预跑要确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同。
4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。

## (c) 已裁定与仍待补齐

1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 仍指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
3. **仍待补齐：** 等价补充的签字。另外，正式读取路径上的序列身份（顺序证据第 ③ 环）要等预跑。

门 3 待用户签定。服务器启动授权未授予。本草稿不申请启动。
```

### B12a. `cl107_formal_v3/job_prerun.py` (full text, SHA-256 dca198f8755d6c854acf089c5a9ea6148d912c0d5194d06072058ab8aa8649bc)

```python
#!/usr/bin/env python3
"""CL107 part C: the prerun job before the formal v3 start.  Data identity of the v3 config, then workers 2 and 4 on one root.
No model, no optimizer, no GPU (CUDA_VISIBLE_DEVICES='' from the start), no ledger call, no reservation.

argv: job_prerun.py JOB_DIR            the job (parent)
      job_prerun.py JOB_DIR identity   the identity step, run by the parent as its own process so the throughput passes are
                                       measured in a process that never held the full dataset
Writes only: JOB_DIR/{rows.jsonl, terminal.json, identity.stdout, identity.stderr} and <write_domain>/prerun/{config_v3.json,
frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}, each created exclusively.
Deletes nothing, signals nothing.  Takes flock(LOCK_EX|LOCK_NB) on the repack write domain's repack.process.lock for its life.

Everything that decides is the original code, deployed byte for byte and checked by SHA:
* frozen manifest and root record: read_frozen() of remote_formal_start.py with its helpers (definitions taken by ast and run
  here, nothing else of that file runs); the config: run_config() of job_formal.py the same way, over the v3 payload;
* the data read: rev10 entry_config.resolve, train_entry.load_runtime / check_bound_sources / check_read_layout /
  resolve_model_config, entry_determinism seeding and shuffle trace, rt.build_dataset, entry_samples.build_manifest and
  manifest_bytes (the functions train_entry uses for sample_manifest.jsonl), entry_samples.check_membership;
* the identity compare: compare_manifest_identity.main() (CL104, 93cae7ff), the new manifest handed over in memory;
* the throughput pass: job_repack.Job.loader_pass / evict / manifest_keys and resident_fraction (CL106r2, 2b177d61);
* the memory reading: proc_tree / proc_kib of tpack_wk_r2/job_rb.py and meminfo() of tpack_wk_r2/job_wk.py (M rule).
Terminal states: stopped_env, stopped_files, stopped_precondition, stopped_locked, stopped_frozen, stopped_config,
identity_mismatch, stopped_membership, workers4_confirmed, workers4_not_confirmed, inconclusive, error."""
import ast
import base64
import contextlib
import gc
import hashlib
import io
import json
import os
import stat
import subprocess
import sys
import threading
import time
from fractions import Fraction

NEW_MARK = '<new manifest in memory>'
FROZEN_SHA_FIELDS = ('frozen_h_manifest', 'frozen_root_record')
EXTRACT = {
    'remote_formal_start.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'bounded_read', 'sha', '_Anything', '_KeysOnly',
                               'file_list_rows', 'canonical_row', 'read_frozen'),
    'job_formal.py': ('run_config',),
    'job_rb.py': ('KIB', 'TEXT_CAP', 'proc_stat_ppid', 'proc_tree', 'proc_kib'),
    'job_wk.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'read_to_end', 'meminfo'),
}


class Stop(Exception):
    def __init__(self, state, **detail):
        Exception.__init__(self, state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False, default=repr) + '\n').encode('utf-8')


def write_new(path, data):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
    finally:
        os.close(fd)
    return sha_bytes(data)


def read_bytes(path):
    with open(path, 'rb') as fh:
        return fh.read()


def extract(path, names, ns):
    """Only the named top-level definitions of a bound file, in file order, run in `ns`; every name must be found once."""
    tree = ast.parse(read_bytes(path).decode('utf-8'))
    nodes, found = [], []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names:
            nodes.append(node)
            found.append(node.name)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            nodes.append(node)
            found.append(node.targets[0].id)
    if sorted(found) != sorted(names):
        raise RuntimeError('%s: found %s, wanted %s' % (path, sorted(found), sorted(names)))
    exec(compile(ast.Module(nodes, []), path, 'exec'), ns)
    return ns


# ------------------------------------------------------------------------------------------------ pure rules (tested locally)


def identity_compare(cmi, old_path, old_sha, new_bytes):
    """compare_manifest_identity.main() on the old manifest file and the new manifest bytes.  Its load() reads a file; the new
    manifest is handed over in memory instead, under the same checks load() makes (SHA, one JSON object per line, the four keys)."""
    original = cmi.load

    def load(path, want):
        if path != NEW_MARK:
            return original(path, want)
        if sha_bytes(new_bytes) != want:
            raise SystemExit('new manifest: SHA-256 differs from %s' % want)
        rows = [json.loads(line) for line in new_bytes.decode('utf-8').splitlines()]
        for n, row in enumerate(rows, 1):
            if set(row) != set(cmi.ROW_KEYS):
                raise SystemExit('new manifest line %d: fields %s' % (n, sorted(row)))
        return rows

    out = io.StringIO()
    cmi.load = load
    try:
        with contextlib.redirect_stdout(out):
            rc = cmi.main([old_path, old_sha, NEW_MARK, sha_bytes(new_bytes)])
        error = None
    except SystemExit as exc:
        rc, error = None, str(exc)
    finally:
        cmi.load = original
    lines = out.getvalue().strip().splitlines()
    result = json.loads(lines[-1]) if lines else None
    state = 'identity_passed' if rc == 0 and result and result.get('passed') is True else 'identity_mismatch'
    return {'state': state, 'returncode': rc, 'error': error, 'result': result, 'old_sha256': old_sha, 'new_sha256': sha_bytes(new_bytes),
            'new_rows': new_bytes.count(b'\n')}


def workers_verdict(p2, p4, resident_limit):
    """The CL107 C.3 rule.  Either pass not valid (resident at the timing start >= the limit, or not the exact count in request
    order) -> inconclusive.  Else samples/s(4) >= samples/s(2) and the workers-4 peak tree PSS <= M -> workers4_confirmed;
    otherwise workers4_not_confirmed (no fall back to 2: the user rules).  M = min(MemTotal, MemAvailable before the pass) / 2,
    compared as WK r2 does: over M is 2 x peak > min(...), in whole KiB.  A peak not read whole is not <= M."""
    reasons = []
    for label, p in (('2', p2), ('4', p4)):
        frac = (p.get('resident_at_start') or {}).get('fraction')
        if frac is None or frac >= resident_limit:
            reasons.append('workers %s: %r of the file resident when the timing started (limit %s)' % (label, frac, resident_limit))
        if p.get('samples') != p.get('requested') or p.get('in_request_order') is not True:
            reasons.append('workers %s: %r of %r samples, in request order %r' % (label, p.get('samples'), p.get('requested'), p.get('in_request_order')))
    base = {'resident_limit': resident_limit, 'order': 'workers 2 first, then 4: cache and order effects are not separated (WK r2 saw them strong)',
            'samples_per_s': {'2': p2.get('samples_per_s'), '4': p4.get('samples_per_s')},
            'peak_pss_kib': {'2': (p2.get('pss') or {}).get('peak_pss_kib'), '4': (p4.get('pss') or {}).get('peak_pss_kib')},
            'm_twice_kib': {'2': (p2.get('meminfo') or {}).get('m_twice_kib'), '4': (p4.get('meminfo') or {}).get('m_twice_kib')}}
    if reasons:
        return dict(base, state='inconclusive', reasons=reasons)
    s2, s4 = p2.get('samples_per_s'), p4.get('samples_per_s')
    peak, m_twice = base['peak_pss_kib']['4'], base['m_twice_kib']['4']
    faster = s2 is not None and s4 is not None and s4 >= s2
    fits = peak is not None and m_twice is not None and 2 * peak <= m_twice
    why = [] if faster else ['samples/s with 4 workers %r is below 2 workers %r' % (s4, s2)]
    why += [] if fits else ['workers 4 peak PSS %r KiB is over M (or not read whole); min(MemTotal, MemAvailable) %r KiB' % (peak, m_twice)]
    return dict(base, state='workers4_confirmed' if faster and fits else 'workers4_not_confirmed', faster=faster, peak_within_m=fits, reasons=why,
                m_kib={'4': None if m_twice is None else str(Fraction(m_twice, 2))})


# ------------------------------------------------------------------------------------------------ the job


class Job:
    def __init__(self, cfg):
        self.cfg, self.jd, self.t0 = cfg, cfg['job_dir'], time.monotonic()
        self.out = os.path.join(cfg['write_domain'], 'prerun')
        self.lock_fd = None

    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(time.monotonic() - self.t0, 3), pid=os.getpid())
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def path(self, name):
        return os.path.join(self.cfg['deploy_dir'], name)

    def end(self, state, **detail):
        record = {'state': state, 'detail': detail, 't_unix': time.time(), 'elapsed_s': round(time.monotonic() - self.t0, 3),
                  'note': 'a prerun result; it starts nothing, reserves nothing and accepts no data'}
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))
        try:
            self.log('terminal', state=state)
        except Exception:
            pass

    # --- checks before anything is read ----------------------------------------------------------------------
    def check_env(self):
        want = self.cfg['env']
        got = {k: os.environ.get(k) for k in want}
        if got != want:
            raise Stop('stopped_env', want=want, got=got)
        return got

    def check_files(self):
        bad = {}
        for name, want in sorted(self.cfg['files'].items()):
            got = sha_bytes(read_bytes(self.path(name)))
            if got != want:
                bad[name] = got
        if bad:
            raise Stop('stopped_files', differ=bad)
        return dict(self.cfg['files'])

    def precondition(self):
        c = self.cfg['precondition']
        try:
            data = read_bytes(c['rest_terminal'])
            state = json.loads(data.decode('utf-8')).get('state')
        except (OSError, ValueError) as exc:
            raise Stop('stopped_precondition', reason='rest terminal unreadable: %r' % exc, path=c['rest_terminal'])
        if state != c['rest_state']:
            raise Stop('stopped_precondition', reason='rest terminal state %r, needed %r' % (state, c['rest_state']), path=c['rest_terminal'])
        return {'rest_terminal': c['rest_terminal'], 'sha256': sha_bytes(data), 'state': state}

    def take_lock(self):
        import fcntl
        path = self.cfg['precondition']['process_lock']
        try:
            fd = os.open(path, os.O_RDWR)  # never created here: the repack job made it
        except OSError as exc:
            raise Stop('stopped_locked', reason='cannot open %s: %r' % (path, exc))
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise Stop('stopped_locked', reason='held by another process: %r' % exc, lock=path)
        self.lock_fd = fd
        return {'lock': path, 'pid': os.getpid()}

    # --- parent ----------------------------------------------------------------------------------------------
    def run(self):
        try:
            self.log('env', **self.check_env())
            self.log('files', files=self.check_files())
            self.log('precondition', **self.precondition())
            self.log('process_lock', **self.take_lock())
            os.mkdir(self.out, 0o755)
            identity = self.identity_child()
            if identity.get('state') != 'identity_passed':
                raise Stop(identity.get('state') or 'error', identity=identity)
            verdict = self.throughput(identity)
            self.end(verdict['state'], verdict=verdict)
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', error='%s: %s' % (type(exc).__name__, exc))
            raise
        finally:
            if self.lock_fd is not None:
                os.close(self.lock_fd)

    def identity_child(self):
        argv = [sys.executable, '-B', '-I', self.path('job_prerun.py'), self.jd, 'identity']
        out_fd = os.open(os.path.join(self.jd, 'identity.stdout'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        err_fd = os.open(os.path.join(self.jd, 'identity.stderr'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        try:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, close_fds=True).returncode
        finally:
            os.close(out_fd)
            os.close(err_fd)
        path = os.path.join(self.out, 'identity.json')
        if not os.path.isfile(path):
            raise Stop('error', reason='the identity step ended with %r and wrote no identity.json' % rc)
        doc = json.loads(read_bytes(path).decode('utf-8'))
        self.log('identity_child', returncode=rc, state=doc.get('state'), identity_sha256=sha_bytes(read_bytes(path)))
        return doc

    # --- child: frozen files, config, identity ---------------------------------------------------------------------
    def identity_step(self):
        c = self.cfg
        rows_emitted = []
        frozen_ns = {'os': os, 'stat': stat, 're': __import__('re'), 'io': io, 'pickle': __import__('pickle'), 'json': json, 'hashlib': hashlib,
                     'PAYLOAD': {'samples': c['samples']}, 'ROOTS': c['roots'], 'CAPS': c['caps'], 'EXTRA_READ': set(),
                     'emit': lambda section, row=None, **kw: rows_emitted.append(dict(kw, section=section))}
        extract(self.path('remote_formal_start.py'), EXTRACT['remote_formal_start.py'], frozen_ns)
        problems, manifest, record = frozen_ns['read_frozen']()
        summary = {'problems': problems, 'frozen_h_manifest_sha256': sha_bytes(manifest), 'frozen_h_manifest_bytes': len(manifest),
                   'frozen_roots_sha256': sha_bytes(record), 'frozen_roots': json.loads(record.decode('utf-8')), 'rows': rows_emitted,
                   'note': 'made by read_frozen of the formal start over the v3 roots; kept in memory; the formal start makes its own'}
        write_new(os.path.join(self.out, 'frozen_summary.json'), json_bytes(summary))
        self.log('frozen', problems=problems, manifest_sha256=summary['frozen_h_manifest_sha256'], record_sha256=summary['frozen_roots_sha256'])
        if problems:
            return self.identity_out({'state': 'stopped_frozen', 'problems': problems})
        app = base64.b64decode(c['application']['b64'])
        if sha_bytes(app) != c['application']['sha256']:
            return self.identity_out({'state': 'stopped_config', 'reason': 'formal_application.json bytes differ from their SHA'})
        rule_ns = {'PAYLOAD': c['rule_payload'], 'DDIR': c['formal_ddir'], 'WD': c['formal_wd'], 'ROOTS': c['roots'], 'json': json}
        extract(self.path('job_formal.py'), EXTRACT['job_formal.py'], rule_ns)
        frozen_sha = {'formal_application.json': sha_bytes(app), 'frozen_h_manifest.jsonl': summary['frozen_h_manifest_sha256'],
                      'frozen_roots.json': summary['frozen_roots_sha256']}
        doc = rule_ns['run_config'](dict(c['run']), {'frozen_sha': frozen_sha})
        compare = json.loads(json.dumps(doc))
        for name in FROZEN_SHA_FIELDS:
            compare['fields'][name]['value']['sha256'] = c['frozen_mark']
        if compare != c['expected_doc']:
            differ = sorted(k for k in set(compare['fields']) | set(c['expected_doc']['fields']) if compare['fields'].get(k) != c['expected_doc']['fields'].get(k))
            return self.identity_out({'state': 'stopped_config', 'reason': 'the config made here differs from the local v3 draft', 'fields': differ})
        doc_bytes = json_bytes(doc)
        config_path = os.path.join(self.out, 'config_v3.json')
        config_sha = write_new(config_path, doc_bytes)
        self.log('config', path=config_path, sha256=config_sha, frozen_sha=frozen_sha)
        new_manifest, build = self.build_manifest(config_path, config_sha, manifest)
        self.log('dataset_built', **{k: v for k, v in build.items() if k != 'membership_problems'})
        if build['membership_problems']:
            return self.identity_out(dict(build, state='stopped_membership', config_path=config_path, config_sha256=config_sha))
        sys.path.insert(0, c['deploy_dir'])
        import compare_manifest_identity as cmi
        result = identity_compare(cmi, c['manifest'], c['manifest_sha256'], new_manifest)
        return self.identity_out(dict(result, build=build, config_path=config_path, config_sha256=config_sha, frozen_sha=frozen_sha))

    def identity_out(self, doc):
        write_new(os.path.join(self.out, 'identity.json'), json_bytes(doc))
        return 0

    def build_manifest(self, config_path, config_sha, frozen_manifest):
        """As train_entry.py:663-677 and build_data (530-541), without the model: resolve, code check, runtime, bound sources,
        layout, strict determinism, seed, model config, shuffle trace around build_dataset, build_manifest, manifest_bytes,
        then check_membership against the frozen manifest read_frozen made."""
        src = self.cfg['entry_src']
        if src not in sys.path:
            sys.path.insert(0, src)
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(config_path) != config_sha:
            raise RuntimeError('config changed after it was written')
        values = entry_config.resolve(json.loads(read_bytes(config_path).decode('utf-8')), 'train')
        entry_launcher.check_code(src, values['entry_code_sha256'])
        os.environ.update(values['required_process_env'])
        os.environ.update({'CUDA_VISIBLE_DEVICES': ''})  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        train_entry.check_read_layout(values)
        entry_determinism.enable_strict_determinism(rt.torch)
        rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
        seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        cfg = train_entry.resolve_model_config(rt, values)
        numpy_before = entry_determinism.numpy_state_sha(rt.np)
        t0 = time.perf_counter()
        with entry_determinism.ShuffleTrace(rt.np) as trace:
            dataset = rt.build_dataset(cfg, val=False)
        build_s = time.perf_counter() - t0
        shuffle_problems = entry_determinism.verify_shuffle_trace(trace.calls, [r['h_count'] for r in values['train_roots']])
        rows = entry_samples.build_manifest(dataset, values['train_roots'])
        manifest = entry_samples.manifest_bytes(rows)
        membership = entry_samples.check_membership(rows, entry_samples.parse_manifest(frozen_manifest), values['train_roots'])
        getattr(dataset, 'close_files', lambda: None)()
        build = {'samples': len(rows), 'manifest_sha256': sha_bytes(manifest), 'build_dataset_s': build_s, 'seeded': seeded,
                 'numpy_state_before_build': numpy_before, 'shuffle_calls': len(trace.calls), 'shuffle_problems': shuffle_problems,
                 'membership_problems': (list(membership) + list(shuffle_problems))[:50], 'load_num_workers_in_config': values['load_num_workers'],
                 'note': 'no model was built (train_entry builds one before build_data: torch RNG only, not the numpy RNG the shuffle trace binds)'}
        return manifest, build

    # --- parent: the two passes ------------------------------------------------------------------------------------
    def throughput(self, identity):
        c, p = self.cfg, self.cfg['pilot']
        sys.path.insert(0, c['deploy_dir'])
        import job_repack
        rb_ns = extract(self.path('job_rb.py'), EXTRACT['job_rb.py'], {'os': os, 'PAYLOAD': {'host_proc': '/proc'}})
        wk_ns = extract(self.path('job_wk.py'), EXTRACT['job_wk.py'], {'os': os, 'stat': stat, 'Fraction': Fraction, 'EXTRA_READ': set(),
                                                                      'PAYLOAD': {'meminfo_path': '/proc/meminfo'}})
        rid = p['root']
        root = next(r for r in c['roots'] if r['root_id'] == rid)
        h5 = os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in c['roots'] if r['root_id'] != rid]
        passes = {}
        for workers in p['workers_order']:
            stub = _Stub({'manifest': c['manifest'], 'pilot': dict(p, workers=workers, config=identity['config_path'], config_sha256=identity['config_sha256'])})
            keys = job_repack.Job.manifest_keys(stub, rid, p['samples'])
            evicted = self.log('evict', workers=workers, **job_repack.Job.evict(stub, others))
            after = self.log('resident', workers=workers, **job_repack.resident_fraction(h5))
            sampler = _PssSampler(rb_ns['proc_tree'], rb_ns['proc_kib'], p['pss_interval_s'])
            got = {}

            def just_before(path=h5, sampler=sampler, got=got):
                got['meminfo'] = wk_ns['meminfo']()
                resident = job_repack.resident_fraction(path)
                sampler.start()
                return resident

            try:
                run = job_repack.Job.loader_pass(stub, rid, {}, h5, keys, just_before)
            finally:
                sampler.stop()
            result = dict(run, workers=workers, pss=sampler.record(), meminfo=got.get('meminfo'), evict=evicted, resident_after_evict=after,
                          requested=len(keys))
            write_new(os.path.join(self.out, 'throughput_w%d.json' % workers), json_bytes(result))
            self.log('loader_pass', **{k: result[k] for k in ('workers', 'samples', 'samples_per_s', 'wall_s', 'getitem_p50_s', 'getitem_p90_s', 'pss', 'meminfo')})
            passes[workers] = result
            gc.collect()
        verdict = workers_verdict(passes[2], passes[4], p['resident_limit'])
        verdict['mapping'] = (identity.get('result') or {}).get('mapping')
        write_new(os.path.join(self.out, 'workers_verdict.json'), json_bytes(verdict))
        return verdict


class _Stub:
    """What job_repack.Job.loader_pass / evict / manifest_keys read: self.cfg only."""

    def __init__(self, cfg):
        self.cfg = cfg


class _PssSampler:
    """Peak PSS of this process tree (the job and its loader workers) every interval during the timed loop, by WK r2's
    proc_tree / proc_kib; a sample with any member unreadable is counted as incomplete and not used for the peak."""

    def __init__(self, proc_tree, proc_kib, interval):
        self.proc_tree, self.proc_kib, self.interval = proc_tree, proc_kib, interval
        self.samples, self.incomplete, self.peak, self.peak_tree = 0, 0, None, None
        self.halt, self.thread = threading.Event(), None

    def sample(self):
        tree = self.proc_tree(os.getpid())
        total, whole = 0, True
        for pid in tree:
            try:
                got = self.proc_kib(pid, 'smaps_rollup', 'Pss')
            except (OSError, ValueError):
                got = None
            if got is None:
                whole = False
            else:
                total += got
        self.samples += 1
        if whole:
            if self.peak is None or total > self.peak:
                self.peak, self.peak_tree = total, len(tree)
        else:
            self.incomplete += 1

    def loop(self):
        while not self.halt.is_set():
            self.sample()
            self.halt.wait(self.interval)

    def start(self):
        self.thread = threading.Thread(target=self.loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.halt.set()
        if self.thread is not None:
            self.thread.join()

    def record(self):
        return {'peak_pss_kib': self.peak, 'peak_tree_size': self.peak_tree, 'samples': self.samples, 'incomplete': self.incomplete,
                'interval_s': self.interval, 'scope': 'process tree of the job during the timed loop, at the samples only'}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    cfg = json.loads(read_bytes(os.path.join(job_dir, 'job.json')).decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    job = Job(cfg)
    if argv[2:3] == ['identity']:
        return job.identity_step()
    return job.run()


if __name__ == '__main__':
    sys.exit(main())
```

### B12b. `cl107_formal_v3/run_prerun_start.py` (full text, SHA-256 08a1e5d5d167d83987b4eaace2737bcfc8acc57fad1e95887c2c1fc8c08fdd8b)

```python
# -*- coding: utf-8 -*-
"""CL107 part C, the prerun start runner: one SSH that deploys job_prerun.py and the bound files it reads, starts it detached
and ends.  Pattern of cl104_repack/run_repack_start.py over runner_common_cl98 (fixed order: no attempt dir, bindings, token
scan of the remote file, compile, stdin SHA, local listing, --confirmed, one SSH, judge).  One start SSH, no retry.
The remote file is REMOTE_SRC below.  It checks the account, that the deploy dir and the write domain are new, and that the
rest phase of the repack has a terminal file in state completed_verified; it writes nothing else and talks to no ledger.
The job takes the repack process lock itself and stops if it cannot.
No stdin can be made while T8_ROOTS_V3.json has a root without evidence (待填): build() refuses and the runner stops at step 2.
Not approved: local development only.
argv: run_prerun_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own (nothing about its result); 6 no job was started; 1 the SSH result is not clear; 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(1, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import make_config_diff_v3 as D  # noqa: E402

APPROVAL_LINE = '批准 CL107：重排后预跑作业脱离启动'
EXPECTED_STDIN_SHA = 'ee70489a9b3f01a1c2030b5baa15ab8053d0ff41b7ca71b98ce99a6a6357d79d'  # written by set_prerun_sha.py; changes whenever T8_ROOTS_V3.json changes
MIB, GIB = 1 << 20, 1 << 30
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'deploy_dir': P + '/code/task_CL107_prerun_s01',
         'write_domain': P + '/runtime/task_CL107_prerun', 'entry_src': P + '/code/task_CL99_formal'}
REST_TERMINAL = P + '/code/task_CL106_repack_rest_s01/job/terminal.json'
PROCESS_LOCK = P + '/runtime/task_CL106_repack/repack.process.lock'
MANIFEST = P + '/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl'
MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'
PILOT = {'root': 'train-s02-batch-0002-autobot-full', 'workers_order': [2, 4], 'samples': 20000, 'batch': 128, 'evict_bytes': 90 * GIB,
         'resident_limit': 0.10, 'pss_interval_s': 1.0, 'entry_src': PATHS['entry_src']}
SSH_TIMEOUT_S = 300
SETTLE_S = 5
DEPLOY = (('job_prerun.py', 'cl107_formal_v3/job_prerun.py', None),
          ('job_repack.py', 'cl104_repack/job_repack.py', '2b177d61aa615b8204f2d4a7f1341c7acfd903b0cef6ae249872d869ebf265b8'),
          ('compare_manifest_identity.py', 'cl104_repack/compare_manifest_identity.py', '93cae7ff97e500d2fda21a0efb0437efd43b39fa621ac2ac30fe8dc53ce2fd27'),
          ('job_rb.py', 'cl98_server_test_d0_tools/tpack_wk_r2/job_rb.py', 'ea4bc7a3d5b410785d371dd46f31d1cbab3d9d6b4fd87bf7adf5a527a79270a0'),
          ('job_wk.py', 'cl98_server_test_d0_tools/tpack_wk_r2/job_wk.py', '81e96b2c38c0e2639014558fb69e7a14d215930f30192188d5fd93ab2de92df9'),
          ('remote_formal_start.py', 'cl98_server_test_d0_tools/cl99_formal/remote_formal_start.py', '7d12b0f459a07a931550e23d6b8f862cfc76f795a3af05242653958f0dade634'),
          ('job_formal.py', 'cl98_server_test_d0_tools/cl99_formal/job_formal.py', 'de7f8d0d994365a58e3b57f2e07fb99f329feb7e0e685e7ecd3a49e27502de3e'))
BINDINGS = tuple((rel, want) for _n, rel, want in DEPLOY if want) + (
    ('cl107_formal_v3/PROMPT_CL107_formal_v3_local.md', 'd51b3ac8f9f41e4c057e2822479eef43bade4af28c61de6355137a8d16c375b6'),
    ('cl104_repack/FINAL_SHA_CL106r2.txt', '479f4f14435372a2f86338ae1071d42b3ad2f9cc219b181e4fac48d74ec8c89a'),
    ('cl98_server_test_d0_tools/runner_common_cl98.py', '651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303'))

REMOTE_SRC = r'''"""CL107 prerun start, sent on stdin to the server Python with -B -I -S.  It checks the account, the paths and the rest
phase terminal, writes the new deploy dir (code files, job payload) and the new write domain, starts the detached job and ends.
It talks to no ledger, reads no data file, sends no signal and removes nothing."""
import base64
import hashlib
import json
import os
import pwd
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
DDIR = PAYLOAD['deploy_dir']
JOB = DDIR + '/job'


def emit(section, **kw):
    kw.update(section=section, t_ns=time.time_ns())
    sys.stdout.write(json.dumps(kw, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lstat_or_none(path):
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def symlink_component(path):
    cur = ''
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = lstat_or_none(cur)
        if s is not None and stat.S_ISLNK(s.st_mode):
            return cur
    return None


def make_dir(path):
    os.mkdir(path, 0o755)


def put(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def rest_state(path):
    try:
        with open(path, 'rb') as fh:
            data = fh.read(1 << 20)
        return json.loads(data.decode('utf-8')).get('state'), sha(data)
    except (OSError, ValueError) as exc:
        return 'unreadable: %r' % (exc,), None


def lstart(pid):
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(['ps', '-o', 'lstart=', '-p', str(int(pid))], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, close_fds=True, env=env)
    out, err = proc.communicate(timeout=30)
    return ' '.join(out.decode('ascii', 'replace').split()) if proc.returncode == 0 else None


def start_ticks(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        raw = fh.read().decode('ascii', 'replace')
    return int(raw[raw.rfind(')') + 2:].split()[19])


def main():
    emit('identity_time', uid=os.getuid(), account=pwd.getpwuid(os.getuid()).pw_name, hostname=socket.gethostname(),
         payload_sha256=PAYLOAD_SHA, remote_script_sha256=PAYLOAD.get('remote_script_sha256'), time_ns=time.time_ns())
    problems = []
    if pwd.getpwuid(os.getuid()).pw_name != PAYLOAD['account'] or socket.gethostname() != PAYLOAD['hostname']:
        problems.append('account or hostname differs from the payload')
    if not os.path.isfile(PAYLOAD['interpreter']):
        problems.append('interpreter missing: ' + PAYLOAD['interpreter'])
    for path in (DDIR, PAYLOAD['write_domain']):
        bad = symlink_component(path)
        if bad:
            problems.append('symlink component %s in %s' % (bad, path))
        parent = path.rsplit('/', 1)[0]
        if lstat_or_none(parent) is None or not stat.S_ISDIR(lstat_or_none(parent).st_mode):
            problems.append('parent dir missing: ' + parent)
        if lstat_or_none(path) is not None:
            problems.append('exists already: ' + path)
    state, state_sha = rest_state(PAYLOAD['rest_terminal'])
    emit('rest_terminal', path=PAYLOAD['rest_terminal'], state=state, sha256=state_sha)
    if state != PAYLOAD['rest_state']:
        problems.append('the rest phase terminal is %r, not %r' % (state, PAYLOAD['rest_state']))
    files = {}
    for name, spec in sorted(PAYLOAD['deploy']['files'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256'] or '/' in name:
            problems.append('file %s does not match its SHA' % name)
        files[name] = data
    job_bytes = base64.b64decode(PAYLOAD['job']['b64'])
    if sha(job_bytes) != PAYLOAD['job']['sha256']:
        problems.append('job payload does not match its SHA')
    emit('precheck', problems=problems)
    if problems:
        emit('done', reached='precheck', started=False, reason='; '.join(problems))
        return
    make_dir(DDIR)
    make_dir(JOB)
    for name, data in sorted(files.items()):
        put(DDIR + '/' + name, data, 0o444)
        emit('deployed', name=name, sha256=sha(data), size=len(data))
    put(JOB + '/job.json', job_bytes, 0o444)
    emit('deployed', name='job/job.json', sha256=sha(job_bytes), size=len(job_bytes))
    make_dir(PAYLOAD['write_domain'])
    emit('created_dir', path=PAYLOAD['write_domain'])
    env = dict(os.environ)
    env.update(PAYLOAD['env'])
    argv = [PAYLOAD['interpreter'], '-B', '-I', DDIR + '/job_prerun.py', JOB]
    out_fd = os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=JOB, close_fds=True, start_new_session=True, env=env)
    os.close(out_fd)
    os.close(err_fd)
    record = {'pid': proc.pid, 'argv': argv, 'start_ticks': start_ticks(proc.pid), 'lstart': lstart(proc.pid), 't_ns': time.time_ns()}
    put(JOB + '/job_started.json', (json.dumps(record, sort_keys=True) + '\n').encode('ascii'), 0o444)
    time.sleep(PAYLOAD['settle_s'])
    code = proc.poll()
    emit('job_started', record=record, alive_after_settle=code is None, returncode=code)
    emit('done', reached='started', started=code is None, reason=None if code is None else 'the job ended within %s s' % PAYLOAD['settle_s'])


if __name__ == '__main__':
    main()
'''
ALLOWED = (('os.mkdir(path, 0o755)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1),
           ("os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ("os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.write(fd, data[done:])', 1),
           ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, '.sendall(': 0,
          'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 1}
JOB_ENV_KEYS = ('PYTHONHASHSEED', 'CUDA_DEVICE_ORDER', 'CUBLAS_WORKSPACE_CONFIG')


class Embedded:
    """Stands where runner_common_cl98 expects the remote file: prepare() only calls read_bytes()."""

    def __init__(self, src):
        self.data = src.encode('utf-8')

    def read_bytes(self):
        return self.data


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def pending_roots(roots):
    return [r['root_id'] for r in roots if any(str(r.get(k, '')).startswith('__') for k in ('h5_dir', 'train_data_path', 'artifact_sha256', 'file_list_sha256'))]


def job_config(root=T5):
    """job.json: everything the job reads; nothing is decided on the server."""
    mcd, _F, V = D.load_both()
    if C.sha((root / V.ROOTS_REL).read_bytes()) != V.ROOTS_SHA:
        raise ValueError('T8_ROOTS_V3.json is not the table run_formal_v3.py binds: rerun make_run_formal_v3.py')
    v3 = D.version(V, mcd.run_config_of, root)
    roots = v3['roots_doc']['roots']
    pending = pending_roots(roots)
    if pending:
        raise ValueError('T8_ROOTS_V3.json still has %d roots without evidence (待填): %s' % (len(pending), pending))
    template = json.loads((root / V.TEMPLATE_REL).read_bytes())
    t1 = json.loads((root / V.T1R2 / 'files' / 't1_config.json').read_bytes())
    entries = json.loads((root / V.ENTRIES_REL).read_bytes())
    deploy = V.deploy_files(root / V.SRC_REL, (root / V.TOOL_REL / 'job_formal.py').read_bytes())
    payload = V.job_payload(V.PATHS, template, t1, entries, deploy, roots, V.DECISIONS)
    app = V.json_bytes(V.application(V.PATHS, V.DECISIONS))
    env = {k: V.GPU_ENV[k] for k in JOB_ENV_KEYS}
    env['CUDA_VISIBLE_DEVICES'] = ''
    ddir = PATHS['deploy_dir']
    return {'schema': 'cl107-prerun-job-v1', 'deploy_dir': ddir, 'job_dir': ddir + '/job', 'write_domain': PATHS['write_domain'],
            'files': {name: C.sha((root / rel).read_bytes()) for name, rel, _w in DEPLOY}, 'env': env,
            'precondition': {'rest_terminal': REST_TERMINAL, 'rest_state': 'completed_verified', 'process_lock': PROCESS_LOCK},
            'manifest': MANIFEST, 'manifest_sha256': MANIFEST_SHA, 'samples': V.N_SAMPLES, 'caps': dict(V.CAPS), 'roots': roots,
            'roots_table': {'path': V.ROOTS_REL, 'sha256': V.ROOTS_SHA},
            'rule_payload': {k: payload[k] for k in ('common', 'template', 'batch', 'parent')}, 'run': payload['runs'][0],
            'formal_ddir': V.PATHS['deploy_dir'], 'formal_wd': V.PATHS['write_domain'], 'application': file_spec(app),
            'expected_doc': v3['doc'], 'frozen_mark': D.FROZEN_MARK, 'entry_src': PATHS['entry_src'], 'pilot': dict(PILOT)}


def make_payload(root, script_sha):
    files = {name: file_spec((root / rel).read_bytes()) for name, rel, _w in DEPLOY}
    job = (json.dumps(job_config(root), ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    return {'tool_version': C.TOOL_VERSION, 'gate': 'prerun', 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': PATHS['interpreter'],
            'interpreter': PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': PATHS['deploy_dir'], 'deploy': {'dir': PATHS['deploy_dir'], 'files': files},
            'job': file_spec(job), 'write_domain': PATHS['write_domain'], 'settle_s': SETTLE_S, 'rest_terminal': REST_TERMINAL, 'rest_state': 'completed_verified',
            'env': json.loads(job.decode('utf-8'))['env']}


def build(root, script_sha):
    payload = make_payload(root, script_sha)
    problems = ['job script: identity written: %s' % h for h in C.identity_scan((root / DEPLOY[0][1]).read_bytes().decode('utf-8'))]
    return payload, problems, {'job_sha256': payload['job']['sha256'], 'files': {k: v['sha256'] for k, v in payload['deploy']['files'].items()}}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': payload['gate'], 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'),
               'precheck': C.one(rows, 'precheck'), 'rest_terminal': C.one(rows, 'rest_terminal'), 'deployed': [r for r in rows if r.get('section') == 'deployed'],
               'job_started': C.one(rows, 'job_started'), 'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether a job was started: nothing about the prerun, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


GATE = C.Gate('prerun', APPROVAL_LINE, Embedded(REMOTE_SRC), SSH_TIMEOUT_S, EXPECTED_STDIN_SHA, ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(HERE / 'evidence')))
```

### B12c. `cl107_formal_v3/PRERUN_REQUEST_DRAFT.md` (full text, SHA-256 f40bfdc70a0136995ac38995a08cb2433b2066928d3f7376ba17e8e8a70ac94b)

```markdown
# 重排后预跑作业申请草稿（CL107 C，2026-11-07，未申请，未授权）

本草稿只供审查，不申请启动。20 根都已补齐，剩余阶段终态为 `completed_verified`（2026-11-07 21:14:59 CST），启动 stdin 已经能够生成，见第 2 节。

## 1. 作用

正式 v3 启动之前，用 v3 配置和同一条 rev10 读取路径做两件事：

1. 确认训练样本序列与旧运行完全相同；
2. 测量 workers 2 和 workers 4。

预跑全程不建模型、不建优化器，`CUDA_VISIBLE_DEVICES=''`，不调用账本，不预占空间。

## 2. 批准行与 stdin

| 步骤 | 批准行 | stdin SHA-256 |
|---|---|---|
| 启动（一次 SSH，不重试） | `批准 CL107：重排后预跑作业脱离启动` | `ee70489a9b3f01a1c2030b5baa15ab8053d0ff41b7ca71b98ce99a6a6357d79d`（由 `set_prerun_sha.py` 生成，绑定 `T8_ROOTS_V3.json` `8aca303b…`） |
| 状态读取（每次一 SSH，每次另批，各占一个 `read_NN` 组） | `批准 CL107：重排后预跑作业状态读取` | `05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3` |

- **启动 SSH：** 限时 300 s，只用一次。退出码、超时或结果不明时都不重试，也不第二次启动。SSH 结束不能证明远端作业已经结束。
- **状态读取：** 远端文件是 `tpack_t7r1/remote_t7_status.py`（`4d016635…`），与 CL106 状态读取逐字节相同，只读不写。

## 3. 服务器上做什么

**启动 SSH（远端脚本嵌在 `run_prerun_start.py` 的 `REMOTE_SRC` 中，token 扫描与编译都已通过）：**

1. 核对账号和主机。
2. 确认部署目录 `P/code/task_CL107_prerun_s01` 和写入域 `P/runtime/task_CL107_prerun` 都不存在，且路径中没有符号链接。
3. 确认 `P/code/task_CL106_repack_rest_s01/job/terminal.json` 存在，且 `state` 为 `completed_verified`。不满足就不启动。
4. 写入部署文件（`0444`）和 `job/job.json`，创建写入域。
5. 以 `start_new_session` 脱离启动 `job_prerun.py`。环境变量为 `PYTHONHASHSEED=20261006`、`CUDA_DEVICE_ORDER`、`CUBLAS_WORKSPACE_CONFIG`、`CUDA_VISIBLE_DEVICES=''`。

**部署文件（都按 SHA 绑定）：**

| 文件 | SHA |
|---|---|
| `job_prerun.py` | 本目录版本 |
| `job_repack.py` | `2b177d61…` |
| `compare_manifest_identity.py` | `93cae7ff…` |
| `tpack_wk_r2/job_rb.py` | `ea4bc7a3…` |
| `tpack_wk_r2/job_wk.py` | `81e96b2c…` |
| `cl99_formal/remote_formal_start.py` | `7d12b0f4…` |
| `cl99_formal/job_formal.py` | `de7f8d0d…` |

后四个文件只用 ast 取出指定的定义来执行，文件的其余部分不运行。

**作业（`job_prerun.py`）的步骤：**

1. 核对环境变量和部署文件的 SHA，再核一次剩余阶段的终态。
2. 对 `P/runtime/task_CL106_repack/repack.process.lock` 加 `flock(LOCK_EX|LOCK_NB)`，持有到作业结束。拿不到就以 `stopped_locked` 结束。这个文件不由预跑创建。
3. **身份步骤（单独的子进程）：**
   - 用正式启动的 `read_frozen()` 读 20 根新的 `file_list.pkl`，核对 count、键格式、h5 路径和新 `file_list_sha256`。不符就以 `stopped_frozen` 结束。
   - 用 `job_formal.py` 的 `run_config()` 生成 v3 配置，并核对它与本地 `FORMAL_CONFIG_v3_DRAFT.json` 逐字段相同，只有两项冻结 SHA 例外。不同就以 `stopped_config` 结束。
   - 按 `train_entry.py:663–677` 和 `build_data` 的顺序生成 705,832 行，不建模型：resolve、代码核对、`load_runtime`、`check_bound_sources`、`check_read_layout`、严格确定性、`seed_all`、`resolve_model_config`、`ShuffleTrace` 包住 `build_dataset`、`build_manifest`、`manifest_bytes`、`check_membership`。
   - 用 `compare_manifest_identity.main()` 与旧 manifest（`a5a28b88…`）比较 `(root_id, h5_name, record_key)` 序列，并输出旧→新 artifact 映射。不一致就以 `identity_mismatch` 结束。
4. **吞吐步骤（主进程，先 workers 2，后 workers 4），每次依次做：**
   - 驱逐：按表序读其他根的新 `0.h5`，读够 90 GiB 为止；
   - 读一次驻留比例；
   - 调用 `job_repack.Job.loader_pass`：根 0002 的新文件，按旧 manifest 的请求顺序读 20,000 个样本，batch 128，SequentialSampler。
   - 计时开始前那一刻，读 `/proc/meminfo`（用 WK r2 的 `meminfo()`，M = min(MemTotal, MemAvailable) / 2），读驻留比例（mincore），并开始每 1 s 采样一次进程树 PSS（用 WK r2 的 `proc_tree` / `proc_kib`）。
5. 判定（`workers_verdict`）：
   - samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值 PSS ≤ M → `workers4_confirmed`；
   - 否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2；
   - 任一次计时开始时驻留比例 ≥ 10%，或样本数、顺序不符 → `inconclusive`。

**写入：** 都以独占方式创建，合计不到 1 MB。

- `job/{rows.jsonl, terminal.json, stdout.txt, stderr.txt, job_started.json, identity.stdout, identity.stderr}`
- `P/runtime/task_CL107_prerun/prerun/{config_v3.json, frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}`

两份各约 100 MB 的 manifest 只放在内存中，不写入磁盘。

**不做的事：** 不删除，不发信号，不碰 GPU，不碰账本，不碰旧运行目录，也不碰 v3 正式运行的部署目录和写入域。

## 4. 账本

本预跑没有找到要求预占的现有规则：它只写上面几个小文件，与以往的部署目录和状态读取做法相同。所以不预占，也不调用账本。

## 5. 估计耗时（推断）

依据是 CL106 pilot 的 read_03 证据：

- 驱逐：每次约 601 s（读 108 GB，约 180 MB/s）；
- workers 2 读新文件：计时 136 s，整个 `loader_pass` 调用约 166 s。

| 阶段 | 估计 | 依据 |
|---|---|---|
| 前置检查、加锁 | < 1 min | |
| `read_frozen`（20 × 约 19 MB 的 `file_list.pkl`） | 1–3 min | |
| 全量 `build_dataset`、manifest、比较 | 约 10–30 min | 单根装配约 30 s × 20 根，加上两份 705,832 行的解析。这一项没有直接测量 |
| 2 次 ×（驱逐约 10 min + 一次读取约 3 min） | 约 26 min | |
| **合计** | **约 40 min–1 h** | |

剩余阶段终态已在 2026-11-07 21:14:59 CST 写出（`completed_verified`），所以启动前置条件中的这一项已经满足。另一项前置条件，即能否拿到 `repack.process.lock`，要到启动时由作业自己判断。

## 6. 补齐后的生成顺序（都在本地）

1. 剩余阶段终态的状态读取（另批）。
2. `python -B make_addendum.py`
3. `python -B make_roots_v3.py`
4. `python -B make_run_formal_v3.py`
5. `python -B make_config_diff_v3.py`
6. `python -B set_prerun_sha.py`，然后交审查。

## 7. 披露

- **顺序效应风险：** 测量顺序固定为先 2 后 4，每次之前都驱逐 90 GiB，并核驻留比例 < 10%。即便如此，缓存和顺序效应也不能完全排除。WK r2 当时看到的正反向差异很大。所以本测量只按第 3 节的规则判定，不推出 2 和 4 之间的确定快慢。
- **PSS 的范围：** PSS 只在计时循环期间采样，每秒一次，是采样点上的值，不是连续的峰值。采样器类是本次新写的，读数函数用 WK r2 的原函数。WK r2 的整类 `Sampler` 没有复用，因为它还会查询 GPU。
- **身份比较的方式：** 新 manifest 在内存中交给 `compare_manifest_identity.main()`。为此替换了它的 `load()`，替换后的函数仍做原函数的那三项检查（SHA、逐行 JSON、四个键）。旧 manifest 仍由原函数从文件读取。
- **不建模型：** `train_entry` 在 `build_data` 之前会建模型，那一步只消耗 torch 的随机数。shuffle trace 绑定的是 numpy 的随机数，本预跑会记录并核对这次调用。
- **冻结 SHA：** 预跑生成的两项冻结 SHA 只是预跑时刻的值。正式启动会按同一规则重新生成，签字后 `basis` 改变，`frozen_root_record` 的 SHA 也会随之改变。
```

### B13. Code excerpts

#### B13a. `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py` lines 1-100 (file SHA-256 24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452)

```python
    1| #!/usr/bin/env python3
    2| """CL v0.94 sample identity manifest (membership) and per-epoch exposure (consumption): two separate layers (1357 line 24).
    3| 
    4| Identity = root_id + artifact_sha256 + h5 file name + record key.  The record key is data_loaded_keys[idx]
    5| (base_dataset.py lines 108 and 503), which is the H5 group name written at line 138.  Line 98 merges roots with
    6| dict.update, so two roots sharing a key would silently collapse: membership is therefore checked root by root."""
    7| import collections
    8| import hashlib
    9| import json
   10| import math
   11| import os
   12| 
   13| ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
   14| ACCEPTED_ROOT_STATES = ('COMMITTED', 'ACCEPTED')  # a CLOSED_RESIDUAL root is not training input (server plan section 0)
   15| 
   16| 
   17| class ManifestError(RuntimeError):
   18|     pass
   19| 
   20| 
   21| def canonical_row(row):
   22|     return json.dumps({k: row[k] for k in ROW_KEYS}, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
   23| 
   24| 
   25| def manifest_bytes(rows):
   26|     """Fixed serialization: one canonical JSON object per line, UTF-8, LF, in dataset index order."""
   27|     return ''.join(canonical_row(r) + '\n' for r in rows).encode('utf-8')
   28| 
   29| 
   30| def manifest_sha256(rows):
   31|     return hashlib.sha256(manifest_bytes(rows)).hexdigest()
   32| 
   33| 
   34| def build_manifest(dataset, roots):
   35|     """Read identities from the dataset as built; a sample whose H5 file is in no bound root is an error."""
   36|     by_dir = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
   37|     rows = []
   38|     for key in dataset.data_loaded_keys:
   39|         h5_path = dataset.data_loaded[key]['h5_path']
   40|         root = by_dir.get(os.path.normcase(os.path.normpath(os.path.dirname(h5_path))))
   41|         if root is None:
   42|             raise ManifestError('sample %s comes from %s, which is not a bound root' % (key, h5_path))
   43|         rows.append({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'],
   44|                      'h5_name': os.path.basename(h5_path), 'record_key': key})
   45|     return rows
   46| 
   47| 
   48| def check_read_binding(dataset, roots, frozen_roots, sha256_file):
   49|     """The opened file, the artifact identity, the acceptance basis and the SHA, tied together (23:14 point 5; section 4.6).
   50| 
   51|     The inputs are the frozen record's root list and SHAs.  A matching path string or a well-formed SHA string proves nothing
   52|     alone, so the actual bytes are hashed.  Only the layout CL92 read is taken: one h5 file and one file_list.pkl per root.
   53|     Returns problems.  `file_list.pkl` content and h5_path on the server are first read for real by test T3."""
   54|     problems = []
   55|     by_id = {r.get('root_id'): r for r in frozen_roots}
   56|     used = collections.defaultdict(set)
   57|     bound = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
   58|     for key in dataset.data_loaded_keys:
   59|         path = dataset.data_loaded[key]['h5_path']
   60|         root = bound.get(os.path.normcase(os.path.normpath(os.path.dirname(path))))
   61|         if root is None:
   62|             problems.append('sample %s opens %s, in no bound root' % (key, path))
   63|             continue
   64|         used[root['root_id']].add(path)
   65|     for root in roots:
   66|         root_id = root['root_id']
   67|         frozen = by_id.get(root_id)
   68|         if frozen is None:
   69|             problems.append('%s: not in the frozen root record' % root_id)
   70|             continue
   71|         if frozen.get('artifact_sha256') != root['artifact_sha256']:
   72|             problems.append('%s: artifact identity differs between the config and the frozen record' % root_id)
   73|         acceptance = frozen.get('acceptance') or {}
   74|         if acceptance.get('state') not in ACCEPTED_ROOT_STATES:
   75|             problems.append('%s: acceptance state %r is not usable: settled billing is not acceptance' % (root_id, acceptance.get('state')))
   76|         basis = acceptance.get('basis') or {}
   77|         if not basis.get('path') or not os.path.exists(basis['path']) or sha256_file(basis['path']) != basis.get('sha256'):
   78|             problems.append('%s: acceptance basis does not match its bound SHA' % root_id)
   79|         expected = os.path.join(root['h5_dir'], str(frozen.get('h5_name')))
   80|         opened = used.get(root_id, set())
   81|         if {os.path.normcase(os.path.normpath(p)) for p in opened} != {os.path.normcase(os.path.normpath(expected))}:
   82|             problems.append('%s: opened files %s, frozen record names only %s' % (root_id, sorted(opened), expected))
   83|         if not os.path.exists(expected):
   84|             problems.append('%s: %s does not exist' % (root_id, expected))
   85|         elif sha256_file(expected) != frozen.get('artifact_sha256'):
   86|             problems.append('%s: bytes of %s differ from the frozen SHA' % (root_id, expected))
   87|         listing = os.path.join(root['h5_dir'], 'file_list.pkl')
   88|         if not os.path.exists(listing) or sha256_file(listing) != frozen.get('file_list_sha256'):
   89|             problems.append('%s: file_list.pkl differs from the frozen SHA' % root_id)
   90|     return problems
   91| 
   92| 
   93| def parse_manifest(data):
   94|     rows = []
   95|     for line in data.decode('utf-8').splitlines():
   96|         row = json.loads(line)
   97|         if set(row) != set(ROW_KEYS):
   98|             raise ManifestError('manifest row has fields %s' % sorted(row))
   99|         rows.append(row)
  100|     return rows
```

#### B13b. `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` lines 332-339, 758-840 (file SHA-256 4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329)

Lines 332-339 are `build_loader` in full. Lines 758-840 are `_reserved_run` in full; it writes `sample_manifest.jsonl` at line 767.

```python
  332| def build_loader(rt, values, tracking, sample_indices, generator):
  333|     dataset = tracking if sample_indices is None else rt.Subset(tracking, sample_indices)
  334|     # persistent_workers stays off: worker RNG is rebuilt from the generator-drawn base seed at each iterator.
  335|     return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
  336|                          shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
  337|                          generator=generator, persistent_workers=False)
  338| 
  339| 
  ...
  758| def _reserved_run(args, values, config_sha, flow, rt, cfg, model, loader, generator, files, guard, events, state, startup, launch, imports,
  759|                   source_shas, binding, binding_sha, manifest, sample_indices, view, origin, records,
  760|                   run_id, branch_id, root_id, output, run_dir, checkpoint_dir, lineage_path, limits):
  761|     save_binding_record(files, output, state, root_id, run_id)
  762|     files.makedirs(os.path.join(output, 'runs'))
  763|     files.makedirs(run_dir)
  764|     files.makedirs(checkpoint_dir)
  765|     events.attach(files, os.path.join(run_dir, 'run_events.jsonl'))
  766|     write_run_record(files, run_dir, args, config_sha, binding_sha, values, source_shas, launch, startup, imports, state['reservation'])
  767|     files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)
  768| 
  769|     parent_rows = []
  770|     if flow == 'resume':
  771|         store = entry_verification.VerificationStore(os.path.join(output, 'verification_records.jsonl'), files,
  772|                                                      [p['path'] for p in values['parent_roots']])
  773|         check_state = entry_checkpoint.recovery_state_problems(
  774|             lambda path: rt.torch.load(path, map_location='cpu', weights_only=False))
  775|         verified = entry_checkpoint.verify_parent_chain(view, origin, binding, records, values['approved_verification_rule_version'], store, check_state)
  776|         events(dict(verified, kind='parent_chain_verified'))
  777|         parent_rows = [{k: v for k, v in r.items() if k not in ('_line', '_root_id')} for r in view['rows']]
  778| 
  779|     ctx = entry_checkpoint.PublishContext(rt.torch, rt.np, generator, lineage_path, checkpoint_dir, run_id, branch_id, guard,
  780|                                           binding, origin, events, files, root_id)
  781|     ctx.parent_rows = parent_rows
  782|     state['ctx'] = ctx
  783|     if parent_rows:
  784|         first_reasons = lineage_check.registered_reasons(parent_rows)
  785|         if first_reasons != values['preregistered_recovery_reasons']:
  786|             raise Refused(EXIT_CONFIG, 'preregistered recovery reasons differ from the first run_start line')
  787|     files.append_row(lineage_path, {
  788|         'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': root_id, 'branch_id': branch_id, 'mode': args.mode,
  789|         'resume_origin': entry_checkpoint._origin_ref(origin), 'recovery_reasons': values['preregistered_recovery_reasons'],
  790|         'binding_config_sha256': binding_sha, 'manifest_sha256': binding['manifest_sha256']})
  791| 
  792|     if args.stop_after == 'data':
  793|         return _settle_stopped(guard, state, events, lineage_path, run_id, root_id, run_dir, 'data')
  794|     short_flow = entry_config.is_short_test_flow(values, flow)
  795|     max_epochs = values['segment']['max_epochs'] if short_flow else cfg.method.max_epochs
  796|     formal = entry_config.is_formal_branch(values)
  797|     if formal:
  798|         if short_flow or max_epochs != entry_config.FIXED_MAX_EPOCHS:
  799|             raise Refused(EXIT_CONFIG, 'the formal branch runs to %d epochs, found %r' % (entry_config.FIXED_MAX_EPOCHS, max_epochs))
  800|         ctx.stop_watch = entry_stop.StopWatch(values['controlled_stop'], {'run_identity': root_id, 'run_id': run_id, 'branch_id': branch_id},
  801|                                               events, max_epochs)
  802|         events(dict(state['stop_start'], kind='controlled_stop_bound', run_identity=root_id, run_id=run_id, branch_id=branch_id,
  803|                     note='read only at complete epoch boundaries; the entry never writes or removes it'))
  804|     plugin = entry_checkpoint.build_checkpoint_io(rt.CheckpointIO, rt.torch, limits.save_hard_limit_bytes,
  805|                                                   entry_checkpoint.recheck_callback(guard))
  806|     recorder = build_recorder(rt, ctx, values, run_dir, files)
  807|     publisher = entry_checkpoint.build_publisher(rt.CheckpointBase, ctx)
  808|     kwargs = build_trainer_kwargs(rt, values, [recorder, publisher], plugin, max_epochs, run_dir)
  809|     kwargs['gradient_clip_val'] = cfg.method.grad_clip_norm
  810|     events({'kind': 'trainer_kwargs', 'kwargs': {k: repr(v) for k, v in kwargs.items() if k not in ('callbacks', 'plugins')}})
  811|     trainer = rt.pl.Trainer(**kwargs)
  812|     resolved, problems = check_built_trainer(trainer, values, publisher)
  813|     events(dict(resolved, kind='trainer_resolved', problems=problems))
  814|     if problems:
  815|         raise Refused(EXIT_CONFIG, 'trainer differs from the application: %s' % '; '.join(problems))
  816|     entry_determinism.assert_strict(rt.torch)
  817|     if args.stop_after == 'trainer':
  818|         return _settle_stopped(guard, state, events, lineage_path, run_id, root_id, run_dir, 'trainer')
  819|     if flow == 'segment':
  820|         initial = os.path.join(run_dir, 'initial_model_state.pt')
  821|         guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)
  822|         entry_budget.save_state_bounded(rt.torch, model.state_dict(), initial, limits.save_hard_limit_bytes,
  823|                                         entry_checkpoint.recheck_callback(guard))
  824|         guard.after_save(initial, 'initial_state', lineage_check.sha256_file(initial))
  825|     ckpt_path = origin['checkpoint_path'] if origin else None  # a fresh run passes None explicitly (1357 line 15)
  826|     try:
  827|         run_fit(trainer, model, loader, ckpt_path)
  828|     finally:
  829|         record_gpu_peak(rt, values, events)
  830|     entry_determinism.assert_strict(rt.torch)
  831|     if formal:
  832|         return _formal_end(values, files, guard, state, events, ctx, lineage_path, run_id, branch_id, root_id, run_dir, max_epochs)
  833|     events({'kind': 'run_end', 'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs})
  834|     # Last on purpose: nothing more is written after the commit, and COMMITTED is billing, not acceptance of anything inside.
  835|     settlement = guard.backend.settle_success(lineage_check.sha256_file(lineage_path))
  836|     state['settled'] = True
  837|     return {'status': 'finished', 'run_id': run_id, 'branch_id': branch_id, 'root_id': root_id, 'run_dir': run_dir, 'lineage': lineage_path,
  838|             'completed_epochs': ctx.completed, 'settlement': settlement, 'notice': 'finishing a run is not a verified environment'}
  839| 
  840| 
```

#### B13c. `cl98_server_test_d0_tools/tpack_t8r2/run_t8.py` lines 173-207 (file SHA-256 db435f9673f3efdc05fe76ebff646df870ce57500e0ee2627ba6182b7286ee3f)

This is `roots_problems` in full, the root-table check. The pair rule is at line 191. `tpack_t8r2/run_t8.py` is used because `T8_ROOTS_FINAL.json` (B8) lives in the same directory.

```python
  173| def roots_problems(doc):
  174|     """The final table against what the ruling registered: twenty adopted roots, N, steps and tail, 0003 on r2, a full SHA wherever one is bound, a freeze record named.  Anything else leaves no payload."""
  175|     problems = []
  176|     roots = doc.get('roots') or []
  177|     if doc.get('schema') != 'cl98-t8-roots-v1':
  178|         problems.append('schema %r' % (doc.get('schema'),))
  179|     if [r.get('batch') for r in roots] != ['%04d' % i for i in range(1, 21)]:
  180|         problems.append('the roots are not batches 0001 to 0020 in order')
  181|     for r in roots:
  182|         missing = [f for f in ROOT_FIELDS if r.get(f) in (None, '')]
  183|         if missing:
  184|             problems.append('%s: %s not bound' % (r.get('batch'), missing))
  185|             continue
  186|         for name in ('artifact_sha256', 'file_list_sha256'):
  187|             if not SHA_RE.match(str(r[name])):
  188|                 problems.append('%s: %s is not a full SHA-256' % (r['batch'], name))
  189|         if not SHA_RE.match(str((r['basis'] or {}).get('sha256'))) or not (r['basis'] or {}).get('path'):
  190|             problems.append('%s: the acceptance basis is not bound' % r['batch'])
  191|         if (r['ledger_state'], r['acceptance_state']) not in (('COMMITTED', 'COMMITTED'), ('CLOSED_RESIDUAL', 'ACCEPTED')):
  192|             problems.append('%s: ledger %s with acceptance %s' % (r['batch'], r['ledger_state'], r['acceptance_state']))
  193|     total = sum(r.get('h_count') or 0 for r in roots)
  194|     if total != N_SAMPLES:
  195|         problems.append('the roots hold %d samples, N is %d' % (total, N_SAMPLES))
  196|     if len({r.get('root_id') for r in roots}) != len(roots) or len({r.get('token') for r in roots}) != len(roots):
  197|         problems.append('a root or token repeats')
  198|     if roots and not any(str(r.get('root_id')).endswith('-0003-autobot-full-r2') for r in roots):
  199|         problems.append('batch 0003 is not on its adopted r2 root')
  200|     freeze = doc.get('freeze_record') or {}
  201|     if not freeze.get('path') or not SHA_RE.match(str(freeze.get('sha256'))):
  202|         problems.append('no freeze record is bound')
  203|     elif not FREEZE_CHECK_OFF and (freeze.get('path'), freeze.get('sha256')) != (FREEZE_REL, FREEZE_SHA):
  204|         problems.append('the table names another freeze record than the one signed: %s %s' % (freeze.get('path'), freeze.get('sha256')))
  205|     return problems
  206| 
  207| 
```

#### B13d. `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` lines 28-38, 85-100, 495-535 (file SHA-256 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3)

Binding: `cl82_dev_v1_evidence/CL82_REPORT.md` line 106 binds the server file `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py` with SHA-256 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3. The local copy excerpted here has the same SHA-256.

`__getitem__` (lines 502-513) calls only `_get_file` (lines 498-500), and neither contains a random call. The file's other `np.random` calls are at lines 92 (`load_data`), 528 (`get_data_list`) and 979 (`sample_from_distribution`). Lines 28-38 (`__init__` start, `file_cache`), 85-100 (around line 92) and 520-535 (`get_data_list`) are included for context only. This packet does not establish whether the rev10 path calls them.

```python
   28|     def __init__(self, config=None, is_validation=False):
   29|         if is_validation:
   30|             self.data_path = config['val_data_path']
   31|         else:
   32|             self.data_path = config['train_data_path']
   33|         self.is_validation = is_validation
   34|         self.config = config
   35|         self.data_loaded_memory = []
   36|         self.file_cache = {}
   37|         self.load_data()
   38| 
  ...
   85|                     for result in results:
   86|                         file_list.update(result)
   87| 
   88|                     with open(os.path.join(self.cache_path, 'file_list.pkl'), 'wb') as f:
   89|                         pickle.dump(file_list, f)
   90| 
   91|                     data_list = list(file_list.items())
   92|                     np.random.shuffle(data_list)
   93|                     if not self.is_validation:
   94|                         # randomly sample data_usage number of data
   95|                         file_list = dict(data_list[:data_usage_this_dataset])
   96| 
   97|             print('Loaded {} samples from {}'.format(len(file_list), data_path))
   98|             self.data_loaded.update(file_list)
   99| 
  100|             if self.config['store_data_in_memory']:
  ...
  495|     def __len__(self):
  496|         return len(self.data_loaded_keys)
  497| 
  498|     @lru_cache(maxsize=None)
  499|     def _get_file(self, file_path):
  500|         return h5py.File(file_path, 'r')
  501| 
  502|     def __getitem__(self, idx):
  503|         file_key = self.data_loaded_keys[idx]
  504|         file_info = self.data_loaded[file_key]
  505|         file_path = file_info['h5_path']
  506| 
  507|         if file_path not in self.file_cache:
  508|             self.file_cache[file_path] = self._get_file(file_path)
  509| 
  510|         group = self.file_cache[file_path][file_key]
  511|         record = {k: group[k][()].decode('utf-8') if group[k].dtype.type == np.bytes_ else group[k][()] for k in group.keys()}
  512| 
  513|         return record
  514| 
  515|     def close_files(self):
  516|         for f in self.file_cache.values():
  517|             f.close()
  518|         self.file_cache.clear()
  519| 
  520|     def get_data_list(self, data_usage):
  521|         file_list_path = os.path.join(self.cache_path, 'file_list.pkl')
  522|         if os.path.exists(file_list_path):
  523|             data_loaded = pickle.load(open(file_list_path, 'rb'))
  524|         else:
  525|             raise ValueError('Error: file_list.pkl not found')
  526| 
  527|         data_list = list(data_loaded.items())
  528|         np.random.shuffle(data_list)
  529| 
  530|         if not self.is_validation:
  531|             # randomly sample data_usage number of data
  532|             data_loaded = dict(data_list[:data_usage])
  533|         else:
  534|             data_loaded = dict(data_list)
  535|         return data_loaded
```

### B14. Evaluation-side source excerpts (for Q5)

#### B14a. `cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` lines 15-30, 55-80 (file SHA-256 63919e86d353643e068c37bd4b0a5892890331a50936ed382feedd30cdedd283)

```markdown
   15| **反对 H0\* 的证据形态**（必须预先写明，防止两人同向的确认偏误）：
   16| - F_swap（替换策略在其自选 o 上，补入相对空槽的零扩展增量）的同时区间下界 > 0，且 F_excess 的下界 > 0 → 补入本身有益且选择有信息，H0\* 错；只有 F_excess 下界 > 0 而 F_swap 区间不排除 0，只说明选择优于随机补入，不说明补入有益；
   17| - U_del 的区间上界 < Δ 且 Del_sel − Del_rand 的区间包含 0 → 删除也不可兑现，H0\* 的"删除可兑现"部分错，论文按 §10 降级；
   18| - 不变量测试失败 → 观察可能来自工程或表示混杂，不进入任何科学判断。
   19| 
   20| ## 1. 总体、权重与分层 [已登记]
   21| - 窗口总体：dev = `development_v2_full` 的 2,915 个登记锚点中、dev H5 内 `center_objects_id == sdc_id` 的 ego 记录（未通过原生过滤器的 ego 按 §12.4 处理）；confirmation = 243 个 vehicle-day 各一条 recording 的 ego 窗口（7b 放行后才生成）。
   22| - 零扩展：所有登记窗口都在总体内；N_w ≤ K 的窗口合法动作只有弃权，收益记 0，并报告其份额。
   23| - 权重：vehicle-day 等权；同日多 recording 不提高该日权重；城市分层只用于 bootstrap 分层与描述，不作分城市推断。
   24| - 依赖：日级配对 studentized bootstrap 把 vehicle-day 当作可交换单位，**不处理**跨 vehicle-day 的车辆/日期共享（confirmation 243 天只有 27 个 veh-ID token、86 个日期，车辆–日期图连通块 150/92/1；token 不证明同一物理车辆，27 不作为有效样本数）。交叉依赖由三道程序处置：元数据审计（已完成，发现共享结构）→ 合成压力情景 vehicle_date_dependence（待跑，只给出失效程度，不证明方法仍有效）→ 开发侧依赖诊断（7b 前，§12.5）；若诊断提示依赖，改为更粗分组（按连通块或日期）重做区间，并登记有效单位数的下降。
   25| 
   26| ## 2. 输入、模型与候选池
   27| - 输入 [已决定]：CL v0.61 合同产出的 AutoBot H5 + provenance（各批 SHA 在回执中）；S0 = provenance 记录的实际槽位（槽 0 为目标，槽 1–14 为原生 Top-K 非目标对象），不重算排序。
   28| - 候选池 [已登记+登记稿 v0.68 A3]：该场景中历史窗（21 帧）内至少一帧有效的非目标对象；截断外候选 E_w = 候选池 \ S0，从场景文件按同一规则恢复（绑定场景 SHA）；当前帧无效的候选沿用原生距离处理并单独计数。
   29| - 模型 [已登记]：AutoBot（K=14）先；Wayformer（K=31）按同一已冻结协议在其自身 H5 上重做一遍（不改问题）；冻结 checkpoint 与三个锁定种子按训练配置冻结规格 v0.68 执行。
   30| 
  ...
   55| ## 6. 策略族 [待定；候选来自 V1.2 第 196 行与 10/23–24 草案]
   56| - S0（不动）；R_swap（随机 swap，自带 gate；U=R 只作逐窗条件期望）；
   57| - H_cv：常速度 3 秒最小接近距离启发式（V1.2 第 194 行已具体化）；
   58| - G_direct：直接标量收益回归（G_direct-MSE），弃权阈值从预固定网格按 dev 日等权分组 OOF 的 U 最大者选取，单轮、全部试验记录；
   59| - SR-error：30 步误差响应回归（10/23 新操作化，不声称预登记）；
   60| - P_del：与 P_swap 信息对称的学习删除策略（Q2 的定义）；
   61| - 强制动作诊断：G_direct-MSE 的强制版，gate 关闭，独立封存。
   62| **待定 1**：确认性比较用的策略集合是否取 {S0, R_swap, H_cv, G_direct, P_del}，SR-error 是否只作开发侧探索。
   63| 
   64| ## 7. 确认性假设族 [待定；替换 STAT 登记的 4 参数]
   65| 每模型 4 个参数（AutoBot 先行即 4 个），98.75% Bonferroni 同时区间，城市分层日级 studentized bootstrap 10,000 次、PCG64 seed 20261021（沿用 [已登记]）：
   66| - θ1 = U_{P_del}（删除策略相对 S0）——"删除可兑现"；
   67| - θ2 = Del_sel − Del_rand（P_del 选中的删除对 gate 匹配的均匀随机删除）——"选谁删有信息"；
   68| - θ3 = F_excess_{G_direct}（替换策略自选 o 下，补入选择相对均匀随机补入）——"补谁有信息"，用等价界判读；
   69| - θ4 = F_{G_direct}（替换策略自选 o 下，补入相对空槽的零扩展增量）——"补入本身是否有益"。
   70| 两个完整策略的差 U_{G_direct} − U_{P_del} 混合了 o 的选择、gate 与补入三者，只回答"替换策略作为整体是否优于删除策略"，降为描述性部署比较，不作补入本身的证据。
   71| 判读：θ1 下界 > Δ 为支持；θ3、θ4 以"区间排除 ±Δ 之外"为等价，"区间包含 0 且不排除 Δ"为不确定，绝不写"≈0"；"补入有价值"须 θ4 下界 > 0 **且** θ3 下界 > 0；θ4 上界 < 0 为"所选补入平均不如留空"。
   72| **待定 2**：是否接受这 4 个参数替换原 STAT 登记的"signed-response 对 S0 与对 B*"；B* 保留为 dev matched 预选、只作描述性比较。
   73| 
   74| ## 8. 精度驱动的筛选方法与 Δ [待定]
   75| - 原则 [已决定 10/24 18:34]：科学优先级预先写死（§7 顺序即优先级）；不按 dev 上的方向或显著性筛。
   76| - 逻辑：一个参数进确认族的前提是 confirmation 的区间有可能给出结论——等价型主张要能排除 ±Δ，优势型主张要能在效应为 Δ 量级时排除 0；预期半宽远大于 Δ 的参数两边都做不到，留在族里只会通过 Bonferroni 拖宽其余区间。筛选只用噪声量（方差、动作率、依赖），不用点估计与方向，所以不引入效应方向的选择偏倚；顺序取 §7 的预先优先级，使被筛掉的参数不是临时挑的。
   77| - 方法（候选）：用 dev OOF 结果对每个 θ 做日级 bootstrap 估计半宽，按日数比例 sqrt(40/243) 外推到 confirmation，并乘保守因子 c ≥ 1（依赖使 sqrt 缩放偏乐观；c 由元数据审计的连通结构给出，待定）；得到预期 98.75% 半宽 h；h ≤ Δ 者保留，h > Δ 者降为描述性并仍报告区间与预期半宽；族大小 = 保留数，Bonferroni 按保留数分配；不替换、不补位。
   78| - 冻结时点：阈值、顺序、c 在 dev 结果解盲前写入登记；dev 的半宽估计本身只有 40 天，不精确，这是本方法的已知弱点。
   79| - Δ（候选）：沿用 V1.2 第 273 行的 1% 相对实用幅度（相对 B* 仍用 S0 分母），同时登记对应的 mm 绝对值（1% × dev 日等权 S0 均值）；10/24 的"退出 1%"不执行，改为保留并在 mm 上复述。[借鉴] Δ 来自使用情境，噪声只决定能否检出。
   80| - 阳性对照 [已决定 10/17 止损规则]：dev OOF 上至少一个登记策略 U > Δ，否则按 §10 降级。
```

#### B14b. `plan_2026-10-31_first_training/RULINGS_2026-11-01_1614_F2_T7_values.md` lines 13-19 (file SHA-256 af49d1722ae7fcf22476dd148ab222709df189205bd6cb1d99a819a75b65d3df)

This is section 一、F2 的有效措辞 ("the effective wording of F2").

```markdown
   13| 一、F2 的有效措辞
   14| 
   15| “结果”包括 D2／D-dev 诊断结果，不仅包括 confirmation 结果。不得看完 D2 再选择能让门通过的方法。
   16| 
   17| 同时，不能把此前要求放宽成“只要 D2 之前就行”：本轮开门路线、方法规格及验证计划仍须在训练前冻结；应用 D2 前须完成相应验证，数值阈值还须完成既定校准和独立验证。 未完成就保持默认关闭。保留修订可能，不等于允许越过这些截止点。
   18| 
   19| 另外，medium 的更正不要再写成“只有 high 能启用 TF32、medium 不能”。官方说明包含 medium 的低精度实现及回退路径，不能这样二分；登记设置与实际环境即可，不继续展开精度支线。
```

#### B14c. `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md` lines 78-89 (file SHA-256 71277e0a0df0a2e14c66b65f3e20d2b5a0f73bfc39f2eb6080899b90cb979150)

This is the section that contains `HEADROOM_ORDINAL_VALIDITY`.

```markdown
   78| ## 5. 次要分析：headroom 与收益的日级排序关系（预登记，描述性）
   79| - 候选来源：`HEADROOM_ORDINAL_VALIDITY_MINIMAL_AMENDMENT_V0_1`（未冻结），ρ(H_d, U_{m,p,d})，{WF, AutoBot} × {signed-response, H_cv, G_direct}。
   80| - 分析前必须一次定清：
   81|   - 组合；
   82|   - 日级单位的定义；
   83|   - 缺失日和零动作日的处理（结构零保留与否）；
   84|   - ties 的处理；
   85|   - 依赖与精度的报告方式。
   86| - 禁止事项：
   87|   - 没有运行的模型，不能为了凑齐 6 项临时加实验；
   88|   - 不能看完结果再挑相关系数报告；
   89|   - 不能把 ρ 写成确认性证据。
```

### B15. Material not attached

None. The UniTraj `base_dataset.py` source is attached as B13d, from a local copy whose SHA-256 matches the bound one.

## C. Questions for the reviewer

> You are an independent reviewer from a different model family. Be concrete: every finding must cite file + line from the material above, and be labelled [BLOCKER] (must fix before the equivalence addendum is signed or v3 is started), [MAJOR], or [MINOR]. Do not restate what is correct unless asked.
>
> Q1 Equivalence claim. Does the evidence (verify --root per root, order-only on the same inputs, the table) actually support the addendum's definition of equivalence (same group set and keys; per dataset identical dtype, shape and bytes; identical root attrs; file_list.pkl same keys and key order, only h5_path differs)? Name any property the addendum claims but verify_repack.py does not check, and any wording that overstates. Is the HDF5 2.0.0 (server) vs 1.10.7 (local tests) difference a risk to the claim or to training reads? Judge whether rings ① and ② together, plus the pending prerun ③, are sufficient for the order claim, and whether anything should be re-run.
>
> Q2 Acceptance chain in v3. v3 binds new roots with (ledger COMMITTED, acceptance COMMITTED) and basis = the user-signed addendum, keeping each root's original basis (18 batch receipts; 0001 and 0008 originally CLOSED_RESIDUAL accepted by ruling) as a column in the addendum. Is any check that v2 enforced weakened or bypassed in v3 (compare entry_samples.py, the run_t8 root-table check, T8_ROOTS_V3 vs T8_ROOTS_FINAL)? Is the chain from original acceptance → equivalence → signature sound?
>
> Q3 Config v2→v3. Are all differences in CONFIG_DIFF_v2_TO_v3.json limited to: root paths/SHAs/file_list SHAs, load_num_workers 2→4, run identity/exp_name/output paths, and derived SHAs? Does load_num_workers 2→4 change anything scientific: sample order seen by the optimizer (sampler, DataLoader in_order behaviour), per-sample values (any randomness in __getitem__ seeded per worker), or determinism/resume guarantees? If the getitem source is not attached, say what must be checked.
>
> Q4 Prerun. Does job_prerun.py prove, on the same code path and config the formal v3 run will use, that the training sample sequence (root_id, h5_name, record_key) equals the old run's manifest (SHA a5a28b88…)? Any way it could pass while the formal run reads a different order or different files? Is the workers-4 decision rule (confirm iff samples/s(4) ≥ samples/s(2) and peak PSS ≤ M; residency ≥10% → inconclusive; fixed order 2 then 4) adequate, and what is its main weakness?
>
> Q5 Three optional evaluation-side additions, to be decided before formal training starts (F2: method spec and validation plan frozen before training; nothing may be chosen after seeing D2/dev results). For each, answer ADD / DO NOT ADD with reasons, and if ADD, the minimal wording:
> (a) report, per vehicle-day and descriptively only, the worst achievable loss L_d next to oracle headroom H_d, and the correlation of H_d with L_d, in the unfrozen HEADROOM amendment — motivation: in an exploratory side study with two weak predictors, ~60% of scenes had best gain < worst loss, suggesting headroom may partly measure symmetric sensitivity to any swap;
> (b) a descriptive learning curve for G_direct on dev (20/30/40 vehicle-days, fixed-seed repeated subsampling), explicitly not usable to argue "more data would make it significant";
> (c) pin the dev OOF grouping unit for G_direct (threshold selection, precision screen, positive control) to vehicle-day — all windows and all actions of one vehicle-day in one fold — since the protocol says "grouped OOF" without naming the unit; the side study saw action-level random splits inflate AUC from ~0.58 to ~0.96.
>
> End with: a list of BLOCKERs only (or "none"), then a one-paragraph overall judgement on whether the user can sign the addendum and proceed to the prerun.
