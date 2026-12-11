# 执行任务 CL v0.72：串行驱动启动——第 7–20 批 → dev → 第 2–5 批 → 第 1 批

你是 CL v0.63/v0.66 的执行会话，续用。第 6 批 r2 已 COMMITTED（token c8f9bda2…，验证器 v2 PASS，41,600 条与留存产物逐位相等），审查方据此放行串行驱动。

**本提示授权**：(1) 一次只读预检并填配置；(2) 换绑 v2 代码并重跑本地测试；(3) 部署并以脱离 SSH 的方式启动 `serial_driver.py` 一次；(4) 只读轮询与最终取回。**不授权**：重试、跳批、续跑（续跑需另批）、改任何已提交产物、关闭旧 1 GiB HELD、删除留存产物、训练。安全约束沿用 v0.51 第 0 节；隔离账本只用 `immutable=1`；停止规则不变。

## 1. 换绑 v2 代码（本地）
- 验证器 `verify_full_h5.py` v2（SHA cb95728f…）、`supervisor.py` v2（4c741ed7…），来源 `cl61_h5_contract\stage1r2\code\`。串行驱动对训练批与 dev 都用 v2 判据：kalman_difficulty 允许 <f8/<i8、shape (3,)，其余键严格；回执记录 int 形式条数与清单；worker ru_maxrss 进回执。
- r2 驱动中"与留存产物逐条比较"不适用于新批次，不启用。
- 驱动代码只允许为接入 v2 回执字段做最小改动；改了就升版本、重跑 CL63/v0.66 全部测试，新 SHA 写进配置与报告。
- 配置模板 `SERIAL_CONFIG_TEMPLATE_1_5.json` 的 `code_sha256` 全部更新；其他参数不变：每批预占按 §3 公式，FSIZE = 预占，文件数 ≤ 16，MemoryMax 12 GiB（r2 实测 worker ru_maxrss 1.43 GB，不改参数），swap 0，tmpfs 2 GiB，每次外壳 6 h。

## 2. 只读预检并填配置（一次 SSH）
- 18 个样本 `file_list.pkl` 的 SHA（第 7–20 批 14 个、第 2–5 批 4 个），用 `finalize_config.py` 填入；任一文件不存在 → 停下报告。
- 各批 recording 提交 token 与索引 token 在生产账本中为 COMMITTED（第 1 批为单笔 scenes 预占 3d00322a…）；dev 允许名单 2,915 个文件存在且 SHA 与 `DEV_ALLOWLIST.json` 一致（只核存在与 SHA，不再读内容）。
- 生产账本非终态记录应只有旧 HELD 973eb53b…；CL62 的 CLOSED_RESIDUAL 与 r2 的 COMMITTED 原样。
- 新鲜 free、隔离账本未结合计（`immutable=1`）、未来义务（序列中靠后的全部批次 + dev 估计）→ 四闸干跑，数字写进报告。
- 产物目录 `P/data/h5/train-s02-batch-00NN-autobot-full`（N=7..20, 2..5, 1）与 `dev-v1-autobot-full`、代码目录 `P/code/task_CL72_h5_serial/`、控制目录 `P/runtime/task_CL72_h5_serial/` 均须不存在。

## 3. 启动
- 部署代码（排除 `__pycache__`/`.pyc`，逐文件核 SHA）；部署失败即停，不续部署。
- 启动驱动：`start_new_session=True`，stdin `/dev/null`，日志在控制目录；确认 PPID=1、自成会话后断开。记录 `loginctl show-user`。
- 驱动行为按 v0.63/v0.66：每批四闸 → token 核 → 预占一次 → authorize 一次 → WRITE → 退出证明 → provenance 与期望集合核验 → checker → VERIFY（v2）→ 两次快照 → commit → `progress.jsonl` 追加一行；任一判据不满足 → hold → close_held → 整个驱动停止。dev 周期按已批准语义（期望 = 每锚点 ego；缺失 ego 经第三个只读外壳独立调用冻结 trajectory_filter 确认才放行；非 ego 只计数）。

## 4. 观察与报告
- 只读轮询每 30 分钟一次，读 `progress.jsonl` 与驱动状态；每完成一批向用户报一行（批次、状态、H5 字节、目标数、WRITE/VERIFY 墙钟、int 形式条数）。
- 驱动停止（正常结束或某批失败）后做一次只读取回。
- 交付 `cl63_serial_driver\launch_v0_72\`：`SERIAL_RUN_REPORT.md`（中文：预检数字、每批一行的表、dev 的 ego 缺失清单与 FILTER_CONFIRMED 计数、失败批次的判据原文、留下的服务器文件）、`HANDOFF.json`、`evidence\`。结论只写观测事实。

## 5. 预期时间（不是承诺）
r2 实测 WRITE 5,754 s（盘有他人占用）对首跑 2,335 s；每批按 1–3 h 计，20 个周期约 1–2 天。
