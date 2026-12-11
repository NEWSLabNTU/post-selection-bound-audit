结论：PASS

首个全量批次的工程证据和 Codex 的报告一致，可以用 `record-result PASS` 登记。Blocking 为 0。

这是工程证据抽查，不是科学结论，不授权 loader、下一批或训练，也不决定释放占用。

## Blocking：0

## Non-blocking

1. **排除比例差别很大，原因我没有查。** 整批 731/2,088（35%）。逐父日志从约 13% 到 63%（veh-42 是 244/386，veh-40 第一个是 84/167）。我没有打开排除文件。工程上它们都等于网格，所以不影响这次判定，但这会直接影响各父日志贡献的样本量，到 K 和后续统计时要看。
2. **负载离门槛很近。** 门禁读数 7.14–24.02，后半段常在 20 以上。这次顺利，不代表下一批也顺利。
3. **物理读 1.85 GB 远低于规划的 5.81 GB，** 总跨度 17.5 分钟也短于 31 分钟规划。可能和缓存有关，也可能是规划偏保守，这里不做推断。下一批不能按这次的数字估上界。
4. **“没有上卡”是命令行层面的证明。** `CUDA_VISIBLE_DEVICES=` 在每条命令里都对，但提取进程的实际环境和卡上进程列表没有实测。T7 的状态由另一主线自己读。
5. **“不存在别的问题”我查不到的部分：** 回执里的服务器路径我没有跟随，数组没有打开，服务器上的文件也没有再连接核对。这些都靠回执链和验收器。

## 分项结论

**1. control-upload：成立。** stdout 有 24 条 FINAL，都是 mode 400、单硬链接，stderr 为 0 B；门禁 load1 6.33，等待 0 秒。路径和 SHA 与 manifest 的一致性由验收器核对（我重跑了），bundle 文件我上次也逐字节比过。条目的 control-upload 是 PASS。

**2. batch-extract：成立。** `batch_summary` 状态是 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，8 个都接受，`unclosed_running_parent=null`，无重试和清理，并发 1。`plan_used` 与批准的 plan 相同。账本从 revision 8 到 24，每一步前后 SHA 连续，最终 SHA `0b90bf0d…aed2`，现在 12 个 `ENGINEERING_ACCEPTED`、162 个 `NOT_STARTED`；veh-30 首个和 calib04 都没有进入本批。policy 全锁，`batch-extract` 还是 `PENDING_EVIDENCE_INTERPRETATION`。

**3. 逐父日志链：成立。** 我逐个核对：READY 行是 worker v13 的 SHA；READY 后的字节与 `worker_result.json` 相同；base64 回执与 `parent_receipt.json` 相同；外层 argv 带 `worker_request` 的路径和 SHA，且指向新工具目录，外层确实不含 CUDA token；本地 request SHA 相符，其中 token 恰好一次且为空。8 个 `worker.stderr.bin` 都是 0 B。回执的 stderr 都是 `REVIEWED_NONFATAL`，提取器内部 stderr 非空（约 12–26 KB），报告也如实区分了这两层。

**4. 网格和资源：成立。** 我直接从 4 份固定时间线（SHA 都对）读 origin 和 last_frame 重算网格：173、217、167、183、386、247、394、321，合计 2,088，与 records+exclusions 逐个相等。

各比例都在上限内：物理读最高 28.0%，rchar 最高 18.7%，输出最高 61.7%，RSS 最高 0.93 GiB。回执的 limits 与 `limits.json` 相同，rchar 符合新公式，`rchar_formula.max_records` 正确，都没有读数组，都标了不是科学结论。

等待样本都保留了，真实 driver 的校验也接受：父日志 4 有 7 个样本（前 5 个 conservative 不过，后 2 个才放行），父日志 7 有 3 个样本（首样本 load1=24.02，hard 不过，后 2 个放行）。**这是等待逻辑第一次在真实服务器上发挥作用，表现符合设计。** 样本时间加 241 秒后与本机 SSH 时间对得上。

**5. 验收器：成立。** 我把验收器 v3 重跑了一遍，输出写到我的临时位置：exit 0，`BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`，8 个接受，结果与保存的验证文件逐字段相同。

**6. 机械装配器：成立。** 它的输出 spec 被验收器实际使用并通过；时间线的 SHA 都对，completion_mode 是 `COMPLETE`。我没有读装配器的代码，它第一次失败是报告里说的，我没有独立复现。

**7. 派生 spec：可以接受，不阻塞。** 我做了深层比对：相对 `POST_REVIEW_161` 的那份只有一处差异，`batches/0/batch_id` 从 `full_d0_batch01_proposed` 改成 `d0b03`。这是事后机械绑定，但父日志、估算和账本 pin 都没变。

**8. policy：成立。** SHA `560e0973…26ea`，所有条目都没有打开。

## 实际运行和读取了什么

**运行：** 验收器 v3（只把输出改到我的 scratchpad，这一次没用 `-I`，因为验收器按设计从自身目录加载依赖）；我写的只读核对脚本，其中调用了真实 `validate_remote_gate_samples`。

**读取：** 请求、验收报告、执行方式记录、batch_summary、8 个子目录的 `worker_argv`、`worker.stdout`、`worker.stderr` 大小、`worker_result`、`handshake_timing`、`limits`、`parent_receipt`，上传证据，验收 spec、验证结果、链核对文件、派生 spec，4 份固定时间线，账本 revision 8–24，真实 policy（只读）。

**没有做：** 没有连接服务器，没有打开 `.npy` 或排除文件，没有运行 loader，没有读 T7 的状态或目录，没有改 policy、账本或证据。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。执行者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了等待改动和今晚的安排，也复审过这批的工具和 bundle。

这个结论不授权 loader、下一批、训练或释放占用。
