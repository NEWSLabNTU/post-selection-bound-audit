# A4 校准门禁设计 v1

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL_DESIGN_VALIDATED_NOT_EXECUTION_AUTHORIZATION`

本设计不批准校准、训练、GPU、服务器、数据读取或 K 冻结；也不把既有
工程模式变成真实数据许可。生产入口仍是后续逐项审批并重新绑定 SHA 的
`formal_calibration_run_v3.py`（或经复审的新版本）。新增
`formal_a4_calibration_plan_gate_v1.py` 只是一个纯标准库、无 I/O 的计划
验证器，用于在制作真实请求前发现越界。

## 1. 前置条件

1. 角色冻结证据仍有效；A4 只绑定 D0/V0 的 inputs 和 targets manifest
   完整 SHA。A、B 均无通路。
2. K 已由用户依据正式选择产物和复审证据明确冻结；仅有候选输出、门禁
   PASS 或 `actual_K_frozen=false` 不足以进入 A4。
3. codec-1、raw、output_only 三个任务的实际代码、模型、数据、授权、资源
   上限和唯一输出目录在运行前另行绑定；每个服务器动作仍须用户批准。
4. 每项实际代码先经过既有代码复审门禁；本地计划验证通过不替代跨模型
   复审。

## 2. 专用授权边界

- 授权键只能是 `calibration_pilot`，purpose 只能是
  `A4_calibration_only`，并声明 `not_confirmatory=true`；
- `engineering_mode=false`，不能借用工程、正式训练或队列权限；
- 计划中的所有 stage 都保持 `NOT_APPROVED`，计划文件自身不携带执行
  权限；
- 一次仅一个任务、无自动重试、每个任务有显式墙钟和输出上限；失败、
  超时或状态不明均停下，由用户决定。

## 3. 固定任务顺序与参数

1. `codec-1`：D0 训练、V0 选模；seed=1，epochs 为实际请求中明确的
   1--400 整数。
2. `raw`：full q，`raw_waypoint`，seed=1001，lr=3e-4，codec-1。
3. `output_only`：full q，`output_only_frozen_D`，seed=1001，lr=3e-4，
   同一 codec-1。

raw 与 output_only 使用完全相同的显式 provisional updates，至少 20 且
能被 20 整除，以提供 20 次 V0 验证。codec 引用必须是 SHA 绑定的完成
产物，不能由文件名或旧资产存在性推断。

## 4. U 的产出边界

登记规则保持为：在 stage-2 预算上限内，选择 raw 和 output_only 两个
A4 run 在最后 25% updates 上 V0 record-weighted ADE 改善均小于 1% 的
最小 U。门禁只核对该规则、共享 horizon 和 20 次验证安排；它不计算 U、
不自动冻结 U，也不能凭某个任务完成就开放确认性训练。实际曲线验收、预算
上限和用户冻结决定必须另有报告与批准。

## 5. 共享 GPU 规则

每个任务启动前必须同时满足：`nvidia-smi` 中无其他计算进程且显存占用
低于 1,024 MiB。运行中因共用导致的失败如实记录，不静默重试。无总 GPU
小时上限，但每个任务保留时间上限；pilot 后按实测报告全网格天数，再由
用户确认是否启动。GPU 状态读取和任务启动仍是不同的逐项服务器动作。

## 6. 合成验证覆盖与明确缺口

合成测试覆盖专用授权、D0/V0-only、K 必须实际冻结、固定 stage 顺序和
参数、共享 provisional U、无预批准/重试、单任务并发、代码/跨模型复审
与共享 GPU 门槛。测试不导入训练栈、不打开数组、不运行 worker。

尚未完成、因而继续阻断真实 A4 的事项：实际 K 冻结；实际 D0/V0 manifest
与 codec 完成产物绑定；每项具体时间/输出/显存预算；真实请求和生产入口的
跨模型复审；逐项 GPU 状态与执行批准。此设计 PASS 不是科学结论，也不
开放正式训练。
