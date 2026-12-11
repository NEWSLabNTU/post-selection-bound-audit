# Claude 复审：A4 output_only 部署包 V1

- 审查对象：`OUTPUT_ONLY_DEPLOYMENT_DELIVERY_REQUEST_V1.md`（`68d15c3d…`）、manifest（`ed5de026…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

VERDICT: PASS

## 已复核

1. **文件完整性。** manifest 中带路径的 53 个 pin 全部一致。真实 policy 为 `9d940541…`（raw 启动后的状态），真实预注册为 `b321a1e4…`。
2. **与 raw 包的逐文件差异。** 我独立计算了 39 个文件的 SHA：36 个与 raw bundle 逐字节相同，3 个被替换，没有其他差异。
   - **supervisor v8：** 只改了 import、`stage == "output_only"` 的绑定，以及 stage v11 的调用。
   - **artifacts：** head 必须为 `output_only_frozen_D`，且与 spec 一致；曲线检查和清零日志检查沿用原版。
   - **stage v11：** 只接受 `output_only`；要求 `not_confirmatory=true`、`diagnostic_observation=false`，head 为 frozen D；去掉了 codec-1 分支，始终要求 native phase 和前驱；仍执行 `check_codec`（与 raw 相同的 codec-1 checkpoint、provenance、completion，且对应旧预注册）。
3. **冻结的 D。** 交付里引用的三处代码（boundary v9 的加载与冻结、SceneModel 让 codec 保持 eval、trainer v4 只把可训练参数交给优化器）都在 raw 包中复审过，本次字节未变。
4. **复用条件 4。** 记录中写明两项：一是 A4 两个臂都是 `not_confirmatory`，属于 `calibration_pilot`；二是"正式网格开跑前，要核实这两个 A4 运行被排除在网格之外，并把实际成本记为校准成本"。这与我在 codec-1 验收时留下的待办一致。A4 范围内的部分已满足，网格部分留到网格开跑前核对。
5. **串行前置条件。** upload 要求 raw 已有认证终态的 readback，且 raw occupancy 已释放；launch 还要求同一 native phase 的 raw 为 `COMPLETE`。在本机复跑时，用真实 policy 快照（raw 仍 occupied）做 upload 被拒；用合成的 raw 失败做 launch 也被拒。
6. **本地复跑。** 用本机 Python 3.9.13 加 `-I -B` 运行 `test_output_only_deployment_v1.py`，结果 `PASS_LOCAL_ONLY`：
   - 真实 stage v11 preflight 通过；raw stage 和错误的 codec 都被拒；
   - 共注入 4 次 Popen，真实 SSH 连接 0 次；
   - 错误 head 的 readback 被拒；
   - 真实 policy 和预注册前后均不变。

## Non-blocking

- **N21　readback 时长。** output_only 的 readback 草案仍是 120 s。它的产物规模与 raw 相当，定稿时应同样按 N18 改为 300 s，作为允许的限额变更单独列出。
- **N22　前置依赖。** 只有 raw 为 `COMPLETE`，output_only 才能 launch。如果 raw 本次因元素级 NaN 或 inf 而失败，output_only 也会随之被阻塞，届时须交用户决定下一步。这是预期中的串行行为。
