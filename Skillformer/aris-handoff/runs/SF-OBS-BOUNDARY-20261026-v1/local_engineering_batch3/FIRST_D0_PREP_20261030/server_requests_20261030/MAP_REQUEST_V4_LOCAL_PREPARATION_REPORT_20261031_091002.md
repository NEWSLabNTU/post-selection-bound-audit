# 地图请求 v4 本地准备报告

- 时间：2026-10-31 09:10（北京时间）
- 状态：`PREPARED / NOT AUTHORIZED / NOT EXECUTED / AWAITING CLAUDE REVIEW`
- 依据：复审 081 `BLOCK`，回复 SHA-256 `fdcc8c42b5c67349b232e079aa63c36cc6b406f22aca36c7863fde0106561625`

## 保留且未修改

- 地图请求 JSON：SHA-256 `64167d3b315b2dfc8f022703fef85aefe2abce9724c5289ab9196f3f8fc8c653`
- 被 BLOCK 的旧最终请求：SHA-256 `65ab06732e162126c37e3baa209d8b68a29d7773bb5bf568347482d35ab10c0b`
- runner v3：SHA-256 `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`
- 地图工具 v2：SHA-256 `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`

## 新产物

- `aris-handoff/tools/first_d0_server_request_runner_v4.py`：SHA-256 `bc66ea8c8b1fcfe3262a9d05c657a29d0390b52e4b2b213e0b429a69a5a98d54`
- `map_request_upload_v1.sh`：SHA-256 `1752c228bad90b2a67ceac730a60802590fe5ddc823a7ee1fed228658953c159`
- `map_recheck_execute_v1.sh`：SHA-256 `31e291bba35285daf563a70550ac48650a3b4fcf5a40e1f33c93953749b1f892`
- `FIRST_D0_MAP_RECHECK_EXECUTION_REQUEST_V3.md`：SHA-256 `c1b0254761114c721086d5cd49d1719736f9062f8d61e8d94fa79d23a9042714`
- `FIRST_D0_SERVER_REQUEST_RUNNER_V4_V3_FULL.diff`：SHA-256 `4efa462825a9b72535108c3996fed40c5a43a7b4e2eb82dd8a6629d338567545`

## 机械检查

- v4 只做 AST 语法解析：PASS；没有导入 v4，也没有调用 `map-request-upload` 或 `map-recheck`。
- 两份 shell 文件的本机 WSL `bash -n`：PASS。首次受控调用被 `WSL/E_ACCESSDENIED` 拒绝，未进入解析；随后只提升本机 WSL 权限重做同一 `bash -n`，exit 0。
- 上传脚本内嵌 JSON 与已通过的 2,111 B 原文件逐字节一致：PASS。
- 地图执行脚本不含 `report.json.pending`，工具输出参数为 `"$out/report.json"`：PASS。
- 地图执行脚本包含 `/usr/bin/choom -n 1000 --`：PASS。
- v3、地图工具、地图 JSON 和被 BLOCK 旧请求的 SHA 复核不变：PASS。

## 边界

v4 的两个动作使用不同 policy 开关和不同记录目录；两者都复用 v3 的 `shell=False`、原始 stdin、二进制 stdout/stderr 与直接 returncode。上传与运行必须分别批准。

本轮没有连接服务器，没有上传请求，没有运行地图工具，没有读取真实数据或 mini，没有安装依赖或使用 GPU。未自审；等待 Claude 复审。所有执行开关保持 false。
