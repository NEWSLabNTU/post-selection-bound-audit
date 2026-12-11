# CL671 场景库只读摸查停止记录
级别 1 — 误判现状可能选错 MTR 构建主机，恢复时需按派发核实现状。
Action: read-only

## 第 0 步与停止位置

1. 收件摘要与负责人给出的值相符，派发回执末行为 RESULT: PASS。[C01] [C02]
2. 本机检索将 Windows 路径通配符作为 rg 的路径参数，返回系统错误 123。首个错误事件与当时的工具调用均已保存。[C03] v4 纪律 A6 要求遇到工具报错后停下。没有发送 SSH 命令，也没有运行构建。对审查方理由的全面核对尚未完成。

## S1 至 S5 的进度与验收计划状态

| 项 | 已定位的本机证据 | 待核事项与原定验收性质 |
|---|---|---|
| S1 | 历史输出 raw/s11/p2_243.txt 按训练批记录 SRC 读数 [C04] | 20 批逐批根目录和当前目录名待核。逐批比对，改一批目录名须失败。 |
| S2 | 开发集两条历史路径载于补充 13 [C05] [C06] | 241、243 当前目录名待核。改一条目录名须失败。 |
| S3 | 已看到构建环境的包记录，场景转换时使用的版本、提交和时间尚待溯源 | 与转换原文逐字比对，改一字段须失败。 |
| S4 | CL447 终报附表列每批成功尝试的秒数与输出字节，主机为 243 [C07] [C08]。0006 成功尝试的时间只覆盖续做阶段 [C09]。 | 逐批引文比对未执行，改一字段须失败。 |
| S5 | 没有本次 df 原始行 | 各分区读数及行数待核，删一行须失败。 |

停在资料定位阶段。S1 至 S5 验收脚本及计划摘要尚未冻结，正反例均未运行。

## 前提、未读项与命令扫描

第 1 条以前提 C01、C02 为据。第 2 条以前提 C03 与纪律 C10 为据。历史线索的前提文件见表中引用。背景为 CL447 报告、历史配置和包装器源码。工具为 research-core、现行环境说明、提交门源码及本次扫描脚本。停止前的调用逐条底单见 records/stop_20261127/calls_until_stop.txt，包含读取路径与检索表达式。目录匹配器实际遍历的文件未逐一记录。未读项包括场景数据、H5、检查点、受保护数据和所有远端目录。没有本次 SSH 回执。

Codex 扫描截取本会话开始至首次报错的工具调用，对调用文本查找破坏性命令候选。输出原件见 records/stop_20261127/scan_result.txt [C11]。范围不含停止后的本机取证、报告写入和提交门。首次报错事件保存了工具实际返回的内容，其中较长的正常命令输出已由工具截短。

```claims
C01 | sha | T5\cl671_mtr_design_draft_and_scene_survey\DISPATCH_CL671_NUPLAN_SCENE_STORE_SURVEY_r2.md | 853e3f8c3dd1e47075104086c78fc0aceffd4afd251f47b6f4c8653fbe1383f4
C02 | line | T5\cl671_mtr_design_draft_and_scene_survey\CLAIMS_DISPATCH_CL671_NUPLAN_SCENE_STORE_SURVEY_r2.txt | 12 | contains "RESULT: PASS"
C03 | line | T5\cl671_mtr_design_draft_and_scene_survey\records\stop_20261127\first_error_event.jsonl | 1 | contains "os error 123"
C04 | line | T5\cl447_wayformer_train_h5_build\raw\s11\p2_243.txt | 23 | contains "SRC train-s02-batch-0020"
C05 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 121 | contains "/mnt/evo/"
C06 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 122 | contains "/mnt/disk1/"
C07 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 265 | contains "20 批与门样本都在 243"
C08 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 782 | contains "0.h5 bytes"
C09 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 89 | contains "attempt 2 alone"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | line | T5\cl671_mtr_design_draft_and_scene_survey\records\stop_20261127\calls_until_stop.txt | 31 | contains "DESTRUCTIVE COMMAND CANDIDATES []"
```
