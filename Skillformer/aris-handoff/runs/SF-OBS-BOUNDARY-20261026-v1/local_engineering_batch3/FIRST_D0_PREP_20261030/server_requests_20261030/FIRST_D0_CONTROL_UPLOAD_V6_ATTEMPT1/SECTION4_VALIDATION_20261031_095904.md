# 首个 D0 提取控制文件上传：第 4 节验收

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 动作：`extraction-control-upload`（动作一）
- 尝试：1/1；未重试、未清理
- 验收时间：2026-10-31T09:59:04.1366380+08:00
- 结论：**PASS**

## 授权与固定输入

- 执行请求 `FIRST_D0_EXTRACTION_EXECUTION_REQUEST_V2.md`：`296e2e5bb8780cddb67e3c0396da79781483ce95809aa10839ce259f8f8eafe2`
- 执行器 `first_d0_server_request_runner_v6.py`：`51bc68c19b22000b0e44514814585f216a3e63cec9990ddc14ce2af5d82d76a8`
- request JSON：`51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`，4681 B
- control policy：`f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`，2141 B
- 复审 084：PASS；回复 SHA-256 `89f6e6e49823c7333ea4012a713d1ec47890ac154e5ccbf96aff1d27f8cb1a51`。复审者为 Claude Opus 5.5，cross-family；同一会话、非 fresh。
- 地图复查已登记 PASS；远端报告 SHA-256 `bf725af6b60fdee9d4264764fbffd140674ca357b9c6314b154b369e877656f2`。

## 第 4 节逐项验收

1. 固定 argv 只启动一次；外层退出码为 0。唯一记录目录在启动前不存在。
2. 四个步骤均为 `shell=false`、`returncode=0`、`stream_complete=true`、`transport_error=null`；四份 stderr 均为空。
3. prepare 与 finalize 均以原始字节流入 SSH stdin：
   - prepare：1348 B，流 SHA-256 `d2384360d230a1edcfd2e0a877afae268edfd395dbe75accf68d54bc2369a05a`；
   - finalize：4261 B，流 SHA-256 `961a2d38cf1ad23d4a568bac2d79e65f5385503e706fcad364603f7bf8d91d0e`。
4. 两次 SCP 都是固定 argv、`shell=false`，目标仅为同级 `first_d0_extract_v1.partial/` 下的 `request.json` 和 `policy.json`。
5. prepare 四闸：`load1=2.03`、`MemAvailable=46728672 KiB`、I/O PSI `some avg60=0.00`、`full avg60=0.00`，分别满足 `<=24.0`、`>=8388608 KiB`、`<=10.0`、`<=5.0`。
6. finalize 四闸：`load1=1.94`、`MemAvailable=46786380 KiB`、I/O PSI `some avg60=0.00`、`full avg60=0.00`，均满足同一门槛。
7. finalize 的固定脚本在打印成功输出前依次核对：partial 中恰有两个普通、非符号链接、单硬链接文件；大小分别为 4681 B 和 2141 B；SHA 与固定值一致；冻结记录、父日志表和合同 SHA 一致；JSON 绑定、D0 单父日志、四分片、`max_records=248`、`nearest_grid_v3`、S/M 与工具 SHA 均一致。随后先 `chmod 400`，再以 `mv -n` 原子改名，并复核最终目录 mode 700、两文件 mode 400、硬链接数均为 1。该脚本退出 0 且其成功输出位于上述检查之后，因此这些门槛均通过。
8. 远端成功回读：
   - `schema=skillformer_first_d0_extraction_control_upload_v1`
   - `REQUEST_SHA256=51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`
   - `POLICY_SHA256=f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`
   - `CONTROL_DIRECTORY=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1`
9. `SUMMARY.json` 状态为 `TRANSPORT_PASS_REQUIRES_SECTION_VALIDATION`，并记录 `retry_performed=false`、`automatic_cleanup_performed=false`、`private_key_path_recorded=false`。本文件完成独立的第 4 节验收后，才可登记动作一 PASS。
10. 动作二记录目录 `FIRST_D0_EXTRACTION_V6_ATTEMPT1` 不存在；动作二未启动。验收时 policy 中动作一、动作二、服务器连接/写入、真实数据读取和正式提取开关均已关闭，`execution_forbidden=true`。

## 结论

动作一满足执行请求第 4 节全部门槛，可登记 `extraction_control_upload_status=PASS`。本结论不授权动作二，不代表已读取真实数据，也不代表已运行正式提取。
