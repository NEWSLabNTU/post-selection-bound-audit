# post-review-099 证据动作参数核对（本地、未执行）

## 结论

三个 runner action 与脚本/工具参数接口相符；本核对没有调用 runner、SSH/SCP、DB、地图或服务器。

## 逐项核对

- runner 仅接受 `stat-report-upload`、`map-recheck`、`map-reports-readback` 三个 action；城市不从命令行传入，只从 policy 的 active approval 取得。
- raw stdin 运输复用冻结 v3 的 `run_step`/`ssh_argv`：`subprocess.Popen(..., shell=False)`，脚本字节逐块送 stdin，记录 streamed bytes/SHA/complete。
- map tool v4 的 14 个 request 字段、四类 DB 字段、六类 map 字段和两个 metadata 字段均由四份 canonical 请求精确提供；`samples=50` 和三项阈值一致；输出固定为新建且以 `.json` 结尾的 `report.json`。
- map tool 使用 `python -E -s -B`（不用 `-I`，从而能导入相邻 helper）；supervisor v4 参数逐项为 record、output-root、work-root、S、M、0.1/5/2/2 秒及 `--` 后完整包装链。
- supervisor 的固定读盘公式与四份请求 build audit 一致；map child 的 `timeout -k 5 900`、`choom -n 1000`、`prlimit --as=8589934592 --fsize=50331648` 均是现有参数解析可接受的形式。
- stat upload 的源文件本地 SHA/大小与复审 099 绑定值一致；partial/final 只在本线目录，finalize 回读 SHA、大小、mode 400、nlink 1。
- readback 只形成固定 `.../map_recheck_v4_<city>_attempt<n>/report.json`；城市白名单固定，attempt 为正整数，policy 必须先 pin report SHA。4 MiB 超限不截断、不冒充完整。
- 三动作均执行四项负载预检；没有自动 retry/cleanup 分支。每个未来服务器 action 都要求只对确切 runner 命令申请 `require_escalated`，gate open/close 不提权。

## 暂缓项

driver v4、worker v3、首个 D0 导入、监督器等工具上传、服务器时钟测量和校准都未实现或执行；须等四城地图全部 PASS 后再准备。
