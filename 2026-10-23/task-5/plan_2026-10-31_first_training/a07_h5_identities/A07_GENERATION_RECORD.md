# A-07 生成登记：dev (a) H5 ego 覆盖键

- 依据：RULINGS_2026-11-02_1448_A07.md（82c34fdc…）。本地生成，未连接服务器，未运行 7a 生产任务。
- 输入：`cl82_dev_v1_evidence\R1_H5_IDENTITY_BY_SCENE.csv`，SHA cdbcbcfe8ec610560c8f8937e86e333261a0c89e9781b11cd9da6f9ef552a2c6（2,915 行）。
- 脚本：`a07_h5_identities\make_h5_identities.py`，SHA e5fa909c9ae37886f3d15c7b5a8deeef44bbd4e973cd7caa5ee10c81b8d6b1d4；从 `a07_h5_identities` 目录运行 `python3 make_h5_identities.py`。
- 输出：`a07_h5_identities\DEV_A_H5_IDENTITIES_v1.json`，SHA **39759ba664a16d6957f8665b4096e70043e8d720fef64b74749a33a7637d6bd0**，102,353 B；排他新建，未覆盖任何文件。

## 规则落实
- `H_in` 只认精确字符串 `True`（选中）与 `False`（跳过）；其他值或缺失即停止。结果：True 2,132，False 783，无非法值。
- 按源行顺序输出 `{"identities": [[recording_id, actual_anchor_timestamp_us], ...]}`：`recording_id` 原样字符串；`actual_anchor_timestamp_us` 须匹配 `^[0-9]+$` 后以 `int()` 转换，不经 float。不截断、不归一化、不去重——选中子集有重复即停止（实际无重复）。
- 回读核对：2,132 项；每项为 `[str, int]`；与源文件选中子集按顺序逐项全等；键唯一；按消费端写法 `{(r[0], int(r[1]))}` 构造的集合与选中子集相同。全部通过。
- 首项 `["2021.05.13.17.53.42_veh-35", 1620928605001142]`，末项 `["2021.10.13.19.37.51_veh-28", 1634155020000371]`。

## 范围
- 只是 dev (a) 的 H5 ego 覆盖输入：7a 工具始终遍历完整 dev 名单，用这组键标记 H5 覆盖。2,132 项不构成新的完整评分总体；783 项缺口保留，不因此接受缺失、完成残留验收或签门 1。
