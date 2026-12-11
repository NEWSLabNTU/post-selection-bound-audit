# CL286 代码冻结记录

**状态：第一阶段快照，未冻结。** 规格 §6 的冻结要等第 8 闸（封存）完成后才成立：届时需要八闸记录以及正幅逐文件清单。本文件现在只记录第一阶段结束时的代码与绑定，供冻结版对照。冻结时若有任何一行改动，须在冻结版中写明。

快照时间：2026-11-18 19:36 +08:00。

## 代码（本地 = 241 部署，逐字节一致）

| 文件 | SHA-256 |
|---|---|
| `cl286_forward.py` | `24b824ad81b8420ad30aa3ddd98ff976997d0c22c3fbaca8ebc78e171ff1306a` |
| `cl286_analysis.py` | `8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b` |
| `cl286_gates.py` | `8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535` |
| `cl286_constructed.py` | `4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6` |
| `tests/cl286_reference.py` | `cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69` |
| `tests/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| 部署包 `deploy_v2.tar` | `6201be394374556a4d59e0770121bc3a78bfc5e019b58920bce37aaeb93c10b3` |
| 部署包清单 `deploy_v2.manifest.sha256` | `30d41ca587aa674b833865cf3abb7764cc546863e808c8fe74d4792bd3f467c7` |
| 241 `run_gates.sh` | `d1f23631a62636e381abb85d278ae6d428d15cd3c928af7474c998a193ba2b45` |
| CL131 tools 树 | `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` |

241 路径：WORK `/home/thsxw/cl131/cl286_noise_controls_execution/code/`；DATA `/mnt/evo/thsxw/cl286_noise_controls_execution/`。

**`cl286_forward.py` 主要函数（行号）：**

| 函数 | 行 | 函数 | 行 |
|---|---|---|---|
| `window_order` | 49 | `window_counts` | 57 |
| `n_angles` | 66 | `draw_vectors` | 77 |
| `shift_row` | 89 | `noise_moves` | 104 |
| `build_noise_rows` | 114 | `window_map` | 127 |
| `forward_noise_window` | 136 | `noise_header` | 177 |
| `repair_index` | 203 | `disk_guard` | 228 |
| `write_shard` | 235 | `read_noise_shard` | 247 |
| `run_noise` | 258 | `perturb_n2_sources` | 309 |
| `n2_window` | 330 | `n2_ledger_header` | 346 |
| `run_n2` | 362 | | |

**常量：**

- VERSION `cl286-noise-1`
- `PAUSE_FREE_BYTES` = 70 GiB
- 正式批 B=128，三颗均为 store=full

## 绑定

| 对象 | 值 |
|---|---|
| 缓存头 | `b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002` |
| 账本头 20261006 | `7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491` |
| 账本头 20261007 | `26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e` |
| 账本头 20261008 | `9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42` |
| ckpt | 20261006 `84e51bcd…`、20261007 `e5faf007…`、20261008 `2fc343be…`（ssh_log #469/#470） |

批数：每颗 r = 14,066，v = 14,828。

## 闸记录（八闸中已完成五道）

| 闸 | 记录 | SHA-256 | 结论 |
|---|---|---|---|
| P | `stageA/records/gates/GATE_P.json` | `f78b9499f3d72a3fcc27444736eecba5d66704968d7bc395eb326ea64e8a82eb` | 通过 |
| T | `stageA/records/gates/GATE_T.json` | `9bc78fc8f45ab24b907beac88688f3ad62b9348cb8d69b48ae33781962a43fa3` | 通过 |
| U | `stageA/records/gates/GATE_U.json` | `3843ca2008d2711d24c69e9976126d4eef69cef908c5fe51efa75d53354a7b80` | 通过 |
| K | `stageA/records/gates/GATE_K.json` | `4ecda69e0cbd42fb4e4b71011d7bbd9040338db4da43446e7d4dcf79fad31c0a` | 通过 |
| 伪真值 | `stageA/records/gates/GATE_PSEUDOTRUTH.json` | `1eaf868ee56851c25a8ee88c980b4613d9e8ea93451ca4bf5edad52113f4180e` | 通过 |
| R | — | — | 未跑（需 GPU，等触发） |
| V | — | — | 未跑（需 GPU，等触发） |
| 第 8 闸（封存） | — | — | 未跑 |

正幅逐文件清单：尚未生成。
