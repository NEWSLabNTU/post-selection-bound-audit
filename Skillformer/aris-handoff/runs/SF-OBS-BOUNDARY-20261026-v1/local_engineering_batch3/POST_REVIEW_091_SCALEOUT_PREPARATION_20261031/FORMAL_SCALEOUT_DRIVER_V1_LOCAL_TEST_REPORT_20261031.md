# 规模化逐父日志驱动 v1：本地实现与合成测试报告

状态：本地实现和合成测试完成，**未自审，等待 Claude cross-family 复审**。本报告不是提取授权。

## 1. 文件

- 实现：`aris-handoff/tools/formal_scaleout_driver_v1.py`
  - SHA-256：`b323d88075e2c36ff7ebfade492567013d2c2faa542c5315b1c63ad961a6019c`
- 合成测试：`aris-handoff/tools/test_formal_scaleout_driver_v1.py`
  - SHA-256：`fcc8e38ef756fc98ad439f8dc9ed1e6ffa6a2d4f18fbf584a16e039d31003962`
- 复用账本：`aris-handoff/tools/formal_extraction_ledger_v2.py`
  - SHA-256：`e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`
- 测试命令记录：`FORMAL_SCALEOUT_DRIVER_V1_SYNTHETIC_TEST_COMMAND.sh`
  - SHA-256：`25dfd5f943ce2f3ddc8bafb02ecc6bca28b0dc4ce1d7c08fbc6ee18081246f93`

## 2. 实现边界

驱动只接受 D0、V0 或 A 的单角色 canonical 计划。启动任何输出或 worker 前，它会：

1. 核对计划、parents.csv、全量 stat report、各城市 D0 map gate 和 policy 的完整 SHA；
2. 对每个计划父日志核对其确实属于计划角色，并匹配冻结表的 archive、city、分片数和 stat 的 S_i；
3. 要求对应城市已有 `aligned_by_precommitted_rule=true` 的 D0 地图报告，并由 full stat 的 location/version/M_i 交叉绑定；
4. 要求当前 policy 明确绑定 plan、driver、ledger v2 和 role，同时真实读取/正式提取开关为 true；B、mini、安装、GPU、loader、模型、科学分析、自动重试和自动清理必须保持 false。

每批严格一次一个父日志。逐父日志限额按设计 v5 计算：

- `max_records = grid_points + max(8, ceil(5% × grid_points))`；
- `fsize = ceil_MiB(1 MiB + 153600 × max_records)`；
- `output_cap = ceil_MiB(2 MiB + 1.25 × max_records × per_record_bytes)`；D0/V0 每条 171,208 B，A 每条 170,232 B；
- `read_bytes = S_i + M_i + 2 GiB`；
- `rchar = 4 × (S_i + M_i) + 512 MiB`。

每次启动前核对剩余所有父日志的 output cap 加 8 GiB 磁盘预留。资源闸为 load1≤24、MemAvailable≥8 GiB、I/O PSI some≤10/full≤5；此外 PSI some≤2/full≤1 必须连续两次、间隔30秒，且上个父日志结束后至少60秒才可继续。等待最多1,800秒。父日志单次 timeout 1,080秒。`next_mainline_action - 2,880秒` 与计划 deadline 取较早者为截止线，达到后不再启动新父日志。

worker 用直接 argv、`shell=False`、独立进程组；stdout/stderr 直接落盘。计划要求绝对解释器路径，明确拒绝 `-I`，并要求四个唯一占位符。开始后写账本 v2 的 `RUNNING`；成功回执经账本再次校验身份和 control SHA 才转为 `ENGINEERING_ACCEPTED`；任一失败转为 `FAILED_PRESERVED` 并立刻停批，后续父日志保持 `NOT_STARTED`。没有自动重试或清理路径。每个 worker 启动前再次读取同一 SHA-pinned policy；运行中 policy 变化会在下一父日志前停止。

## 3. 唯一合成测试运行

证据目录：`FORMAL_SCALEOUT_DRIVER_V1_SYNTHETIC_TEST_ATTEMPT1`。

- 解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`；
- 实现/版本：CPython 3.9.25；
- 命令：`python -E -s -B -m unittest -v test_formal_scaleout_driver_v1.py`；
- exit code：0，exit 文件 SHA `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`；
- unittest：10/10 PASS，0 skip，0.172 s；完整 stderr SHA `d12a094586e7d88304dc042596d2c51cbb134345c12bb7d0fb6f8ab515db2639`；stdout 为空，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。

覆盖项：

- 精确的 max_records、fsize、output cap、physical read 和 rchar 公式；
- 错角色父日志在创建输出或调用 worker 前拒绝；
- 每父日志两次保守 PSI 采样、父日志间冷却、按序单进程执行；
- hard gate 失败不启动 worker；
- 8 GiB 预留加剩余 output caps 不足时停批；
- 首个 worker 非零退出后立即停批、保留失败、下一父日志保持未启动；
- 截止线已到时不启动任何父日志；
- policy 初始关闭时拒绝，首个父日志后 policy 字节改变时不启动第二个；
- 账本 v2 成功链为两个父日志共4次转换；
- 真实 `subprocess.Popen(shell=False)` 路径、stdout/stderr 落盘和成功回执链。

测试只创建临时合成 CSV/JSON/SQLite-free fixtures 和合成 worker；没有连接服务器，没有读取真实或 mini 数据，没有安装、GPU、loader、模型或科学分析。

## 4. 当前限制

- 尚未由 Claude 复审；不得据此启动真实批次。
- 驱动只负责调度和把逐父日志限额传给后续已审 worker 包装；正式 worker argv、逐角色计划、服务器控制文件及每批执行请求尚未生成。
- full stat 和四城市地图门禁尚未完成；在它们 PASS 前不能形成真实批计划。
- 本轮没有修改或消费首个 D0 已验收运行目录。
