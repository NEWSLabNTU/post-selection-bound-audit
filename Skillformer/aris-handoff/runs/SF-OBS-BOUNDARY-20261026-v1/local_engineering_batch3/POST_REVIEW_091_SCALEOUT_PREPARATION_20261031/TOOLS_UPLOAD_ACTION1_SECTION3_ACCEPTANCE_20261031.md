# tools-upload 动作一：请求第 3 节验收

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：`tools-upload`  
总体尝试：第 2/2 次；首次尝试只在本机 policy 门禁失败、没有创建记录目录。本次 runner 使用其固定目录名 `SCALEOUT_TOOLS_UPLOAD_V1_ATTEMPT1`。  
结论：**PASS**。

## 1. 固定绑定

- 请求 SHA：`136686305e130ad7f8f1d3b8d3a806df88fb311b03a99b8b138f12e1a53ad1f8`
- runner SHA：`eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`
- prepare SHA：`bdb9ea1f13be8939da1257b076c17fb553d3fcdcc7792f871238ad03e36e4618`
- finalize SHA：`408185af5160ef49b2344389bdd9de914a372dc2f44bd8cba6f878f3ed15534c`
- review 092 SHA：`ae50ceaca593804fc6e6e90a69e371d23211b0eb8a22f7ad57fbab207d3edba7`
- 启动前 `require_policy` 全键/值和实际文件 SHA 静态核对：PASS；启动 policy SHA `3a2817dab1f9a8917ef953d31ea1c71d8322235dc9fbf52841a32a4af9aa2601`。

## 2. 传输封套

外层退出码 0。`SUMMARY.json` SHA：`bce9d598f52ab6a9109e7c6043df0b8609c664559a06f436cafe488eb5bbf24b`；schema/action 正确，runtime 为 CPython 3.9.13，`shell=false`，`retry_performed=false`，`automatic_cleanup_performed=false`，未记录私钥路径。

五步全部满足：

| 步骤 | returncode | transport_error | stream_complete | stderr |
|---|---:|---|---|---:|
| prepare | 0 | null | true | 0 B |
| SCP helper | 0 | null | true | 0 B |
| SCP stat | 0 | null | true | 0 B |
| SCP map | 0 | null | true | 0 B |
| finalize | 0 | null | true | 0 B |

prepare/finalize 原始 stdin 的 streamed SHA 分别与批准脚本 SHA 完全一致。

## 3. 两次四项预检

- prepare：load1 `3.94`；MemAvailable `48,289,268 KiB`；I/O PSI some/full avg60 `0.65/0.65`；
- finalize：load1 `4.02`；MemAvailable `48,386,056 KiB`；I/O PSI some/full avg60 `0.59/0.59`。

均满足 load1≤24、MemAvailable≥8,388,608 KiB、some≤10、full≤5。

## 4. 远端最终回读

最终目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/tools_post091_v1`。

| 文件 | 完整 SHA-256 | hard links | mode |
|---|---|---:|---:|
| `formal_frozen_parents_v1.py` | `fd4dd9f0fa9abf2055d28f546df89542a57c521929e394d96514f893cc2f7377` | 1 | 400 |
| `stat_parent_shards_v3.py` | `19f4238a5b6e62d0206ce92bd97e068b37063ab39e493c89f59ebc1974e66009` | 1 | 400 |
| `verify_server_parent_map_v4.py` | `3d49d6ca618cb8552ef1d5508ab843d06ab442139324c8eafee33103bf4b4368` | 1 | 400 |

路径、SHA、单硬链接和 mode 400 全部与请求一致；finalize 打印 `TOOLS_UPLOAD_FINALIZED`。因此按请求第 3 节登记 `tools_upload_status=PASS`。

## 5. 锁定与边界

runner 返回后、读取上述回执前，policy 已先重新上锁。动作二 `stat-request-upload`、动作三 `full-stat` 从未打开或执行。没有真实 DB/GPKG/mini 内容读取，没有提取、安装、GPU、loader、模型或科学分析；没有自动重试或清理。
