# 本地硬上限与只读辅助脚本第 3/3 轮测试记录

日期：2026-10-30（北京时间）  
授权：只限本地修复、合成测试和最终 fresh 复审；没有连接服务器、读取真实数据或 mini、安装依赖、调用 GPU。

## 环境

- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13。
- WSL：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；numpy 2.0.2；torch 2.7.1+cu128；nuplan-devkit 1.2.2；pyogrio 0.11.1；GDAL 3.10.3。
- 所有科学依赖测试均设 `CUDA_VISIBLE_DEVICES=`，没有 GPU 调用。

## 保留的失败和诊断证据

1. 首次重跑用了 WSL 非交互环境里不存在的 `python` 名称，shell 返回 127，测试未加载。随后按 tracker 已登记的绝对解释器重跑。
2. v3 监督器第一次 5 项测试为 4 PASS、1 FAIL：首次采样失败用例在子进程安装忽略 TERM 的 handler 之前就注入失败，子进程因此被 TERM 正常终止，测试未观察到 KILL。测试夹具随后增加一个有 2 秒截止时间的 ready 标志，确认 handler 已安装后才注入首次采样失败；监督器语义未因该失败放宽。
3. Windows 首次从项目根目录按文件路径调用 unittest，同目录模块不在导入路径，3 个测试模块均未加载。改用 `aris-handoff/tools` 工作目录后通过/按平台跳过。
4. 8 GiB 探针第一次把实际函数名 `_load_dependencies` 写成了不存在的 `dependencies`，非零退出且没有产生结果文件。修正探针后才生成下述哈希锁定结果。
5. zombie 探针确认退出后直接重新打开 `/proc/<pid>/io` 会 `EACCES`；这项负结果是 v3 必须在进程存活时预打开 FD 的依据，不被隐藏。

## 最终联合测试

最终命令（WSL，CPU/串行）：

```text
python -B -m unittest test_stat_first_d0_shards_v1 test_verify_server_parent_map_v2 test_proc_io_supervisor_v3
```

- WSL：17/17 PASS，0 skip，3.852 秒，exit 0。
- Windows：2 PASS、15 个按 Linux `/proc` 或 GPKG 依赖条件 skip，0 FAIL，0.035 秒，exit 0。

17 项由 stat 3 项、地图复查 5 项、监督器 9 项组成。监督器新增/最终覆盖包括：

- 自然退出后的最终输出和最终 `rchar` 超限由 waitid/proc-io/wait4 判定，不依赖轮询；
- 首次采样失败、子进程忽略 TERM 时，在有界等待后确实发 KILL并写失败回执；
- zombie 最终 io 不可读时失败关闭，不冒充完成；
- 启动失败也在可信回执路径写回执，且没有无界等待；
- 已计量 PID 的 stat 权限后续丢失时失败关闭；
- 阈值公式确实为 `S+M+2 GiB` 和 `4*(S+M)+512 MiB`；
- 完整包装链执行真实 `formal_data_extract_v5.main`、真实 spawn/store/gate，并启动 resource tracker。

## 8 GiB 与最终计量探针

- `RUNTIME_IMPORT_SPAWN_PROBE_8G_20261030.json`：parent/真实 spawn child 都在 8 GiB 地址空间限制下导入 torch、nuPlan、pyogrio/GDAL 和处理器依赖；最大 `VmPeak=4,550,828 KiB`。结果 SHA-256 `ed3da3ffb8232b34faeb619b24b316dfad9847a387a200c6d25839545d1002cd`。
- `ZOMBIE_FINAL_IO_PROBE_20261030.json`：直接 zombie reopen 失败，预打开 FD 成功读最终计数，再由 wait4 回收；结果 SHA-256 `bb6a6bf5b997ffc32a54555faada78ea4544fa47905697bc39e58473624fb155`。

## 持久化的完整包装链证据

完整顺序是监督器 → nice → timeout → env -i → choom → prlimit → GNU time → 合成驱动中的真实 `formal_data_extract_v5.main`。结果：

- 状态 `completed`，leader exit 0；
- 轮询观察 6 个进程身份；最终取得 leader 和 resource tracker 两份 waitid/proc-io/wait4 记录；
- 最终 `read_bytes=74,997,997 B`、`rchar=14,854,555 B`、输出 `999,799 B`；
- resource tracker 没有造成残留误判，残留宽限实际使用 `0.000201 s`；
- 回执 `ROUND3_FULL_WRAPPER_E2E_20261030/receipt.json`，SHA-256 `a377eb90cf23509ef0edb9efd940d81460356b326f4b9c7539331822a1b64c0f`；
- GNU time 记录 SHA-256 `1657e8601b9ca2618d13230ae931f12437bf8305c48986664c2749453e02aae1`。

## 送审文件及完整 SHA-256

- `HARD_LIMIT_PLAN_V3_DRAFT.md`: `f115847b1c9fd5831df2c552fadfdc9c62cb55b42ef2d0fe64b4bbc7af0d0a28`
- `stat_first_d0_shards_v1.py`: `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- `test_stat_first_d0_shards_v1.py`: `2e35ab7798094fb96cc07e53964538eb8b692df05afbca4259b0a7a9b3c5730e`
- `verify_server_parent_map_v2.py`: `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`
- `test_verify_server_parent_map_v2.py`: `ef69a1d1f672eb821a280e6dcfa6fa33207361aff82ea18f64b2806a4ce1a91c`
- `proc_io_supervisor_v3.py`: `6abd57e3f5d5a5514b7a78f94eba2a812f37f545d9a349daab32ce29ffb80343`
- `test_proc_io_supervisor_v3.py`: `9520d936bd6e6fc8796aeea957d5bc1a608755bf33136f23d5ed491358612523`
- `runtime_import_spawn_probe_v1.py`: `bddcadf01eb8566c4004f84785a14831d0ddb1388b112e8e7dbadd20b2a53422`
- `zombie_final_io_probe_v1.py`: `f4af6f32af294fa75d641dbec6cdcb2730c1f3f26b8eb345ba5db11820f64710`
- `synthetic_formal_extract_v5_entry_v1.py`: `0e0bd9c303be497f954f094c58db10d672dac8bf2b475eb371def56488ba343a`
- `synthetic_formal_data_extract_v5_entry_v1.py`: `5cc5e7211f24e5dec24e8963f746664a64639b6515ebc1a2954339e1948234b4`

本文、脚本和测试均不是 stat、地图复查或真实提取的执行授权。

