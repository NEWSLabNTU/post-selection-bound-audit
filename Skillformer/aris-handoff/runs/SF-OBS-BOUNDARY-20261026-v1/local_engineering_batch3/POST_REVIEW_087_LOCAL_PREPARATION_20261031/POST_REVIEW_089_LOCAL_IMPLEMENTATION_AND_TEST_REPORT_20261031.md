# 089 后本地实现与合成测试报告

状态：`LOCAL IMPLEMENTATION COMPLETE / SYNTHETIC TESTS PASS / NOT REVIEWED / ALL EXECUTION LOCKED`。

本报告只记录实现和测试事实，不构成自审。代码、设计和测试须交 Claude 做 cross-family 复审；复审 PASS 前不得生成或执行通用 stat、地图复查、提取或 finalizer 的真实请求。

## 1. 首个 D0 loader 往返数值检查

用户批准的动作二只启动一次，runner 外层和 SSH 子进程均退出 0；返回后先关闭服务器、真实数据、数值数组和 loader 开关，再读取本地证据。按请求第 5 节验收为工程 PASS：input/target 各 239 条，identity 对齐、completion gate、recheck 和时间校验均为 true；所有数值字段 NaN、`+Inf`、`-Inf` 总数均为 0；shape/dtype 符合 store v5。

stderr 原始文件 86 B，SHA-256 `9739139fc31ab7c000e045360d24791b56e6055cefa7b37626f46942b0cfa547`，完整内容是：

```text
PREFLIGHT load1=5.19 mem_available_kib=46544916 io_some_avg60=0.09 io_full_avg60=0.05
```

它是预检读数，不是 traceback 或工具错误。逐字段 shape/dtype/range/mask 与完整验收依据见 `FIRST_D0_LOADER_ROUNDTRIP_NUMERIC_CHECK_ACCEPTANCE_20261031.md`，SHA-256 `dc002c869433b0061ddeab80d6f20ff7347dc3423225ef9805d582a3fe729da2`。该 PASS 只表示工程往返；没有误差、模型或科学分析，也不授权其他父日志。

## 2. 设计 v4

`FULL_EXTRACTION_DESIGN_DRAFT_POST089_V4_20261031.md`，SHA-256 `010c22308848f61b145527017f24752839cdb7487a6284f5eb598c818915f5ce`。v3 原样保留。

v4 增加：

- 通用 metadata-only stat 与通用地图复查工具进入本地实现范围，阈值和读取白名单不变；
- 地图复查一律用每座城市冻结 D0 按 grid 排序的中等规模父日志；设计列出主候选和相邻候选，不能自动替换；
- Las Vegas 先前小父日志的地图 PASS 仅保留为历史证据，全量阶段也须重新使用中等 D0；
- 标定报告逐父日志披露 `rchar/record`、物理读/record、leader/其他进程读量，并以未截断 OLS 提供仅供规划的固定项估计；
- 089 P3 的 `rchar` 偏紧风险保留披露，公式未改，超限仍失败关闭。

四城市主候选是：Boston `2021.09.07.15.28.24_veh-40`（rank 21/41）；Las Vegas `2021.05.14.18.15.19_veh-35`（13/25）；Pittsburgh `2021.09.03.17.40.20_veh-42`（26/52）；Singapore `2021.09.10.07.07.06_veh-49`（28/56）。候选只由冻结 CSV 与已保存 capture 计算，没有读取服务器或新真实数据。

## 3. 新实现与 SHA-256

| 文件 | 用途 | SHA-256 |
|---|---|---|
| `tools/stat_parent_shards_v2.py` | 通用 metadata-only stat | `7211cf4ca545a3e558501f48e9b1977ab8c182f654be3fbc3619f0e4e7b627fa` |
| `tools/verify_server_parent_map_v3.py` | 通用 D0 地图对齐复查，旧阈值/白名单不变 | `6f57ca6e0035d310da60baf17b67e43e56c3427a1b9e62cdee2cc3c781966aeb` |
| `tools/formal_parent_receipt_v1.py` | 父级工程回执；不打开 `.npy` | `eef8a4094d8335c30f201001ed2d22bfd4c4baefddb430defa69432602bf24d3` |
| `tools/formal_extraction_ledger_v1.py` | 不可变单向状态账本 | `ba289eb0d909c270defec66d40f0cbbbefffe6f59f3a8c53ce4642d70822cf7c` |
| `tools/formal_extraction_finalizer_v1.py` | 仅聚合 ENGINEERING_ACCEPTED；硬链接且不读数组 | `2903125f8ec868a69c74c68dbfc65717e285cf477378a6be6c832e7b7735c62a` |
| `tools/test_stat_parent_shards_v2.py` | stat 合成测试 | `75236393f6351efb3961782e168f134fc87dffe2491baee98ec9950df74e0fe1` |
| `tools/test_verify_server_parent_map_v3.py` | SQLite/GPKG 合成地图测试 | `9f70184b26d50462c5a3e44ae3c4ec9f558d2ae3a7c3d91fab0affd2f098028c` |
| `tools/test_formal_parent_pipeline_v1.py` | 回执—账本—finalizer 端到端测试 | `f4fdea47455b8d1c731a4f358f9b0b5aee2c6854fa4c0a3ae458c33f6ba8987b` |

finalizer 的合成端到端测试会把 `Path.read_bytes()` 对 `.npy` 替换为一调用就报错的替身；全流程仍通过，证明 finalizer 没有打开数值数组。聚合产物用同文件系统硬链接，经 inode/device 核对；loader store 的 SHA/shape/dtype 复核在测试中通过。账本测试证明终态不能重新进入 RUNNING。

## 4. 解释器与依赖

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`
- Python：3.9.25
- NumPy：2.0.2
- PyTorch：2.7.1+cu128
- nuPlan 包：`/home/thsxw/skillformer_envs/sf_server_cu128/lib/python3.9/site-packages/nuplan/__init__.py`（既有登记版本 1.2.2）
- `CUDA_VISIBLE_DEVICES`：空；测试不用 GPU。

版本输出 SHA-256：`1bda5fa487a7b9adb9558cc7bc3e7e40a72f4ded1c97fd94b73baa70ada32719`；版本 stderr 为空。

## 5. 四次落盘尝试

首次从受限沙箱启动 WSL 在入口层返回 `WSL/E_ACCESSDENIED`，证据目录不存在，测试未启动；随后在获批的本机 WSL 边界内启动 Attempt 1。

| Attempt | 退出码 | 结果 | tests stderr SHA-256 |
|---:|---:|---|---|
| 1 | 1 | 7 项通过；3 项在夹具调用 `manifest_bytes` 时漏传 `files` 键，未进入被测实现；记录保留 | `1f926fa3f1bf73d9c0539fa81863658df096949dc2220789993b7436b0734979` |
| 2 | 1 | 9/10；缺失 summary 的负向测试得到原始 `FileNotFoundError`，实现改为统一 fail-closed `Refused`；记录保留 | `e9e739da9ca977709ecc78379505414531182e60fdf2ef3ba7334b3cc35a7bd3` |
| 3 | 0 | 10/10 PASS | `d405c0e1c0064ce735b2d4e9210f0ebab0e1f0b8736f227a31ed2656a1dae2a1` |
| 4 | 0 | 11/11 PASS；增加“不读 `.npy`”与“终态不重启”断言 | `1d9531f8e65467f24fb4f8fc3fb2b05cceb51f65185487569140a2636fee4a7c` |

Attempt 4 的 `exit_code.txt` 和 `tests.exit_code.txt` 均为 `0\n`，SHA-256 `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`；tests stdout 为空，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。11 项在 1.397 秒内完成、0 skip。

四份命令记录 SHA-256 依次为：

- v1 `38fe0f98d3a0ccadf0e70119744af7f63edb5a449cffcb050f9f66e27e9b7326`
- v2 `2e25bd61f3c3d561e193303800ffb9908006809acd3d00d3602394c8842fb41b`
- v3 `4ad15e9ab9b6ee0400e2936b7bd314873d2c71dfbedc54087bf9352fb52cbefc`
- v4 `d041a72ca3636ebd88e9b28eb5f31c4eee10f66b68b7abb63cff152dc4909f40`

这些 `.sh` 是本地测试命令记录，不是服务器动作脚本，也不是研究实现代码。

## 6. 边界与待办

- loader 数值检查结束后没有任何新服务器连接；
- 本地阶段没有读取真实 DB、GPKG 或 mini，没有安装，没有 GPU/模型运行，没有科学分析；
- 没有修改已验收首个 D0 运行目录；
- 没有生成 3,295 分片 stat、四城市地图复查或提取的可执行请求；
- 所有执行开关为 false；
- 没有自审。下一步只应由 Claude 对设计 v4、五个实现文件和三份测试做 cross-family 复审。

