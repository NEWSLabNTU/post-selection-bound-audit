# REPORT CL106r2：试点结果与剩余阶段本地小改

日期：2026-11-06。本版只在本地改动，没有连服务器，没有申请启动。`REPORT_CL106r1.md` 保持不变（`df6a05ea…`）。

## 1. 试点结果摘要（根 `train-s02-batch-0007-autobot-full`）

终态 `pilot_completed`，`invalid_reasons` 为 `[]`。作业 PID 2158373 在服务器时间 21:52:16 CST 写出终态后退出。

| 项 | 数值 |
|---|---|
| 新文件读取速度 | 146.70 样本/s（20,000 / 20,000 样本，136.34 s） |
| 原文件读取速度 | 37.30 样本/s（20,000 / 20,000 样本，536.13 s） |
| 计时前驻留比例（新 / 原） | 0.0049 %（311 页） / 0 %；上限 10 % |
| 读取设置 | workers 2，batch 128，按请求顺序读取 |
| 写入（账本计量） | 25,958,170,624 B；上限 26,586,595,328 B；R 26,855,030,784 B |
| 关闭时增量 | 0：`u_before_close` = `u_after_close` = 25,938,993,152 B，`final_over_limit` 为 false |
| 核对 | `--root` rc 0，0 个问题，38,063 样本；`--order-only` 通过（705,832 行） |
| 账本 | COMMITTED，按回复确认；artifact `507669f9926d45b5b1c224bbf33d6279`。只计空间，不等于数据接受 |
| 各步耗时 | 重排 5,565.4 s（复制 3,334.9 s，源 SHA 核对 105.9 s，其余约 2,124.6 s 未分项）；核对 1,928.3 s；测量 92.8 s；预检 2,232.7 s |
| HDF5 | 服务器 2.0.0；本机测试 1.10.7 |

**更正（read_02 报告）**：`small_data_drift` 是小数据集在新文件中**存放位置的偏移**，不是数值不同。

- 共 570,945 个小数据集有偏移：最大 11.29 MiB，p99 1.30 MiB，中位数约 0。
- 数值核对通过，0 个问题。

数据接受仍需用户签署冻结等价登记。

## 2. 证据（本地，`evidence/` 下）

| 次 | 目录 | stdout.jsonl | 判定文件 |
|---|---|---|---|
| 启动 | `repack_pilot/attempt_01` | `61f603f4eb68ee36771103f2c31296971bb496ea5288cce7664cb896ec985f96` | `f1e0d16bff2c86ee671fbc3d49afff2b58c997da42c98b58f80a0a27b7d0b725` |
| read_01（19:48 CST） | `repack_status_pilot/read_01/attempt_01` | `4095084d41040c17d7bfa638edca68cc5b50e4ee6a934d5478d700fc8381d549` | `a8cb459ce74406d15ddf2fb52430bdb1b558ff95b768d132bc8d6226e3dabcaa` |
| read_02（21:31 CST） | `repack_status_pilot/read_02/attempt_01` | `9a04f180b2367580861dd3551c7e01c54ffcd000486ff955e57f0ada0d9f5bb5` | `9c4f2722b1511ed8b861a7837f5fd96c4edd8b504dde9ffa94e7eac75ae816be` |
| read_03（22:07 CST） | `repack_status_pilot/read_03/attempt_01` | `4f22911b225038ac23a294b9a36573906f952b946cdc86af6d46a217d31228b3` | `34e61d6d64409d7eb95c326fdf6d636e74a5f54d8390a6605686cb3bf24f52aa` |

read_03 中服务器文件的副本：

| 文件 | SHA-256 |
|---|---|
| `rows.jsonl`（37 行） | `f42b3dcb1aac74d32de30cd2acd689d86347923d35592cd35e4da0e3a909e51f` |
| `terminal.json` | `936d9a764f985f1660d2809b469079c2829f33cc7508f7fc8b23af42975abca7` |
| `throughput.json` | `60fc589520c5ccd41e7fa7b776bcfd7f931e246a4f8403e0792002028c3f0af1` |
| done 记录 | `1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475` |
| verify 输出 | `a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8` |

read_01 的行数应为 28 行（第 27 行 `budget_gate`，第 28 行 `reserved`），当时报告误写为 27 行。

## 3. 本地改动（用户裁定 2026-11-06）

- **`run_repack_start.py`** `9bc33353…` → `0d5aa7ad…`，共两行：
  - 第 45 行：`DEADLINE_S = 129600  # 36 h` 改为 `172800  # 48 h`，仍只是检查时限。
  - 第 43 行：rest 阶段的 `expected_stdin_sha` 由 `b0e23b32…` 改为 `d917febb…`。这是上一行改动引起的哈希变化。
- 试点阶段的 `expected_stdin_sha` 保持 `65b26eab…` 没有改，原因：
  - 试点已用过，不再启动。
  - 新算出的试点 stdin 是 `96e3e7c8…`，与之不等，所以试点启动门现在会在本地第 2 步拒绝（exit 3），不会发出 SSH。
  - 服务器上的 `repack.lock.pilot_s01` 也会拒绝。
- **`REPACK_REST_REQUEST.md`** `e7c1e8a4…` → `fe38bcf2…`，按试点实测更新：
  - 启动 stdin 与 job.json；
  - 时限改为 172,800 s；
  - 耗时估计：每根约 2.1 h；19 根按字节比例约 37 h，加预检约 0.6 h；
  - 注明 HDF5 版本。
- 其余代码都没有改：`job_repack.py` `2b177d61`、`repack_h5.py` `36560d15`、`verify_repack.py` `9a38222f`、`run_repack_status.py` `1c4cad51`、`tests/test_job_repack.py` `d11690cb`。

核对：把 `DEADLINE_S` 临时设回 129,600 重算，两阶段 stdin 都还原为原值（`65b26eab…`、`b0e23b32…`）。两阶段载荷中不同的只有 `job.b64` / `job.sha256`；job.json 中不同的只有 `deadline_s`（129600 → 172800）。

| stdin | 原值 | 现值 |
|---|---|---|
| 启动 rest（207,355 B） | `b0e23b32a603026e5350316d88c72eaebae4e476c869b9f3bbf5e85db8b68e88` | `d917febb53c49503cbbf1a6e2df18457530df9e9f4b12f36609554b769a753cc` |
| rest job.json | `dc02b8925369c2ccf6f46b8edce74fefa286a81c54147c2064fba196086d1f09` | `e18d24c46d06ac05382779fad0ff3d539aed830ef04d00c61f27db99d48eb2ff` |
| 启动 pilot（207,371 B，仅计算，不采用） | `65b26eab2256870d870fc097bdff196641b186048031a37c919ea173b3dca6ca` | `96e3e7c8b46630f412adea0bb820341bda16ff3b467d0f46437d169c843ddb00` |
| pilot job.json（已部署的是原值） | `8e7904a909d173d0e7b7ed100df80407ea632fe046482c847fd70facb74a8551` | `e90dd78fc630d4f771589768ee0dbd55c72ab7ae34495d0c1d346a6c78de802d` |
| 状态 pilot | `9149e1c2a900e0cc8097f65fb8d147047eafedcdeb5ad86392b6bb598a535f5f` | 不变 |
| 状态 rest | `a054957eba4714dfae1dac6f4a7a6c21cdc3251dac641ee4d0a79602f21f135c` | 不变 |

## 4. 测试（只跑现有测试，没有新增）

在 WSL 中运行：numpy 1.21.5，h5py 3.6.0，HDF5 1.10.7。

- `python3 -B -W error::ResourceWarning -m unittest -v tests/test_job_repack.py`（`d11690cb`）：`Ran 18 tests in 9.448s`，`OK`。
- `python3 -B -m unittest -v tests/test_repack.py`（`3fcb4221`）：`Ran 33 tests in 5.442s`，`OK`。

测试 config 里自带 `deadline_s`（129600 或更小），不读 `DEADLINE_S`，所以本改动不影响测试。

## 5. 附注

- `cl104_repack/__pycache__/run_repack_start.cpython-39.pyc` 是 19:50 第一次状态读取时，`run_repack_status.py` import `run_repack_start` 留下的。它不在清单里，没有删。
- 剩余阶段的启动与状态读取都未申请、未批准。
