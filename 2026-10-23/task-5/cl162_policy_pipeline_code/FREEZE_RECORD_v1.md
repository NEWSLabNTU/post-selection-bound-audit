# 策略流程代码冻结记录 v1（2026-11-14 01:0x，UTC+08:00）

- 状态：**冻结**。此后真实运行只用下面绑定的代码；任何改动都要先记录原因，另立版本。
- 依据：策略阶段登记 v1.0（3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de）、补充说明 1（1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712）、补充说明 2（6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef）。
- 冻结时点：任何真实 dev 标签连接到这份代码之前。
- 冻结的代码：`FREEZE_RECORD_CANDIDATE.md`（c9f872ed331a7b5aacdc65710438b3425756cbecd0a3e36a43fd8df577b45fa1）第 9 节所列，即 241 `/home/thsxw/cl131/policy_pipeline_v1_0/code_s2/`，部署 tar `55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751`，以及该节的逐文件 SHA 与特征列清单。
- 由代码写定的细节：`FREEZE_RECORD_CANDIDATE.md` 第 1–8 节，原样有效。
- 冻结时定下的取值（补充说明 2）：
  - `--clip none`；
  - `--band-scope listed`；
  - `--band-strata dev`；
  - CL162 报告第 8 节其余各条按执行方的默认实现。
- 测试证据：`REPORT_CL162.md`（5088459b75eb6c1c3f00d4f5b3afbd10c56b6e6d614c12bd45f5a6b8a537d15f）、`REPORT_CL162B.md`（427f0b59c1017f38376b38c5606004e062b8c617afff2b75b48e84e1c058ed47）。
- 真实运行还需要：真实标签到标签表格式的转换器（新写，单独测试后冻结，不改动上面的代码）；连接真实标签的解锁方式；三颗种子的打分完成、Δ 固定。
