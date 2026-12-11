# 旧 oracle 分解：最短账本取回清单（只读路径线索）

**用途：**只取回旧 dev80 的既有结果，使 `G_swap = G_del(o*) + F(o*,i*)` 可逐窗复算；不重跑模型、不读取新 confirmation 数据。

## 原主机路径线索

本机代码把旧资产固定在同一旧主机的 `/root/autodl-tmp`：

1. `/root/autodl-tmp/h_run_v1/formal/records_SF.csv`
2. `/root/autodl-tmp/h_run_v1/formal/records_WF.csv`
3. `/root/autodl-tmp/h_run_v1/inputs_manifest.json`
4. `/root/autodl-tmp/h_run_v1/structure/action_map_SF.npz`、`action_map_WF.npz`
5. `/root/autodl-tmp/h_run_v1/structure/structure_SF.json`、`structure_WF.json`
6. `/root/autodl-tmp/data_size_learning_curve_v1/data/{SF,WF}/{scene_id}/complete.json`
7. `/root/autodl-tmp/data_size_learning_curve_v1/data/{SF,WF}/{scene_id}/gains.npz`
8. 若仍存在，`/root/autodl-tmp/h_run_v1/formal/` 下生成 records 的原始逐动作/状态清单及其 SHA 清单。

路径依据：`q2_rules.py` 固定 `LC=/root/autodl-tmp/data_size_learning_curve_v1`、`HROOT=/root/autodl-tmp/h_run_v1`；`train_select.py:17–42` 从 `records_{model}.csv` 读取完整 base/delete 标签；`data.py:96–137` 将全部 swap 的 `J1` 与 `D=J0-J1` 写入每窗 `gains.npz`；`mode_check_v1/run.py:130–138` 曾对上述 H records、action map、structure 与 manifest 计算冻结 hash。

## 最少必需字段与校验

- 每窗身份：`model, scene_id, recording/group, N, K, checkpoint/hash, J0`。
- swap 动作：稳定 `o_token,i_token` 或经 action map 可唯一还原的 `o_rank0,in_rank0/action_index`；完整 `J_swap(o,i)` 或 `G_swap(o,i)`。
- delete 动作：同一窗口每个 `o_rank0` 的 `J_delete(o)`；旧 records 使用 `obj_rank=1..K`，连接时必须显式转换为零基 rank。
- 顺序语义：删除后保留原 rank 顺序并传 `K-1`，不补位；swap 索引必须验证为 `o*(N-K)+incoming_offset`，不得只按数组位置猜。
- 完整性：每窗应有 `K(N-K)` 个 swap 和 `K` 个 delete；核对 manifest/complete.json SHA、有限值、`J0` 一致、oracle action 与 `argmin J_swap`/tie-break 一致。

取回后才可精确计算：`H=J0-J_swap(o*,i*)`、`G_del=J0-J_delete(o*)`、`F=J_delete(o*)-J_swap(o*,i*)`，以及固定 `o*` 对全部合法 incoming 的均匀精确均值。旧 `oracle_*.csv`、Q2 `actions.json/formal.csv` 与 random identity 表本身缺少这些同-outgoing 配对损失，不能替代。

**状态：**清单仅记录取回目标；未连接主机、未确认这些原路径当前仍存在。
