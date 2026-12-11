# Review request: one approval for the ordered first extra attempts (amendment v5.2 + rerun chain design addendum), round 2

> 中文摘要：
> - 第 1 轮设计复审的 5 项阻断，已在设计 v2 中逐项处理（文中以 [R1-n] 标注）：
>   1. 名单规则：只列今后可能需要跑的项，Q 作为条件项列入，被排除的 run 记明原因；
>   2. 规格钉住全部生成、决策和校验代码，准备和执行时逐一核对，并明确复审覆盖范围；
>   3. 校验器用已钉住的生成函数重建期望计划、逐字段比较，只有列明的动态字段允许不同；
>   4. 每次调用的窗口和共存记录必须与规格一致；规定批次有效期，并分清三种时间；
>   5. 守卫停止作为反例；正向推进用单独标明的合成 PASS 终态；补测 L 出局后转 Q。
> - 请一次列出全部阻断项。回复里请单独写一行 `REVIEWED_REQUEST_SHA256: <本请求文件的 SHA-256>`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-11, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** This is a read-only design review. Do not connect to a server, run anything, or modify any file, the contract, the preregistration or any policy. The folder `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` is shortened to `…/`.

**Under review:** `…/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V2.md` (`07e29c407d43469619b30ea49af07f3bdd489117a7df96a91cf1099989fe7b8a`). Each change from v1 is marked [R1-1] to [R1-5].

**Inputs.**
- Your round-1 response, archived verbatim: `…/POST_20261110_FORMAL_CHAIN_V1/CODEX_REVIEW_BATCH_APPROVAL_DESIGN_ATTEMPT1/RESPONSE_TEXT.md` (`f925f6dd913700f1c6994c0ee269a231810dcd639c6385e882affdf1dc3a9004`).
- The v1 design, for the diff: `RERUN_BATCH_APPROVAL_DESIGN_V1.md` (`3f22f4154c4728411a15a05fbd7bce704847461117d63ddf57b510b5fd605d80`).
- The other context is unchanged from round 1.

**Implementation status (disclosed; not under review in this round).** A first implementation of the v1 design exists in `RERUN_V1/`:
- common v24 `check_batch_spec`, `check_batch_approval`, `check_batch_member` and the dispatch in `check_rerun_approval`;
- the `prepare_rerun_v1` batch commands;
- an executor review-coverage change for members;
- `test_batch_approval_v1.py`.

It will be revised to v2 and sent for code review. Nothing has been sent to a server.

Please write one line `REVIEWED_REQUEST_SHA256: <SHA-256 of this request file>` in your reply. List every blocking issue in one pass, and end with `VERDICT: PASS` or `VERDICT: BLOCK`.
