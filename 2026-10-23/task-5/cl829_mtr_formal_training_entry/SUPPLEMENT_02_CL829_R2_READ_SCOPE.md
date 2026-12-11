# CL829 r2 补充 02：一次补齐 r2 各步要读的输入，并把“环境与代码”的读取改为常设授权

Tier 1 - 写错的代价是执行方再次为读取范围停下，或读到不该读的数据；恢复途径是新增的都是只读，数据目录逐个点名，开发集、留出集与评估数据照旧禁止。
Action: run [cl471_wayformer_training/entry/train_entry.py]
写于 2026-12-01 12:26，审查会话“Wayformer 装批修订审查（3）”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交出 `T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP1_NUPLAN_BATCH0001_SCOPE.md` 的执行会话“MTR正式训练入口执行” [C02]。

## 0 审查方的错与这次的做法

- 停步成立。r2 没有点名第 0001 批的位置。补充 07 的读回写过“0001 沿用已核验产物”，我读过这一句，却没有追它的路径。CL722 的读回脚本写明它在 `/mnt/disk1/thsxw/cl722_supp04_20261129/` [C03][C04]。
- 这次不只补这一处。我把 r2 每一步要读的输入逐项列出，在记录里查到位置，下表一次给全。其中第 2、3、4 行 r2 也没给，不补的话你会再停 [C05][C06][C07]。

## 1 新增的只读数据（逐个点名）

| # | 主机 | 路径（只读） | 用于 | 位置的出处 |
|---|---|---|---|---|
| 1 | 243 | `/mnt/disk1/thsxw/cl722_supp04_20261129/` 下的 `repack_result.json`、`record_digests.jsonl`、`lzf768/0.h5`、`lzf768/file_list.pkl` | nuPlan 第 0001 批的 MTR 产物与证书 | [C03][C04] |
| 2 | 243 | `/mnt/disk1/thsxw/cl447_wayformer_h5/h5/` | nuPlan 物理身份对照用的 Wayformer 训练 H5（20 批）；只读 `scenario_id`、`center_objects_id` 与清单 | [C05] |
| 3 | 142 | `/tmp3/thsxw_wf/formal_v3_2/frozen/` 与 `/tmp3/thsxw_wf/formal_v3_2/configs/` | Wayformer 正式训练的冻结清单、根记录与配置，用于定 nuPlan 的冻结次序 | [C06] |
| 4 | 241 | `/home/thsxw/womd_training/cl213/` 下各种子的 `configs/` | AutoBot WOMD 正式训练的配置（根次序、`train_shuffle`、`data_order_seed`），用于定 WOMD 的冻结次序 | [C07] |

## 2 常设授权：环境、代码与证书的只读

为下列各项读取或执行解释器时，不需要逐个点名：
- 解释器、虚拟环境、已装的包；
- 源码树、编译出的算子；
- 配置文件；
- 构建、打包、接收、落地的证书与回执。

条件：
- 在本账户 `thsxw` 自己的目录下（`/home/thsxw`、`/mnt/disk1/thsxw`、`/tmp3/thsxw*`、`/mnt/evo/thsxw`）；
- 由 CL722、CL471、CL823、CL213 的记录点名为本派发所需步骤的环境、代码或证书；
- 交付里逐条列出：用了哪个路径，是哪份记录点名的 [N01]。

**这条不覆盖：**
- 任何数据文件。数据只读第 1 节与 r2 点名的；
- 开发集、留出集、确认集与评估的任何数据与标签；
- 其他线的运行输出。r2 已点名的状态文件与结果行除外。

拿不准某个路径属于环境还是数据时，按数据处理：停下问。

## 3 不变的

- 写入范围不变：r2 第 5 节加补充 01 的那一个目录。
- 第 2 节各条约束、停下类别与验收全部不变。
- 第 0 步从本补充重核，然后从第 1 步续行。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP1_NUPLAN_BATCH0001_SCOPE.md | 1ae44642afd43b60a2368b8490361d290152be5e590279ca2f7ae6185b703186
C03 | line | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\build_readback_r2.sh | 55 | contains "batch1 = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')"
C04 | line | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\build_readback_r2.sh | 61 | contains "sizes(batch1 / 'lzf768', ('0.h5', 'file_list.pkl'))"
C05 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 53 | contains "/mnt/disk1/thsxw/cl447_wayformer_h5/h5"
C06 | line | T5\cl471_wayformer_training\remote\make_config_v2.py | 12 | contains "FROZEN = '/tmp3/thsxw_wf/formal_v3_2/frozen'"
C07 | line | T5\cl213_womd_training\REPORT_CL213_START.md | 81 | contains "/home/thsxw/womd_training/cl213/womd-s20261006-v1/configs/womd-s20261006-v1.json"
C08 | exec | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
N01 | nocode | 授权条款，不是代码行为
```
