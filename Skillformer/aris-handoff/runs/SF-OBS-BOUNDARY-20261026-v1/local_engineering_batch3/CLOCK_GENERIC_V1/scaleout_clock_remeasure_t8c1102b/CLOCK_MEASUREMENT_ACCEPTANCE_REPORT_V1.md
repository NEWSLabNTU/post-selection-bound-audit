# T8 共存时钟测量工程验收报告 v1

结论：`PASS / NO_RETRY / HOLD_AUTO_RELEASED`。

- `SUMMARY.json` SHA-256：`45f58bde73f9efe92924f991e542691e4eb4ec20868b72e17e20758ebd02cd1f`
- `clock_measurement.json` SHA-256：`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`
- summary 状态：`CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`
- SSH returncode：0；stdout 21 B；stderr 0 B；retry=false；server_write=false。
- 偏移：`-242 s`
- round trip：`1.0929999999934807 s`
- driver 公式：`-242 - ceil(1.0929999999934807) - 30 = -274 >= -300`，PASS。
- 使用固定 SHA 的真实 `formal_scaleout_driver_v13.validate_clock_measurement` 验收 exit 0，返回内容与时钟记录逐项一致。
- 测量年龄处于 24 小时有效期内。

固定 request、runner、clock tool、driver、T8 用户决定和另一主线回复绑定均通过。没有服务器写入、数据读取、GPU 使用、重试、清理或自动重连。

policy 在读取证据前已 close；close 后 SHA-256 为 `7012d1b8c296ba565eba0f0dc3f5005a85facfdc38cd70d5ea6716852ec66131`，授权开关全 false。证据核对无误，按用户决定本次 hold 自动释放。
