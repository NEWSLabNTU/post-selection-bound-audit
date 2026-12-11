# 首个 D0 确切提取请求 v1：本地准备报告

时间：2026-10-31（Asia/Shanghai）  
状态：`LOCAL_PREPARATION_COMPLETE / ALL_SERVER_ACTIONS_LOCKED / CLAUDE_REVIEW_REQUIRED`

## 结果

已生成一个仅在“地图复查结果独立验收 PASS”后才可提交批准的首个 D0 提取包。控制上传与真实提取分为两个动作；两者都由 runner 的 policy 门禁要求地图 PASS，且必须分别批准。没有连接服务器、读取真实数据或 mini、安装、运行 GPU、上传控制文件或启动提取。

固定实值及限额：

- `S=765145088 B`；`M=523767808 B`；
- `read_bytes<=3436396544 B`；`rchar<=5692522496 B`；
- 可见数据输出 `<=67108864 B`；单文件 `<=50331648 B`；每进程地址空间 `<=8589934592 B`；
- request `max_seconds=840`、单父日志 `780`、受监督 timeout `900`、远端 shell `1020`、本机 runner `1080` 秒；
- 正常结束后 120 秒内不得启动下一次 preflight；断线时从本机启动起先等满 1080 秒，再等 120 秒。

## 产物与 SHA-256

| 产物 | SHA-256 |
|---|---|
| `FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json` | `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79` |
| `FIRST_D0_EXTRACTION_CONTROL_POLICY_V1_20261031.json` | `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223` |
| `first_d0_extraction_controls_prepare_v1.sh` | `d2384360d230a1edcfd2e0a877afae268edfd395dbe75accf68d54bc2369a05a` |
| `first_d0_extraction_controls_finalize_v1.sh` | `961a2d38cf1ad23d4a568bac2d79e65f5385503e706fcad364603f7bf8d91d0e` |
| `first_d0_extract_execute_v1.sh` | `1f69128abdc2f22c50d24409791a51cd0f76e6dda1bae34ca4a4ce20369ff1a1` |
| `aris-handoff/tools/first_d0_server_request_runner_v5.py` | `761f63a764bc80955fb7208ca8451160581d6ff22dc4c357e2e8c89563566656` |
| `FIRST_D0_SERVER_REQUEST_RUNNER_V5_V4_FULL.diff` | `1d48805bf016853d06c37387ef93d1d344f98ad2b3589c7ff90b5c48cdde83c7` |
| `FIRST_D0_EXTRACTION_PARAMETER_AUDIT_V1_20261031.md` | `3ddc8688b3c4550cf0906e077650583616afa8606ddead929ce29a25bfbe7095` |
| `FIRST_D0_EXTRACTION_EXECUTION_REQUEST_V1.md` | `ba9a6547bccc0a322fcf74f24e169cff55545a48701ac6d343eff39b351c1d92` |

## 只做的本地检查

- Windows CPython 3.9.13 `ast.parse`：runner v5 PASS；未 import 或调用 runner 动作。
- PowerShell `ConvertFrom-Json`：request、候选 control policy、当前 execution policy PASS。
- request/policy 绑定、四分片 size 求和、M、读盘公式、完整包装顺序、命令行输出参数不含 `.pending`：PASS。
- 三个 shell 文件：纯 ASCII、纯 LF、末尾 LF：PASS。
- 本机 WSL `bash -n`：三文件分别 PASS；第一次受沙箱限制返回 `WSL/E_ACCESSDENIED`，没有解析或执行脚本，随后仅获准在本机 WSL 做 `bash -n`。
- SHA：逐文件以本机字节重新计算；与本报告和执行请求一致。

没有运行 shell 脚本；`bash -n` 不执行脚本内容。没有对候选做自审；下一步是 Claude 对 runner v5 diff、三个脚本、两个控制 JSON、参数核对和执行请求做复审。

## 仍然阻断

1. 地图 request 上传动作尚未批准；地图复查尚未运行，因此地图结果不是 PASS。
2. 本提取包尚未获得 Claude PASS。
3. 两个未来服务器动作均未获得用户单独批准；`execution_policy.json` 的 runner、control upload、真实读取和 formal extraction 开关均为 false。

