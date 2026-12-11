# CL982 交付：盲终拟合 W2b 无标签预检

Tier 1 - 本报告记录 241 上可重做的 CPU 静态检查，误判可能使真实运行在 W12 因可预检的条件失败。
Action: none

**P1 通过：** 三份解锁文件字节摘要均等于各自绑定值。[C05][C06]
**P2 通过：** 冻结 `check_split('dev', 'scoring', token)` 接受三个 token，登记路径均为绝对路径。[C05][C06]
**P3 通过：** 三个系统各 2,915 个 dev 窗口在缓存元数据中均有非空且唯一的组名。[C05][C06][C12]
**P4 通过：** 三次 worker 等效环境的隔离导入均得到 h5py 3.16.0 和 HDF5 2.0.0，绑定 H5 路径均为当前用户可读的常规文件。[C05][C06]

| 系统 | P1 解锁摘要 | P2 冻结 gate 与绝对路径 | P3 组名数 | P4 导入与元数据 |
|---|---|---|---:|---|
| 20261006 | PASS | PASS | 2,915 | PASS [C06] |
| 20261007 | PASS | PASS | 2,915 | PASS [C06] |
| 20261008 | PASS | PASS | 2,915 | PASS [C06] |

三个系统均拒绝四项负例：调换另一系统的期望解锁摘要、改 token 的 phrase 首字符、将一组名改为空或重名、检查一个不存在的路径。P3 的空组名和重名分别执行。[C05][C06]

## 方法与边界

- 采用绑定摘要核过的 `eval_windows.csv` 取 dev 窗集合，避免完整 `LabelFree` 额外读取缓存 NPZ 和账本分片。随后按部署版 `cache_index` 和 `load_window(cache_dir, dict(row, npz_file=None))` 读取元数据。验收仅覆盖缓存中组名的完整性和唯一性。[C01][C04][C05][C13]
- h5py 使用与 worker 相同的解释器、`-I -B` 和冻结 `_worker_env` 生成的环境变量。在任务临时目录内复现私有 cwd、HOME 和 TMPDIR 布局。通过 `os.stat` 和 `os.access` 核到共享 H5 大小为 23,043,800,111 字节，修改时刻为 `2026-11-11T09:35:19.377216+00:00`。H5 内容未打开、读取或哈希，未构造读取器、启动 supervisor、改绑定、改放行单或追加访问日志。[C05][C06]

## 前提与交付

| 前提 | 核对内容 |
|---|---|
| 派发与审查处置 | CL982 派发摘要与 PASS 回执一致。范围按 CL981 对 CL975 的处置，仅做 W2b 四项。[C01][C02][C03] |
| 来源和运行身份 | 采用 CL977 W0 的 `code_v5` 和 W2 三份真实绑定。脚本先核远端绑定文件字节与 PC 留存副本摘要相同，再从部署目录导入冻结函数。SSH 仅 #6094，开头执行 `nvidia-smi` 和 `free -g`，预检使用 CPU、nice 19，远端退出码 0。[C04][C05][C07][C08][C11] |
| 验收计划与输出 | 计划摘要在执行前记下。目录保存脚本、原始 stdout 与 stderr、SSH 元数据和每系统一行的 JSONL 结果。原始 stderr 为空。[C05][C06][C07][C08][C09][C10][C14] |

```claims
C01 | sha | T5\cl982_heldout7b_blindfit_w2b\DISPATCH_CL982_BLINDFIT_W2B.md | 050c71645ecab295293d8a1ff031ac2016fba554e0bf1f7e155021fe6f56b503
C02 | sha | T5\cl975_keyan3_dispatch_w12_final_review\REVIEW_CL975_W12.md | 4c059ad8db4e781883f351188422dc70f7092570812701475646eddfde4a2e6b
C03 | sha | T5\cl981_keyan3_check_cl975_review\CHECK_CL981_CL975_REVIEW.md | c6561bb981e38a2edae55593448a52e982cf2fc8d9a46d8afa8007ede6dc1f3d
C04 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\REPORT_CL977_2.md | b9a23e27d9cc50d4798f3cc89ccfa9d09c5fc21be1c764d7368a45da56d3e70f
C05 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\check_w2b.py | f3d03b9f4ebb9cd3bb22ec38868e3f5396fe193a72bb655d18f37e8bff2693bf
C06 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\results_w2b.jsonl | 97c135ab6eadb9271105f9c5c041e5af96122b08e319f5a32cba5a7959a3cf39
C07 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\run_w2b.sh | 1d6def2801ba72ff67475cb7040204146dded15f67dec0d151ee3f2c3d000b84
C08 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\ssh_meta.json | e44f962c6ec3c6af6cd31e9855eb1dac98c698e1127e9595413a1a708e6ca476
C09 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\stdout_241.txt | 002d26a625235475f5fa8732ac5d9c4207956c21f170adffb9afce1aaaf37d7c
C10 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\ACCEPTANCE_PLAN_CL982.md | 6928e686cd4b9101475272bcd3429f7d447d46e9135844b1b269a5b5d8f8717f
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\scoring.py | 65 | contains "meta, _ = CB.load_window(cache_dir, dict(row, npz_file=None))"
C14 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\stderr_241.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
