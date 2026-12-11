# d0b03 首个全量批次：Claude 跨模型证据抽查请求 v1

请做只读、cross-model evidence spot check；不要连接服务器，不要打开任何 `.npy`/数值数组，不要运行 loader，不要改代码、policy、账本或证据。请记录 reviewer 身份、模型家族，以及会话是否 fresh。本请求是首个全量批次的必做抽查，不是科学结论或完整代码复审。

## 固定背景

- 用户批准请求：`../../../POST_20261101_D0B03_RUNTIME_REBUILD_V1/D0B03_FULL_BATCH_EXECUTION_REQUEST_V1.md`，SHA `72b0dba3ef10b13064b4b2834ef2f1126f3c2121c8337def91885f77090c091a`。
- pre-execution Claude PASS：同目录 `D0B03_CLAUDE_LIMITED_REVIEW_RESPONSE_V1.md`，SHA `27b6a3569d99cfcc3c627b39decd9ef4ce6befe4b05d5fc0e0e5d7525a167845`。
- runtime plan / control script / manifest SHA：`206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c` / `6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a` / `fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca`。
- runner/driver/clock/pre-ledger SHA：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03` / `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`。

## 必读本地证据

- `CONTROL_UPLOAD_ACCEPTANCE_REPORT_V1.md`，SHA `d91c7a6cd3029c4808c293510662fe611b15b0af4a961d1de491838264919982`；
- `CONTROL_UPLOAD_EXECUTION_METHOD_V1.md`，SHA `b1eae9e551733ace03b33363f37852803dcc57be9deb3672a07a8e06a28fc284`；
- `CONTROL_UPLOAD_ATTEMPT1/` 的 `SUMMARY.json`、stdout/stderr、outcome/command；
- `BATCH_EXTRACT_ACCEPTANCE_REPORT_V1.md`，SHA `7cea12cba599bf1dd7842d55447b3fe5b182c0e1765cf90aeb27c1210b541e9c`；
- `BATCH_EXTRACT_EXECUTION_METHOD_V1.md`，SHA `39cde32aafda13f505d30747d5d5510d7c8b541042b609516e69c37462c5a97d`；
- `BATCH_EXTRACT_ATTEMPT1/batch_summary.json`，SHA `22a0fcf642402fc7cbbe9718c31529595e7b0118312dc9c57d4fbd2f4371b540`；
- 8 个 `BATCH_EXTRACT_ATTEMPT1/00*_*/` 子目录中的 `worker_argv.json`、`worker.stdout.bin`、空的 `worker.stderr.bin`、`worker_result.json`、`handshake_timing.json`、`limits.json`、`parent_receipt.json`；不要跟随回执中的服务器路径，也不要打开回执列出的数组；
- `LOCAL_ACCEPTANCE_V1/D0B03_FULL_BATCH_ACCEPTANCE_VALIDATION_V1.json`，SHA `91d556cd6de028236fc51b04fad476a1eb562aabda17d2c0f0e2b4c958932572`；
- `LOCAL_ACCEPTANCE_V1/D0B03_FULL_BATCH_ACCEPTANCE_SPEC_V1.json`，SHA `0aaea96420e3f4fd69e6fc125f6ae2c7111b51a516389c2238f8ea7855147afb`；
- `LOCAL_ACCEPTANCE_V1/D0B03_WORKER_CHAIN_CHECK_V1.json`，SHA `b46e20580e042bc6d28db8b52eed07cf0fc6b1f1501dabf836e0dda773fe82ee`；
- `LOCAL_ACCEPTANCE_V1/D0B03_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json`，SHA `94f10aba0fe0be340097a8f0644dac3a03be5f5266e46ec2d9aa99486242b28f`；
- 已复审验收器 `../../POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1/validate_full_batch_acceptance_v3.py`，SHA `b7201c1b93a5fd1e8d95bdce96a6735f3b9b49b616b840f54015e745acbff49b`；
- 机械证据装配器 `prepare_d0b03_acceptance_evidence_v1.py`，SHA `8e618e9991722fa391e505dd0303a642a2037e0d4979b52808d94a91b3f16b4b`。

## 核对问题

1. control-upload 是否真有 24/24 条 FINAL，路径/SHA 与 manifest 完全相同，全部 mode 400/nlink 1、stderr 空、无 retry/cleanup；是否先 close 后读证据并 record-result PASS。
2. batch-extract 是否只运行一次、先 close 后读证据；8 个父日志是否全为工程接受，runner exit 0、无 unclosed parent、无 retry/cleanup；ledger 是否从 revision 8 严格推进到 revision 24，最终 SHA `0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2`。
3. 逐父日志 `worker_argv → worker_request(path,SHA) → extraction_argv` 是否成立，`CUDA_VISIBLE_DEVICES=` 是否恰好一次且为空；worker stderr 是否 0 B。内部提取 stderr 的 `REVIEWED_NONFATAL` 白名单不得冒充空 stderr。
4. 逐父日志 records+exclusions 是否等于由 4 份固定 SHA timeline 重算的网格；物理读、rchar、输出、RSS、GNU wall 是否均在原门槛内；门禁等待样本是否完整保留，尤其父日志 4 的 conservative 等待和父日志 7 首样本 load1=24.02 的 hard fail 后等待。
5. 已复审 validator v3 的 exit 0 / `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY` 是否由输入证据支持。
6. 机械装配器第一次因比较含路径 pin 而在写输出前失败，之后只改为比较 SHA。请核对其最终输出是否可靠；它不是验收逻辑。
7. 派生 ledger plan spec 是否确实只把已复审非执行计划的 batch id 从 `full_d0_batch01_proposed` 改成实际 transport id `d0b03`，其他字段不变；若你认为这项事后机械绑定不可接受，请列为 blocking。
8. policy 当前全锁；batch-extract 应继续保持 `PENDING_EVIDENCE_INTERPRETATION`，直到本次抽查 PASS 后才 record-result。占用窗口仍未释放。

请给出 `PASS` 或 `BLOCK`、blocking/non-blocking 列表及证据位置。若 PASS，请明确这是工程证据抽查，不是科学结论、不授权 loader/下一批/训练，也不决定释放占用。
