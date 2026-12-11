# 诊断 raw 脱离式单次启动批准文本草案 V2

状态为 DRAFT，待 Claude 复审和用户另行批准。条目 `a4_raw_diag_task_20261106_v1` ATTEMPT1。launch plan SHA-256 `7be6c9825ac0deb9341bfdfa19bee923b7921fe2681349b0376d5010203d3a61`。

## 未满足的前置条件

- 旧 raw 另批回读确认终态并 reconcile，解除该任务占用。
- `a4_raw_diag_bundle_20261106_v1` 的上传按 `DIAGNOSTIC_BUNDLE_PREREQUISITE_V2.json` 精确验收并登记 PASS。D0/V0 角色 PASS 和既有 codec-1 产物继续按原 pin 验收。

## 待签发的单次批准

我批准 gate v10 和 runner v10 对该诊断 raw 启动一次，`diagnostic_observation=true`。读取范围沿用 V1，只写新任务根目录。共卡 cap 7168 MiB，启动需 9216 MiB 空闲显存，忙则按原规则停止。限额 36000 s、44 MiB 训练产物和 60 MiB 任务结果。诊断结果不参与 U，也不解锁 output_only。后续 readback 单独批准。

监督与 watchdog 在本账号内识别进程。environ 可读时使用精确 marker。environ 不可读且已核实属于其他 session 时只登记 pid、comm、ppid、starttime。发信号仅针对精确命中且复核身份的候选，并明确批准以下检查范围。

`read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1`

签发时绑定最终计划、spec、任务投影、本文、Claude PASS、用户原文、VPN 和时钟，填当前截止、静默、共存和唤醒。只准一次 SSH，返回后先 close 再登记。保留占用直至独立回读认证终态。无自动重试、重连或清理，`read2-final-20261105-hold` 保持有效。
