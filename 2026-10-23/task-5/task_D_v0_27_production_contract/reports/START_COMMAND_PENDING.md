# 准确启动入口——仅待批，不执行

部署清单：outputs_final/DEPLOYMENT_INVENTORY.json。deployment_required=true 的文件写入全新包目录；false 的既有服务/配置/首批文件只验证 hash，不覆盖。先确认新目标不存在，逐文件传输与完整 SHA 核验。此步骤本轮未执行。

实际运行包：`/mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27`。
运行输出根：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27`，必须不存在。

下列是批准后实际 CLI 的完整参数。`PRODUCTION_APPROVAL.json` 尚不存在；只能在用户批准本计划后由 D 新建，字段严格沿 pending false 模板且仅 approved 改 true，另记其完整哈希。不是把本轮测试批准拿来执行。命令在服务器本任务自己新开的 SSH 中运行；本文件没有执行命令。

```sh
set -eu
approval_file=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27/config/PRODUCTION_APPROVAL.json
approval_sha256=$(sha256sum "$approval_file" | cut -d ' ' -f 1)
env CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
  /usr/bin/python3 -B /mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27/D/production_cli.py run \
  --plan /mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json \
  --plan-sha256 29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47 \
  --approval "$approval_file" --approval-sha256 "$approval_sha256"
```

如获准后台运行，外层只把上述原样 argv 交给本任务新开的 nohup/等效 detached launcher，保存 stdout/stderr、PID/start-ticks、退出码；验证 PPID/SID/noTTY/stdin/日志推进后才确认可断连。外层启动证据与小部署包使用既有 fixed-overhead 包络，运行中 D 证据逐文件 RPC 计费；不能再为整个批次加一笔长期 ACTIVE 预占。本轮没有创建这个后台进程，也没有模拟其启动证据。

只读 `validate` 子命令可校验已经部署的文件，但不会授予运行权；它也不能代替真正 run 时的 live preflight。启动失败或任何运行失败都停止，不重试、不续接另一命令。
