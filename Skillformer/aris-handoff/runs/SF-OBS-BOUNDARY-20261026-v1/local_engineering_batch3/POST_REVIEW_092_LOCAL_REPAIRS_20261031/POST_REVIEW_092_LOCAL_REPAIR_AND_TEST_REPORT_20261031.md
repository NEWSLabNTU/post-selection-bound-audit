# 复审 092 后本地修复与合成测试报告

状态：`LOCAL_IMPLEMENTATION_COMPLETE / PENDING_CLAUDE_CROSS_FAMILY_REVIEW / NOT_EXECUTABLE`。

本轮只在本机项目树和本机 WSL 的既有 `sf_server_cu128` 环境工作。工具上传动作一此前已按请求第 3 节验收为 PASS；本轮修复阶段没有连接服务器、没有读取真实或 mini 数据、没有安装、没有使用 GPU、没有执行 stat/地图复查/提取/loader/模型，也没有自审。

## 1. 092 阻断项对应结果

1. **P1-1 地图报告格式：** `formal_scaleout_driver_v2.py` 对 stat v3 保留 canonical 校验；对真实 v4 地图 writer 的 `indent=2` 文件只做完整 SHA 校验后解析。夹具使用真实 writer 格式，并验证其字节不等于 canonical。
2. **P1-2 输出上限：** 新建 `proc_io_supervisor_v5.py`，v4 原样保留。v5 新增必选正整数 `--output-bytes-limit`；物理读盘、rchar、最终计量、进程组清理均未改。v5 写 supervisor receipt v5；新建 `formal_parent_receipt_v3.py` 接收它，工程父级回执结构保持 v2 供 ledger v2 使用。
3. **P1-3 单一完整账本：** batch plan v2 必须 pin 当前 ledger；ledger 父日志集合必须等于冻结角色全集，只允许计划中的 `NOT_STARTED` 条目推进。驱动不再为每批初始化子集账本。
4. **P2-1 真实 worker：** 新建 `formal_scaleout_remote_worker_v1.py`。它在一个 SSH 会话内完成服务器闸、磁盘余量、固定包装链、supervisor v5、stderr 白名单、验收决定和父级回执。首个 D0 的 warning block 已与回读 `stderr.bin` 核实为逐字重复 76 次；任何其他字节失败关闭。
5. **P2-2 本机逐父日志 SSH：** 驱动 v2 只接受绝对路径、basename 为 `ssh`/`ssh.exe` 的 worker argv；`subprocess.Popen(shell=False)`，一次只跑一个父日志。服务器闸在远端 worker 内，本机不读取 `/proc` 冒充服务器。policy 与权威 ledger 留在本机。
6. **P3 有界清理：** worker timeout 后 TERM/KILL 和两次 wait 都有 5 秒上限；最终 wait 仍超时会返回 cleanup failure，驱动写 `FAILED_PRESERVED` 和 batch summary，不让 `TimeoutExpired` 穿透并把 ledger 留在 RUNNING。

## 2. 版本与 SHA-256

旧版本未改：

- `proc_io_supervisor_v4.py`: `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`
- `formal_parent_receipt_v2.py`: `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`
- `formal_scaleout_driver_v1.py`: `b323d88075e2c36ff7ebfade492567013d2c2faa542c5315b1c63ad961a6019c`

新实现：

- `proc_io_supervisor_v5.py`: `5b1ff05f923ebfd75930469d6c534e736e1e2f69f326e4f83409706cb968f5a6`
- `formal_parent_receipt_v3.py`: `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`
- `formal_scaleout_driver_v2.py`: `ecb30567c09dce0fd7b7cf39ed67e06f76505e18bd4e88b6f2576d6b0eba7f27`
- `formal_scaleout_remote_worker_v1.py`: `fa757717607f208e8dcd808169262b5e2e98539ce9a6293aa94fe70b64dec4c9`

测试：

- `test_proc_io_supervisor_v5.py`: `721a9775943eaef3b5457f7850e6110084cdb39b4c94756927a225ded4cc1295`
- `test_proc_io_supervisor_v5_stale_live.py`: `c9136b6d99c1328ddd9cc4138a8ee84b29e4cff1857a664e0bc36775027aaef5`
- `test_formal_parent_pipeline_v3.py`: `cb4f201af193d52de2a1e36cb2a75a3583734a203592f987a9d0e7e321322394`
- `test_formal_scaleout_driver_v2.py`: `00078d73fee9a6feafc9a19bfd90cd594d5933792f2a983fc5d2d81452d8a71f`
- `test_formal_scaleout_remote_worker_v1.py`: `54e9ec51af89f0c3cf954dcd8edff9e3d2dbf272af7f52d16e1b4f06cf1f65cc`

设计 v6：`FULL_EXTRACTION_DESIGN_DRAFT_POST092_V6_20261031.md`，SHA `92449d380700a97871440193aefafbd10d03dd0979917ab831a70d4105d2b44d`。它明确写了首个 D0 用原 attempt 进入完整 D0 ledger 的非重跑路径，但该导入仍需新请求、复审和用户批准。

## 3. 完整 diff

- supervisor v4→v5：`PROC_IO_SUPERVISOR_V4_TO_V5_FINAL_FULL.diff`, SHA `5a488f18fce761193194b1221422afbfc8c9e5ecc40ea232d24f12df8bd57541`
- parent receipt v2→v3：`FORMAL_PARENT_RECEIPT_V2_TO_V3_FULL.diff`, SHA `853f0a24c711b83785a4f139dbba9c3db6f33dd818f138fec36c1e44eadfaa58`
- driver v1→v2：`FORMAL_SCALEOUT_DRIVER_V1_TO_V2_FINAL_FULL.diff`, SHA `bee7eb1835452c4f15c9736932704195d1b097bdb98a0c250390de649e6ca619`
- supervisor 测试 v4→v5：`TEST_PROC_IO_SUPERVISOR_V4_TO_V5_FINAL_FULL.diff`, SHA `2d7b4d08cfc59be614202a184513b77862b753913d689f0f2611cc5d86d2f957`
- parent pipeline 测试 v2→v3：`TEST_FORMAL_PARENT_PIPELINE_V2_TO_V3_FULL.diff`, SHA `cc2fd2f89139dfaf11539e4746910f34dc66b1f60725bbe5f9b0d876acb125d8`

早先生成的非 final diff 原样保留；上面五份是送审基准。

## 4. 合成测试证据

解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，调用参数 `-E -s -B`。最终固定命令记录 `run_post092_synthetic_tests_v4.sh`，SHA `00ea86431563cb36aa889312d966f47e90925609a12cea18a42c5b25910bfda4`。

最终证据目录 `SYNTHETIC_TEST_ATTEMPT6`：39 项、39 通过、0 失败，退出码 0。

- stdout SHA `1fd4402d9bc4d87cbf07086718e9142cbec8e26fe34df46961b4ac6ab522d8db`
- stderr SHA `843818c68cd5372a9d008224a64a3eb7dda0710cc58feb83cd008a1503b51adb`
- exit-code SHA `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`

历史尝试全部保留：

- ATTEMPT1：Windows 沙箱在 WSL 启动层拒绝，测试进程 0；失败记录 SHA `7547ff823ddbde3b2e4bec466844ab58a8494750ef7996a4f8f40c532d13cf2b`。
- ATTEMPT2：30 项中 29 通过；唯一失败是 1-byte 输出夹具与正数 cap 同为 1，没有触发 `>`；此外嵌套引号使 exit-code 文件只有换行，封套退出码证据无效。实现未因此改动。
- ATTEMPT3：修正为 2-byte 触发夹具，30/30 通过。
- ATTEMPT4：加入 receipt v3 后 37 项中 34 通过；3 项错误只因跨版本测试断言了 v3 `Refused`，而 ledger/finalizer 正确抛 v2 `Refused`。
- ATTEMPT5：断言共同 `ValueError` 和原错误文本后 37/37 通过。
- ATTEMPT6：加入逐父日志 output-cap 公式与实际单 `ssh`、`shell=False` 子进程集成测试后，39/39 通过，作为最终证据。

## 5. 未授权与下一门槛

当前所有服务器、真实数据、mini、安装、GPU、正式提取、loader、模型、科学分析、自动重试和自动清理开关均为 false，`execution_forbidden=true`。本轮没有自审。

下一步只能由 Claude 做 cross-family 只读复审，范围是上述新实现、最终 diff、39 项测试证据和设计 v6。复审 PASS 前不得上传 v5/v3/v2/worker、不得生成可执行规模化请求、不得导入首个 D0 ledger、不得运行 full-stat、真实提取或 loader。
