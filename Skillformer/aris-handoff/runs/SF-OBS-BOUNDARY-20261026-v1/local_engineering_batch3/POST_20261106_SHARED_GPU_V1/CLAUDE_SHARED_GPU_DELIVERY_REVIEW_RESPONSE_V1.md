VERDICT: PASS（共卡执行链本地交付，0 blocking）

本 PASS 不授权任何服务器动作。上传 `a4_codec1_bundle_20261106_v4` 和启动 `a4_codec1_task_20261106_v2` 都需要用户逐项批准。

## 核对

1. **manifest。** 109 处 pin 全部校验通过。真实 policy 当前为 `4443ae0b…`，只改了 `lab_resources.startup_idle_gate` 一项，有快照 `6e76924…`，这是 Codex 做的机械校验。预注册 `d9d617a7…` 未变。
2. **B1：调用链与 cap，我逐个读了 diff 原件。**
   - 调用链：stage v5 → calibration_run v4（从 run v5 导入 `training_worker`）→ boundary v5 的 `TRAINING_FILES`（boundary v5 + run v5）。REVIEWED 闭包也已改为这一组文件。
   - cap 在以下几处逐一核对：
     - plan gate v3 的 stage limits；
     - common v3 要求 phase plan stage limits、request limits、投影授权 limits 三者等于同一个 expected_limits，codec-1 必须为 4096；
     - boundary v5 要求 cuda 任务的 limits 字段集合恰好是 {seconds, output_bytes, gpu_memory_cap_mib}，并且原有的 `limits == auth.limits` 比较继续保留；
     - stage v5 用 request 中的 cap 做启动检查，worker 再核对 startup 观测值的 cap。
   - worker 做 post_load 检查，通过之后才调用 `torch.cuda.init()` 和 `set_per_process_memory_fraction(cap/total, 0)`，然后才在 device 上分配。
3. **B2：观测与终态。**
   - 观测值 schema 固定。查询超时、失败或格式异常时返回 null，并附带 reason，不会写成 0。进程只计数。
   - 检查结果是 INSUFFICIENT 或 UNKNOWN 时会抛出异常。startup 和 post_load 两次检查都用独占方式写文件。
   - stage 根据 `post_load.json` 区分两种情况：GPU 拒绝返回 exit 3，训练失败（包括 OOM）返回 exit 2。成功时回传两个观测文件的 SHA，provenance 里包含两次观测、cap 和峰值。
   - R1 检查使用 `approval[GPU_QUIET] is False`。
4. **复跑结果。**
   - Windows 跑 `test_shared_gpu_gate_runner_v1.py`，exit 0。v5 preflight PASS；cap 缺失、浮点、授权不一致、plan 不一致这 4 种情况全部被拒；R1 取 true、缺失、null、"false"、0 这 5 种值全部被拒；upload 和 task 各只触达 1 次 SSH Popen；policy 前后不变。
   - WSL 跑 `test_shared_gpu_spawn_and_envelope_v1.py`，exit 0，共 9 类场景：
     - 刚好等于阈值（6144 MiB，此时已有 2 个合成进程）：PASS；
     - startup 时显存不足、结果未知、查询失败、出现多卡，以及 post_load 时显存不足，都返回 exit 3，并且保留了观测；
     - OOM 返回 exit 2，startup 和 post_load 两份观测都保留，且两份都是 PASS；
     - 查询超时：按设计处理；
     - cap 的 9 种负例全部被拒。
5. **草案。**
   - G1 phase plan 使用 v3 schema：四个 SHA、K FROZEN、U 19,200、stage 限额 28,800 s / 16 MiB / cap 4096、`shared_capacity_v1` / 2048。
   - request 已改为 run v5、boundary v5、calibration v4，数据 SHA 正确。
   - spec 和两份 plan 中，bundle 只引用 `_v4`；旧条目名只出现在字段 diff 文件里。

## Non-blocking

1. run v5 在 `load_d0_v0` 中多加了 `device="cpu"`。这一处超出了“其余逐字节相同”的承诺，但语义不变（as_tensor 默认就是 cpu），也写进了 diff。
2. `torch.cuda.init()` 会先建立 CUDA context，这部分显存不受 fraction 限制。2048 MiB 的余量已经把它算进去了。
3. 峰值显存是合成值。实际峰值以本次实测为准，到第二阶段再用它来定 native 的 cap。

## 批准时允许的最终改动（只有这些）

- upload plan：只改 `status`。
- spec：`status` 从 DRAFT 改为 READY，`per_task_user_execution_authorized` 改为 true，并加上任务专用的 policy 投影 pin。
- task plan：只改 `status`。

字段级 diff 一旦出现上述以外的改动，就停止。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件并复跑测试，没有连接服务器。
