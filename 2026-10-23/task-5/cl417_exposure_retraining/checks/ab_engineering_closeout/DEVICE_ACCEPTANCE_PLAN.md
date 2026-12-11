# CL417 影子设备判定离线验收计划

依据派发 SHA `ec7e913c7803bb049d5c4fb015958107356cca72b1efd86db82d22e8d88b3dfa` 第一项，保持候选索引选卡，验证同次运行的真实记录接合。所有记录均为离线合成数据。只运行本地判定，没有观察器现场调用。

| 性质 | 检查器 | 正例 | 单字段反例 |
|---|---|---|---|
| entry 的逻辑 0 与 PCI BDF 对应 | `check_shared_r2.py` | idx 1 的 entry 从候选原事件报告逻辑 0 和同锁 PCI 地址，接受域的等价补零 | 只改 `gpu_bus_checked.bus_id`，重算传输封套，但原生映射须 MISMATCH |
| BDF、物理 UUID 与宿主 PID | 同上 | 同一物理卡行和同一宿主 entry NSpid 匹配锁定 UUID | 只改该进程 NVML 行的 UUID，须 MISMATCH |
| PID 生命周期 | 同上 | 同一启动 tick 与进程身份在 NVML 采样前后匹配 | 只改 entry 的末次 start ticks，须 MISMATCH |
| 回执缺失 | 同上 | 同原 entry 的 run UUID、配置摘要、正式格式的初态、首次前向和 GPU bus 证据齐全 | 移除唯一 `run_events` 记录，须 UNKNOWN |

冻结条目如下，完整锁含本计划、运行前工具和两份修订源码。

- `check_shared_r2.py` `0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32`
- `observe_shared_r2.py` `e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34`
- `shared_common.py` `bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a`
- `test_device_closeout.py` `4eff16dd0ccd92682f0fc5aee55686bc84d25c3191e331e408cc9c491fd5e889`
- `device_cases.json` `4a648135a04be9a437208bc83dbcadca01b3add0b90a6dd985981716874526b9`
- `device_observation_fixture.json` `c8287be02b38aeae1fcd732055b50fd68ad23e846a6bffdc43a05e1aefe9fe0b`
- `make_device_fixtures.py` `34643ebe8ee285c5d2d9075eb54cbeecbfbb48ed2347f0b7cbc08d1f6c2f7fb7`

判定器输出每个观察值与期望值，首次不一致保留原输出。现场 pid view、读权限、首批时点與 120 秒后的观察窗口均留待另案取证。
