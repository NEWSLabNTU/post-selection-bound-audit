# 执行交接：只完成白名单解压

本机准备已完成，服务器验收未开始。本文件不是启动记录；本轮不再次尝试 SSH。研究协议、统计门槛、数据边界均不改。

## 1. 已准备好的输入

本目录 `ready_bundle/` 为独立传输包：33 个明确输入文件，加 `portable_input_manifest.json`。manifest SHA256：

`d4759ae21c01b20509fedf25afc431a5fa9db1063210b1d92e65a179edf6e917`

`LOCAL_TRANSFER_LEDGER.json` 保留每个输入的本机来源；服务器 manifest 不含本机绝对路径。包内历史研究 manifest 保持原字节，不据其 source_bindings 在服务器找文件。查看 PACKAGE_VERIFICATION.json 及 ACCEPTANCE_REPORT.md；先核对最终 SHA256SUMS_V1_3.txt。

## 2. 连接恢复后先做什么

在 Windows 用现有 Python 执行本目录 `code/preflight_capture.py --capture --transport windows`。默认仅用现有 `C:\Users\12254\.ssh\id_ed25519`，禁用 agent/密码回退；strict known-host 检查不通过不自动修改信任。WSL 替代入口必须显式选择 --transport wsl，不把两把密钥混称同一把，也不读取私钥内容。

此入口首个远端命令是 nvidia-smi，预检不创建服务器目录。预检失败先读新生成的本机 stdout/stderr/client_record，不能上传包或启动任务，也不能宣称服务器没运行负载。预检成功仍需审阅当前资源，不是自动通行证。

从预检 server_epoch 换算北京时间生成 run_id（YYYYMMDDTHHMMSS+0800_8hex），记录双方时差。审阅磁盘、整机 I/O、任务下载状态；信息陈旧则重新预检。若资源繁忙等待，不因 CPU 任务/GPU 空闲而无条件执行。

## 3. 小型文件落地与运行审核

仅在预检和资源审阅通过后，新建自己任务审计根下 runs/run_id（独占、不覆盖）。逐级不跟链接检查所有权/挂载；只复制 ready_bundle 明确 33 条及 manifest，保留相对路径，逐项核验 SHA/字节。不要递归上传本机整个项目。

另在 run 根存此次 preflight.json、原始 stdout/stderr/client_record 和 authorization_record.json（记录本会话已授权范围与实际规范 SHA，不能捏造新批准）。所有这些是独立运行证据，不改输入包 manifest。记录传输过程、SSH 实际密钥指纹和两端校验。

执行方在现场审阅后生成 runtime_review.json；以下仅为字段模板，**不是已经批准的文件**：

```json
{
  "approved_to_start": false,
  "preflight_sha256": "现场实际preflight.json的SHA256",
  "reviewed_at": "现场实际时间及偏移",
  "basis": "逐项写当前空间、I/O、下载状态与是否存在影响反馈，不得提前预填结论",
  "authorized_resume": false
}
```

真正满足条件才把 approved_to_start 设为 true，再计算该文件 SHA。启动者必须是 thsxw，不提权。不要改生产参数绕过根目录/哈希/优先级/资源门禁。服务器没有现成 Python >=3.10、nice/ionice 或不支持接口时停止报告，不自动装环境。

## 4. 单主流程启动形式

完成前述安全建目录、传输和审核后，令 task_run_id、task_review_sha 分别为现场值。示意命令如下，**不能带占位值直接执行**：

```bash
task_root=/mnt/disk1/thsxw/unitraj_av2_v1
task_run="$task_root/data/extracted/nuplan_v1.1_split_v2_manifest/runs/$task_run_id"
task_bundle_sha=d4759ae21c01b20509fedf25afc431a5fa9db1063210b1d92e65a179edf6e917
cd "$task_run" || exit 1
set -C
nohup nice -n 19 ionice -c3 python3 -I -S -B \
  "$task_run/inputs/code/extraction_runner.py" \
  --run-id "$task_run_id" \
  --bundle-sha256 "$task_bundle_sha" \
  --runtime-review-sha256 "$task_review_sha" \
  > "$task_run/launcher.log" 2>&1 < /dev/null &
task_launcher_pid=$!
printf '%s\n' "$task_launcher_pid" > "$task_run/launcher.pid"
```

`set -C` 防止覆盖旧启动日志/PID 文件；重复运行不能重用 run_id。launcher.pid 不是终止进程的充分凭据，需与核心写出的 pid.json 的 UID/PID/boot/start identity 核对。核心会持锁、检查真实优先级/空间，先做实际挂载发布探针，再读全部源 SHA/中央目录，最后才写白名单成员。

## 5. 监控、停止与交付

仅查看本 run 的 events/result/pid、自己的目标元数据及整机汇总。资源样本在 events.jsonl 的 resource_sample 中；不另寻找不存在的 resource_samples.jsonl。进度不正常先核查实际身份与状态，不能自动重启。不要同时开第二个完整性扫描或解压任务。

若收到他人影响反馈，在该 run 创建独占 STOP_REQUEST 标记请求协作式停机；只在确认本任务 UID/PID/启动身份后才可向本任务发 SIGTERM。绝不 signal 整组未知进程或凭旧 PID 杀进程。内核不可中断 I/O 可能推迟退出；不能用碰他人进程的方法解决。

失败保留正式文件和 part，不清目录、不凑验收数。需要恢复时另做当前预检/审核并获得明确授权，绑定旧 events SHA；原 part 从头重做，不从 ZIP 压缩流中段续传。没有授权不附加 --resume-events。

完成/停止后验证核心是否完整生成报告和 SHA256SUMS；启动失败看 BOOTSTRAP_*，后期报告失败看 report_finalization_failure.json/launcher.log。不能把报告缺失等同于 DB 未写出。

复制已关闭的报告及小型审计证据到本执行目录 result/run_id，按明确清单核对两端 SHA，报告本机 REPORT.md 与 SHA256SUMS 自身 SHA；不复制 DB、不递归吸入 tmp/未知文件。若日志/报告失败不能给出完整证据，明确写不完整，不补造。

最后停止：不读 DB、时间戳、标签，不转换/建缓存/7a/训练/评估，也不因为执行通过就宣称研究统计门禁通过。
