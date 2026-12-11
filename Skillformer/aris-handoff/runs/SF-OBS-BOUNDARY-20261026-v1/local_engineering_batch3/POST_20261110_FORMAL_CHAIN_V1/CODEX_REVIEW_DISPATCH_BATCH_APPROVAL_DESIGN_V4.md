# Review request: one approval for the ordered first extra attempts (amendment v5.2 + rerun chain design addendum), round 4

> 中文摘要：
> - 第 3 轮设计复审的 1 项阻断已在设计 v4 中处理（[R3-1]）：
>   - 探针和时钟的授权不再按标签建凭据，而是按 (动作入口, 尝试号 1, 种类) 在固定生产账本中占一个槽位；
>   - 换标签、复制 bindings、挪动成员文件都不会多出调用；
>   - 失败或结果不明的调用保留槽位、不重试，该动作停下等用户；
>   - 补了相应的拒绝测试和并发测试。
> - 代码清单测试覆盖延迟加载和按路径加载的依赖（[R3-nb-1]）。其余与 v3 相同。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only design review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`.

**Under review:** `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V4.md` (`237cd367af27352b4c2699786832934f542829e1ec1a4cc8683da87b13134121`). The changes from v3 are in §3.7 (marked [R3-1]) and §3.8 (marked [R3-nb-1]); the rest is v3.

**Inputs.**
- Your round-3 response, archived verbatim: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT3/RESPONSE_TEXT.md` (`cf937684ec3e22d4386d4d6dc81e1ae65c1813397ff58ee04abf8d52d06643e6`).
- The v3 design, for the diff: `RERUN_BATCH_APPROVAL_DESIGN_V3.md` (`528a00f05b86439e23002bf3cc85d06bf7f7cc290c0c1956e58a71c83f1380ef`).
- The other context is unchanged from rounds 1–3.

**Implementation status (disclosed; not under review in this round).**
- The implementation of v3/v4 in `RERUN_V1/` and the 241 profile is in progress: common v24's validity rule, inventory, 241-only rule and independent rebuild; the prepare changes.
- The wrapper with fixed slots, the executor binding, the monitor reserve and the tests are being written.
- All of it will be sent for code review.
- Nothing has been sent to a server.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
