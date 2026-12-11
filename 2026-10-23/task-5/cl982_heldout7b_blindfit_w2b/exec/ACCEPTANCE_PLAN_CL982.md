# CL982 W2b 验收计划

在 241 单次执行，只用 CPU 和 nice 19。输入为 W2 已交付的三份绑定，远端原字节先核对本机绑定摘要。冻结函数只从 W0 部署目录导入。每项都对三个系统执行，任何不符合预期的结果立即停止。

| 性质 | 正例与期望出处 | 应被拒绝的输入 |
|---|---|---|
| P1 | 解锁原字节 SHA-256 等于各自绑定中的 `labels.unlock_sha256`。 | 保持原字节，将期望摘要切换为下一系统的绑定值。 |
| P2 | UTF-8 解出的原 token 通过部署版 `check_split('dev', 'scoring', token)`，登记路径是绝对路径。 | token 内存副本仅改 phrase 首字符，由原函数抛出 BlindRefused。 |
| P3 | 预期窗数从规格第 110 行读取。用绑定摘要核验的 `eval_windows.csv` 确定 dev 窗集合，因完整 LabelFree 会读缓存 NPZ 和账本分片。以冻结 `cache_index` 与 `load_window(..., npz_file=None)` 逐窗核对非空且唯一的组名。 | 元数据组名列表副本依次将一组改为空字符串或改为另一组的组名，两例均应报错。 |
| P4 | 绑定同一解释器运行 `-I -B`。直接用冻结 `_worker_env` 生成环境变量，HOME、TMPDIR、XDG_CACHE_HOME 与 cwd 都落在任务临时目录。报告 h5py、HDF5 版本。用 `os.stat`、`os.access` 检查绑定 H5 是可读常规文件，记录大小及 mtime。 | 对临时目录中不存在的路径调用同一元数据函数，须报错。 |

- `check_w2b.py` SHA-256 `f3d03b9f4ebb9cd3bb22ec38868e3f5396fe193a72bb655d18f37e8bff2693bf`
- `run_w2b.sh` SHA-256 `1d6def2801ba72ff67475cb7040204146dded15f67dec0d151ee3f2c3d000b84`
