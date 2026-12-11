# formal_241：相对 CL123 `formal_139\` 的改动

来源：`..\cl123_seed2_139_prep\formal_139\`，已按 `DELIVERY_MANIFEST_CL123.sha256`（594/594 OK）核对。完整逐文件差异见 `DIFF_formal_139_to_241.diff`（成对比较 139 → 241 文件）。

| 文件 | 改动 | 理由（PROMPT B 部分） |
|---|---|---|
| `job_formal_local.py`、`CHANGES_job_formal_local.md`、`DIFF_job_formal_to_job_formal_local.diff` | **未改**（逐字节相同） | job 里没有主机或路径常量；GPU 核对用 payload 的 `gpu_target.bus_id`，本地预算核对用 `statvfs(write_domain)`，都随 payload 变到 241 |
| `make_formal_payload_139.py` → `make_formal_payload_241.py` | 数据根 `P=/mnt/evo/thsxw/unitraj_av2_v1` | "数据根为 /mnt/evo/…" |
|  | 部署目录 `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007`，写域 `/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007`；`check_paths()` 拒绝含 dev/val/validation 段或不在 `/home/thsxw/` 下的路径 | "输出目录放在 /home 机械盘…不得含 dev、val、validation 路径段"；部署目录里有 logs/job 输出，也放 /home |
|  | 空间检查改为 `df $SPACE_PATH`（`/home/thsxw`，输出盘），下限 150,000,000,000 B、配额 4,294,967,296 B | "配额与剩余空间下限针对输出所在的盘" |
|  | `--gpu-bus` 改为"允许的卡、按顺序"：`00000000:04:00.0`（GPU1）和/或 `00000000:02:00.0`（GPU0），只能 GPU1 在前；每张允许的卡各生成一份 job_payload/job.json；启动脚本依次检查，取第一张空闲卡（显存 < 1000 MiB 且无计算进程）部署其 payload；都不空闲 STOP；bus 与 index 不符 STOP | "运行时选空闲卡，先 GPU1 再 GPU0；都不空闲就 STOP"，且 GPU 仍是命令行必填裁定 |
|  | H5 完整性：`VERIFY=/mnt/evo/thsxw/cl125_transfer/verify.txt`；STAT 记录取 `evidence\h5_stat_241.txt`（A 部分产物），生成时核对 40 行顺序与 expected_h5 一致、大小与 139 的 `h5_stat_139.txt` 一致；启动时只比 size+mtime，不重算 SHA；file_list.pkl SHA 与冻结 manifest SHA 核对照旧 | "以 A 部分 verify.txt 40/40 OK 与 h5_stat_241.txt 一致为准" |
|  | 冻结 H manifest 源：`/mnt/evo/…/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl`（CL116 拷到 241 的 CL107 部署），SHA 仍为 `b7f960c4…`；部署时复制到 /home 的部署目录 | 同 CL123 |
|  | payload：host `10.4.42.241`、hostname `newslab-server-241`、exp_name `cl125-formal-s20261007-v1`、`rulings.gpu_bus_allowed`、`local_budget_basis` 文字 | 如实描述 |
|  | `first_seed_lineage_sha256` 与 CL123 相同：必填、工具不代填 | "照 CL123 formal_139 的处理方式绑定 seed 1 的 lineage"（CL123 D04/D13） |
|  | `entry_template()` 的子进程设 `PYTHONIOENCODING=utf-8` | 本机 Windows 代码页为 GBK 时，原写法解码失败（CL125 D13） |
|  | 不再导入 CL123 的 `sandbox_ssh`，在本文件内放同一个 deny 正则 | 不依赖 CL123 目录里的可执行代码 |
| `run_formal_139.py` → `run_formal_241.py` | HOST、脚本名 `start_241.sh`、文字；`EXPECTED_START_SHA = None` 不变 | 批准前拒绝 |
| `status_139.sh` → `status_241.sh` | 路径改为 241（/home 输出、/mnt/evo 数据），`df` 读 /home 与 /mnt/evo | 只读 |
| `run_formal_status_139.py` → `run_formal_status_241.py` | HOST、脚本名、写死的 SHA `8a52c724…` | 同上 |
| `tests/test_formal_139.py` → `tests/test_formal_241.py` | 照原样改写：假 ssh 读空 stdin 到结束标记、反向对照；三项裁定（及 lineage）缺一项拒绝、不合法值（含 GPU 顺序反、重复、非 241 的卡）拒绝；目标目录已存在、GPU 忙（两张都忙/计算进程/bus 不符）、空间不足（低于下限/减配额后低于下限）、verify 非 40/40、H5 size/mtime 不符都在写入前 STOP；新增 GPU1 忙时落到 GPU0 并部署 GPU0 的 payload；h5_stat_241 缺失/顺序错/大小与 139 不符拒绝；输出路径在 /home 且无 dev/val 段；bash 改用 `Git\usr\bin\bash.exe`（`Git\bin\bash.exe` 启动器会把 /usr/bin 放到假命令前面） | "测试照 CL123 原样改写" |

结果：`..\test_results\formal_241_tests_run3.txt`，21 项 OK。
