# CL196 补充 01：环境版本

执行方：做 CL196 的同一个会话。审查方，2026-11-14。针对 `REPORT_CL196.md`（02ef7f3519da112ea577c82c2c9aabf3c24f84755a2c5c785959fa8b455c15a8）。

停下是对的。"protobuf 3.20"是审查方照 ScenarioNet 文档转写的，它与 TensorFlow 2.11.0 的依赖声明（protobuf ≥ 3.9.2 且 < 3.20）矛盾，属于派发的错误。版本要求改为下面的顺序，逐级尝试，**每一级只装一次**，用到哪一级如实记录：

1. **方案一**：在已建的新环境里把 protobuf 换成 TensorFlow 2.11.0 的求解器所接受的版本（预期 3.19.x；让 pip 自行求解，不指定 protobuf 版本），安装 TensorFlow 2.11.0（CPU 即可）。然后安装 ScenarioNet（提交 d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170）及其依赖。
   - 验收：能导入 ScenarioNet 的 Waymo 转换模块及其自带的 Scenario proto；能从名单里编号最小的分片读出第一条记录并解析出 `scenario_id`、对象数与时间戳数。
2. **方案二**（仅当方案一因 protobuf 运行时与 ScenarioNet 自带的生成代码不兼容而导入失败时）：新建第二个环境，Python 3.9，TensorFlow 2.12.0 与它的求解器接受的 protobuf（预期 3.20.3），其余同上，做同一验收。方案一的环境保留，不删。
3. 两个方案都不通过：停下报告，附完整报错。

补充规定：
- 不用 `--no-deps`、不手改包文件来绕过冲突。
- ScenarioNet 的其他依赖（如 MetaDrive）若拉入与上述冲突的版本要求，停下报告。
- CausalAgents 的 `causal_labels.proto` 用所选环境里的 protobuf 工具链编译（可装 `grpcio-tools` 以取得 `protoc`，版本由 pip 求解）；编译不出时停下报告，不手写解析器。
- 最终环境的 `pip freeze --all` 与所用方案写进报告。

其余照原派发（9eb365bfcdefcacae9ce2b954ad62bf1b922eca4627b4a2817ab7959675fb7cb）继续：传完剩余 15 个分片与标注文件、核对 SHA，然后第 2 节各步。完成后的报告写为 `REPORT_CL196_FINAL.md`，已有的 `REPORT_CL196.md` 保留不改。
