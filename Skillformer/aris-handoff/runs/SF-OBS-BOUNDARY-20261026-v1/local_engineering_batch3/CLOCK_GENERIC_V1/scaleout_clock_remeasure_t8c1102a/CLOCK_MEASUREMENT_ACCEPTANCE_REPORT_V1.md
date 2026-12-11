# T8 共存时钟测量工程验收报告 v1

结论：`FAILED / NO_RETRY / HOLD_RETAINED`。

## 固定绑定

- approval SHA-256：`090af9a9f4e959e1fdf1ddb7769d69830125cd73c6d188652843609ccba5f3c1`
- gate init/open/close audit SHA-256：`553340534da946f532953e5b171f04ca27b976dd0c895337076b99001bb7ca51` / `7126680ac13fd67387b9c5f3490a12526f53df0d904c75a6b8acb233852f3ce5` / `8b0e1569a1b1d67b32fbde362d3bf1d7b39331ff8475236fa42853908118b8eb`
- runner/clock tool/driver/request SHA 均与审批及 policy 固定值一致。
- Claude T8 短根复审为 PASS，回复 SHA-256：`ea75fafb094ad8b24d88c30367d702e303b6ad9121892ae1fbcd5cb7dcfce599`。

## 结果

- `SUMMARY.json` SHA-256：`de5811bc90de3641a7813ebbec612460881f59de1b69485ed7bf272c9b377326`
- summary 状态：`CLOCK_MEASURE_FAILED_NO_RETRY`
- SSH 连接启动次数：1
- returncode：255
- timed_out：false（SSH 自身 ConnectTimeout 返回）
- runner transport error：`Refused: ssh returned 255`
- stdout：0 B，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr：64 B，SHA-256 `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd`
- stderr 完整内容：`ssh: connect to host 10.4.42.243 port 22: Connection timed out\r\n`
- `clock_measurement.json` 未生成，driver formula 未计算。
- 无服务器写入、无重试、无清理、无私钥路径记录。

时钟记录不存在，无法执行真实 `validate_clock_measurement`，也不能生成后续 D0 bundle。按用户规则，本次结果登记为 FAILED；异常状态下 `t8-clock-20261102-evening` hold 保留，等待用户决定，不自动释放。

policy 已在读取证据前关闭。close 后 policy SHA-256 为 `7e24147d847987d2a97826c8ca349eae7939e80a9425d3e4f6f91fb5ab8ff151`，授权开关全 false。
