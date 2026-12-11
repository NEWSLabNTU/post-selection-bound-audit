# 服务器环境只读读取计划（CL v0.89 §6；只写文件，未运行）

状态：**工具已备好，未运行，未批准。** 用户决定：这次读取放在 C-2 驱动和本轮轮询结束之后，另批一次只读任务（批准附言第 13、46 行）。C-2 运行期间轮询会定时 SSH，何时读由用户定。

## 1. 文件

| 文件 | 作用 |
|---|---|
| `server_env_read\READ_PLAN.json` | 读哪些包、哪些文件、哪些根；没有 dev 根，且模式匹配不到 `dev-v1` 或 `data/h5` |
| `server_env_read\remote_env_read.py` | stdin 脚本主体 |
| `server_env_read\stdin_metadata_only.py` | 变体 A，不 import torch；SHA-256 `1a455037f921c953d1f78fd10ec0efdcdb0e711835caa00ff164127844222efa` |
| `server_env_read\stdin_import_torch.py` | 变体 B，额外 import torch 读版本；SHA-256 `164adab40d6d9a8a8c8f5f2fa68e4ec3bcb60675c5d7ac8a90e6ef656964e410` |
| `server_env_read\run_env_read.py` | 本地 runner；SSH 参数沿用 `cl87_c2_0003_readonly_check\run_forensics_0003.py` 第 40–42 行 |

## 2. 读什么

- **解释器：** `unitraj_cu128`，`python -B -I -`。**没有用 `-S`**：读包元数据需要 site-packages。
- **包版本：** `importlib.metadata`，只读元数据；未安装的也记 `null`。
- **Lightning / torch 源码 SHA：** trainer、回调、fit 循环、连接器、CheckpointIO、DataLoader、sampler、调度器、`torch.save` 等 26 个相对路径，含 `lightning/pytorch/…` 那一组，因为包名未知。
- **服务器上的 UniTraj 与 `base_dataset.py`：** `SERIAL_CONFIG_C2R_v4_1_B.json` 的 `unitraj_root` 下 11 个文件的 SHA。其中 `base_dataset.py` 应为 c190bd89…。
- **训练根布局：** 21 个目录（两个 batch-0003 名字都列，读取不决定用哪个）。**只列一层的名字与大小，不打开任何文件。**

## 3. 不读什么

不读 H5 或 `file_list.pkl` 内容（所以 `h5_path` 的实际值这次读不到，见 `SERVER_TEST_PLAN.md` 第 3 步）；不读任何 dev 路径；不读账本；不写服务器文件；不初始化 CUDA；不用 GPU。

## 4. 两个变体：由用户在批准时选

| | A：只读元数据（建议先用） | B：允许 `import torch` |
|---|---|---|
| 风险 | 最小 | 加载 torch 动态库，耗内存和时间；脚本先设 `CUDA_VISIBLE_DEVICES=''`，只读编译时常量 `torch.version.cuda` 和 `torch.backends.cudnn.version()`，不调用 `torch.cuda.*` |
| 多得到什么 | — | 编译时的 CUDA / cuDNN 版本，用于核定 `CUBLAS_WORKSPACE_CONFIG` |

静态测试核过 B 变体只碰 `torch.version.cuda`。B 变体的 `import torch` 在服务器 torch 上会不会触发 CUDA 初始化，本地只有 CPU 版，**未验证**。

## 5. 运行方式（批准后）

先从 PowerShell 运行，不要用 Git Bash。第一次不带 `--confirmed`，只做本地扫描，退出码 5，不建 attempt 目录，不连接：

```bash
python -B server_env_read\run_env_read.py "批准 CL v0.89：服务器环境只读读取" --variant metadata --c2-polling-ended
```

用户确认后，再带 `--confirmed "<用户原话>"` 运行一次。SSH 超时 900 s，须在后台运行。**一个变体只有一次 attempt，没有重试；** 目录已存在就退出码 4。批准行是工具里预设的文字，实际批准时要一致，否则要改工具并重算 SHA。

## 6. 判据与停止

- 退出码 3（计划被拒）或 4（A 变体里出现了 torch）：停，报告。
- SSH 失败：不重试，报告。
- 读到的值只回填到后续任务的配置，不在这次读取中修改任何文件；缺失的文件如实记录（`sha256: null`），不猜路径。
