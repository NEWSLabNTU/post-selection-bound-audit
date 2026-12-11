# CL977 验收计划

生产参数仅用于一个 GPU 0 的 A 族种子 1 替身。只连 241，经派发绑定的 SSH 包装器。远端写入限 `cl449_blindfit/code_v5`、`cl449_blindfit/bindings` 和 `cl977_w1`。冻结包、模板和旧 R1 封存目录不改。真实拟合、真值文件内容、放行文件、访问日志均不进入本次操作。

| 项 | 核对、出处与正例 | 单项负例 |
|---|---|---|
| P1 | `w0_start_w1.sh` 读冻结 `SHA256SUMS_deploy_v5.txt` 逐项核证 48 个文件。`cl449.codefiles.manifest` 的摘要期望值由构造脚本从冻结记录第 6 行取。 | 第一项原字节的内存副本翻转一个位，按同一文件摘要拒绝。 |
| P2 | `verify_w1.py` 对照绑定原字节、替身公开回执与采样脚本从冻结 worker argv 记录的 `t0`。成功、绑定摘要相符、H5 字段 null、发布时刻等于 `t0 + 10800 + k×1800`。 | 回执副本的绑定摘要改一个十六进制位后拒绝。 |
| P3 | 同脚本验证 R1 暂存原字节副本与 R1 公开回执摘要，验证 W1 为成功替身后只读它的 `HANDOFF.bin`。两边全数组逐 dtype、shape 和字节核对。交接物元数据期望只差 `identity.binding_sha256`，由冻结 worker 的封存字段推得。读后将本轮单个文件与目录恢复为 000。 | 在一个数值数组的内存副本中把 `pdiff.n_updates` 加一，再比较必拒绝。 |
| P4 | `sample_w1.py` 选冻结 worker 的 sys.argv，查询真实 GPU UUID 与精确 PID。目标间隔 1.5 秒，汇报最大实际间隔。记录 GPU 0 总量和已用量、worker 的 VmHWM 与 `wchan`，供识别睡眠段。MPS 记进程及 `nvidia-smi pmon`。 | 以不使用 GPU 的采样器自身 PID 跑同一个筛选，期望 `NO_RECORD`。 |
| P5 | `precheck_w2.py` 经冻结生成器 real 模式三次退出 0、逐份核 `realbind.real_binding_ok` 及放行路径和时间参数。 | 第一份副本的 unlock SHA 替换为第二系统的，期望固定身份核验为假。 |
| P6 | 同脚本从规格第 112 行读登记摘要，由解锁文件字段与所指文件的字节摘要双重核证。dev H5 只 `os.stat`；缓存头的 H5 摘要对照冻结 `realbind.H5_SHA256`。 | 登记期望摘要改一个十六进制位，走同一函数并返回拒绝。 |

| 运行或核对文件 | SHA-256 |
|---|---|
| `build_requests.py` | `997f9eb293f71d54d35d9d985e5bc382f039a336d80048736b8228f6462dcf99` |
| `w0_start_w1.sh` | `af3187e349e376db615abe4c0bf071f30250ab03f1433011c218e7be86fb1f1b` |
| `sample_w1.py` | `52d6d3e18dcae7b1988d30cd3472617a2e5a45c484fa072fe4be9f8218762761` |
| `w2.sh` | `ceadc5787b2c863e85b34fb9f760a16ed8a429dc51290ad87f7a21a28da813ad` |
| `precheck_w2.py` | `e2ef951112c2d7bc135d2dd51b246720e9134773b36d17c188b7014cd546dd93` |
| `collect_w1.sh` | `472e95bbfbdae69adf9a96e90c7c9ab5ecbd6f0b05c9cddb8b021176a9ed8ebd` |
| `verify_w1.py` | `8a0315ee20849e43465ba8b1307f8873043bd53c5c6228007840b3c499209d6c` |
