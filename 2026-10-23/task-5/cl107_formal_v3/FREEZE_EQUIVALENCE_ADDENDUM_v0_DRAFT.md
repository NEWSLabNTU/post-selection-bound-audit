# 冻结等价补充 v0（草稿，2026-11-07，未签字）

本补充附于 `plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md`（`ea217f1d…`），说明重排后的 20 个训练根与原冻结根之间的对应关系。它只汇总已有证据，不改变原冻结记录，也不构成对新根的任何认可。本稿是草稿，签字栏空着。

依据：裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；正式申请 v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（`943b222c…`）；重排工具 `cl104_repack/FINAL_SHA_CL104r2.txt`（`9834d109…`）与 `cl104_repack/FINAL_SHA_CL106r2.txt`（`479f4f14…`）；旧运行 `sample_manifest.jsonl`（`a5a28b88…`，只用其 SHA）。

按用户 2026-11-07 对 B.2 的裁定，本补充签字后的版本 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 将成为 `T8_ROOTS_V3.json` 中每根的验收依据（`basis`）。它由正式 v3 启动以只读方式部署到 `P/code/task_CL107_formal_v3/frozen/`，路径和 SHA 都受绑定。签字之前，根表中的 `basis` SHA 是占位值，不得冻结。这是本稿和 v3 根表中唯一的占位。

## 1. 等价的定义

一个新根与对应的旧根「等价」，指下面四条同时成立：

1. HDF5 组的集合与组名（键）相同。
2. 每个数据集的 dtype、shape 和数据字节都相同。这里比较的是数据集的逻辑值字节：定长类型比较数组的值，变长字符串比较带长度前缀的元素内容。比较对象不是 HDF5 的原始存储字节（堆或块的布局）。
3. 根组的 attrs 相同。
4. `file_list.pkl` 的键和键顺序相同。每行的 `h5_path` 为绝对路径，并解析（realpath）到对应的新 `0.h5`，即 `P/data/h5_trainorder/<root_id>/0.h5`；其他字段不变。

这四条由 `verify_repack.py`（`9a38222f…`）逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d15…`）只改写 `h5_path`，保留 `file_list.pkl` 的键、键顺序和其他字段。verify 核对的是 `h5_path` 解析后的目标，不核对路径字面写法。

## 2. 不等价之处（披露）

1. **物理布局和整文件 SHA 不同。** 新 `0.h5` 按训练读取顺序重排，整文件字节和 SHA-256 都与旧文件不同。所以 `artifact_sha256` 需要一张新旧映射表（第 4 节）；旧值仍是 application v2 中 `train_roots[*].artifact_sha256` 的值。`file_list.pkl` 也因为 `h5_path` 改变而有新的 SHA。
2. **小数据集的存放位置有偏移。** 小于 2,048 B 的数据集由 HDF5 的小数据聚合器放置，可能离本样本的大数据有一段距离。这里只报告偏移量（count、max、p99、median，单位 MiB），不作判定。它只是存放位置不同，数值没有差别。20 根中最大的 max 是 52.64 MiB（根 0006-r2）。
3. **HDF5 版本不同。** 服务器上重排和 verify 用的是 HDF5 2.0.0（verify 输出的 `hdf5_version` 字段）。本机测试用的是 HDF5 1.10.7（WSL，h5py 3.6.0，numpy 1.21.5）。本机测试只覆盖逻辑，不能代替服务器上的结果。

## 3. 账本口径

账本中的 COMMITTED 只表示这块空间已结算，不表示数据已被认可。每根的 done 记录也写着 `"ledger": "COMMITTED (space only, not data acceptance)"`。

## 4. 等价表

逐根的表由 `make_addendum.py`（`21986f28…`）生成，只读取 `cl104_repack/evidence/` 下的状态读取证据。每个文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；旧 SHA 必须与 application v2 逐一相等，否则脚本停下，什么也不写。

- `EQUIVALENCE_TABLE.json`（本轮生成：`2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587`）
- `EQUIVALENCE_TABLE.md`（本轮生成：`b59616164d80bb85595788af531e7231df46fcf418de0a014bc174a42e4372a9`）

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

**签字段落（草稿，签字版定稿时写入）：**

> 签字人在本补充第 1 节所定义的「内容等价」范围内，接收第 4 节等价表所列的 20 个新文件（新 `0.h5` 及其 `file_list.pkl`，以表中的新 SHA-256 为准），作为对应原冻结根的训练输入。
>
> 原有的接收条件全部保留：各根的原依据见第 4 节；其中 0001、0008 原为 CLOSED_RESIDUAL 经裁定接收（残余接收），重排只改物理布局，不改变内容与接收条件。
>
> 本签字不证明第 5 节第 ③ 环（正式读取路径上的序列身份，待预跑），也不授权训练；正式训练另需单独批准。

| 角色 | 签字 | 日期 |
|---|---|---|
| 用户 | | |
| 审查方 | | |
