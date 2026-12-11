# 用户委托推进与审批：原话、范围与 Claude 的决策边界（2026-11-08 凌晨）

## 用户原话（2026-11-08 约 02:15 本地，Claude Code 会话中）

> 接下来就交给你来推进了，VPN已连接，你自己推进吧，不需要我批准。有需要决定的地方你帮我决定和批准。明早起床我在看，你先推进
>
> 另外，你需要复审的话直接调用API就行，无需我批准

## 仍然有效的原始约束（以原文为准，此处只列出处，不转述其含义）

- **底线与流程：** 记忆 `standing-authorization-20261029`，用户原话："一方面我的底线是任何操作不能影响到另一主线的任务、环境、数据集，但是科研线的要求是要依照ARIS来推进"。
- **R1 的长期依据：** 记忆 `gpu-lab-shared-no-queue`，用户 2026-11-06 原话："我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源"。
- **每次服务器动作之前做只读 ps：** 记忆 `verify-other-mainline-ps-before-server`。
- **Codex fix4 复审：** PASS（`CODEX_FIX4_REVIEW_RESPONSE_V1.md`，`aea6b00c…`）；分级原则见 `USER_FIX4_DECISION_VERBATIM_20261108_V1.md`。
- **hold：** `read2-final-20261105-hold` 保持有效，任何动作都不释放它。

## Claude 依委托做出的决定

1. **今晚只做两件事：** upload `a4_stab_bundle_20261108_v1`，以及 raw launch `a4_raw_task_20261108_v1`。
   - raw readback 要等训练结束（预计约 6–7 小时），明早再做；
   - output_only 必须在 raw readback 登记为 COMPLETE 之后才能启动，按链的规则排在明早或之后；
   - 每个动作都保留 ARIS 的门禁：真实的 gate 与 runner、单次、不重试、不清理、不自动重连。
2. **每个动作之前，我自己做一次只读检查：** 一次 SSH，命令只有 `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` 和两条 `nvidia-smi --query-*`。
   - **必须停下、留给用户的情况：** 出现另一主线的 GPU 任务或等待中的任务（T 系列 `occupied_wait` 一类）、它的 launch 或 preflight 工具进程，或者任何无法判断性质的 `unitraj_av2_v1` GPU 相关进程。
   - 只读盘、不用 GPU 的任务（例如 CL98 serve、CL106 repack）不阻挡，这依据记忆中用户 2026-11-06 的原话。
   - 决定不了的情况，一律按保守处理：停下，留给用户。
3. **批准记录中各项 "user_confirmed" 字段的依据，分开写清楚：**
   - **另一主线保持安静（QUIET / GPU_QUIET / RUNNING）：** 依据用户 2026-11-06 的长期保证、本次委托，以及我当场做的只读检查。不声称用户本人在场确认过。
   - **VPN：** 无参数 rasdial 的输出（`require_escalated` 记为 true，方法文件不变）。
   - **K 互斥与 open 条目：** live policy 中没有任何 open 条目，也没有活跃占用；这一点每次动作前重新核对。
   - **本机唤醒：** 执行时本机正在运行（Claude 正在操作）。
   - `user_approval_verbatim` 字段写入用户的委托原话，加上"Claude 依委托批准"的声明，再加上 gate 要求逐字出现的各段范围原文。gate 只检查子串，但字段内容如实，不冒充用户本人逐字写过这些范围。
4. **复审：** upload 与 raw launch 的最终绑定（READY 计划、与草案的逐字段差异、批准文本）合在一个包里，送 OpenAI API gpt-6-astra（xhigh），使用 ARIS Phase 2.5 原文 prompt，只追加一行输出格式要求：第一行写 `VERDICT: PASS/BLOCK`。
   - BLOCK 时修复一次再重审；仍然 BLOCK 就停下，留给用户；
   - 复审意见我先核实，但不改变它的判定。
5. **任何一步失败**（SSH、gate、GPU 不足），都按原样登记，不重试，留给用户明早决定。

## 不做的事

- 不做 readback 与 output_only；
- 不修改合同或预注册；
- 不释放 hold；
- 不碰另一主线的进程、文件或环境；
- 不向 `unitraj_av2_v1` 发送任何信号。
