# rcharv4tools04 control-upload attempt 1 工程验收报告

结论：`ENGINEERING PASS / ALL OPERATIONAL SWITCHES LOCKED / OCCUPANCY HELD`。

本结论只覆盖获批的单次工具上传，不是科学结论，也不授权后续动作。

## 固定绑定与执行

- 请求 SHA：`8773f9c52df7f7568e8a1bfb83811d8580956d74c72b8f167b44727ef74af436`。
- plan SHA：`f270cce22b38b423342b7a2d3f7df370124df9bbf4eb790dc8ed106b616c32bf`。
- script SHA：`875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`。
- manifest SHA：`56ba84e79a861d4b9b9eb8cb486be9c8b81f75bd6a3f3ca756e30a9879378ad8`。
- runner v3 SHA：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`。
- Claude PASS 回复 SHA：`80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5`。
- approval JSON SHA：`20110c50fdd250f5c657132b61e843bbf7c43bb1ed5bca6cae94b527fc589242`。
- SSH 起止：`2026-11-01T23:02:30.443808+08:00` 至 `2026-11-01T23:02:31.938588+08:00`；墙钟约 `1.50 s`，不早于 23:00，且在批准记录后四分钟内启动。
- runner returncode `0`；无重试、清理或自动重连。

## 门禁样本

首个样本即放行，等待 `0 s`：load1 `13.46 <= 24.0`；MemAvailable `29,294,600 KiB >= 8,388,608 KiB`；I/O PSI some avg60 `2.13 <= 10.0`；full avg60 `1.61 <= 5.0`。四项均 PASS。

## 传输与 FINAL 验收

- SUMMARY schema `skillformer_scaleout_batch_control_summary_v1`，status `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`，SHA `463c6f3cbf311779b17573690ce008fbfe113863f86bb90f70ce40df6d85b292`。
- `stream_complete=true`、`transport_error=null`、stdout `1832 B`、stderr `0 B`；stderr SHA 为标准空文件 SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- stdout 有且仅有 manifest 的 8 条 `FINAL`。每条绝对路径和 SHA 与 manifest 一致；每条均 `mode=400`、`nlink=1`；末行 `TOOL_UPLOAD_COMPLETE files=8`。
- 目标目录为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2`。未读取 DB、地图、数组、GPU、T7 文件或其他主线路径。

## 关闭与判定

runner 返回后先 close 再读证据。close 后 policy SHA `759203749b03de783e0ce9b3402e45a1ba5abf8b000c4d23123d98becb659f70`；全部授权开关为 false，`execution_forbidden=true`。上述工程门槛全部满足，故判 `ENGINEERING PASS`。占用 `first8-v3-t7-coexist-hold` 继续保持，不作释放。
