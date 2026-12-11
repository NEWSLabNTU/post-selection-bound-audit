# Review request: one approval for the ordered first extra attempts (amendment v5.2 + rerun chain design addendum), round 3

> 中文摘要：
> - 第 2 轮设计复审的 2 项阻断，已在设计 v3 中处理（文中以 [R2-n] 标注）：
>   1. 规格不再含依赖回复时间的字段，只写有效期规则（另可写一个固定绝对截止时间）；实际截止时间在每次校验时，由已钉的窗口和实际批准记录算出。
>   2. 新增包装器：探针和时钟的每次 SSH 之前都做同一套批次授权检查，凭据一次性；执行器要求批次成员的探针和时钟都带匹配的凭据；monitor 增加剩余有效期检查；补时序测试。
> - 非阻塞要求也已写入：精确代码清单（含传递依赖）、重建计划时固定字段独立推出、正向走查延伸到 runner（注入 Popen）。
> - 批次批准只在 241 站点配置下有效。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only design review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`.

**Under review:** `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V3.md` (`528a00f05b86439e23002bf3cc85d06bf7f7cc290c0c1956e58a71c83f1380ef`). Each change from v2 is marked [R2-1], [R2-2], [R2-nb-1] to [R2-nb-3] or [R2-scope].

**Inputs.**
- Your round-2 response, archived verbatim: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT2/RESPONSE_TEXT.md` (`ad20e567d76cc8966c1c9311a07542235573225f818cea6d7a18cf1103f9ed01`).
- The v2 design, for the diff: `RERUN_BATCH_APPROVAL_DESIGN_V2.md` (`07e29c407d43469619b30ea49af07f3bdd489117a7df96a91cf1099989fe7b8a`).
- The call sites §3.7 relies on, unchanged:
  - `RERUN_V1/a4_action_runner_v24.py` (`9ec34ac7c844bc3001f782b44435904f18f78c64e8cc6fccced7481625214c40`): `validate_approval` immediately before `transport_once`;
  - `RERUN_V1/monitor_rerun_v1.py` (`aae69251e27357b9608937e133cf105a949838f332fa47cf38beef0192a22680`): `authorize` before the claim and SSH;
  - `RERUN_V1_241/readonly_server_probe_v2.py` (`90ec5ad325af438a7788901b57ca83bd1a6f674c6d5850b69afb21141d613660`);
  - `RERUN_V1_241/clock241_v1.py` (`e3b3fd59d487df16e53ed2df3f8f72e593f0b1a0b1d33e9bcbd4b07e5e29beeb`).
- The other context is unchanged from rounds 1 and 2.

**Implementation status (disclosed; not under review in this round).**
- The v2 implementation in `RERUN_V1/` is being revised to v3:
  - the spec's `validity` field;
  - `batch_call_v1.py` and the executor's evidence check;
  - the monitor's validity reserve;
  - the 241-only rule, the exact inventory and the independent rebuild.
- The tests of §4 are being written.
- All of it will be sent for code review after this design review.
- Nothing has been sent to a server.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
