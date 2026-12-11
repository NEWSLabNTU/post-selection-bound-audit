# Upload request: `a4_stab_bundle_20261108_v1` ATTEMPT1 (done 2026-11-08, PASS)

- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 files unchanged (Codex fix4 PASS), run through the v21 entries `a4_action_gate_v21.py` / `a4_action_runner_v21.py` with `a4_action_coexist_v21.py`.
- Executor `execute_delegated_action_v12.py`; VPN check done literally (escalated bare `rasdial`, `vpn_record_v2.py`); clock from a passing clock-tool entry.
- Approval text = the fixed text below, one space, the R1 probe sentence (coexistence template when CL107 is present), one space, the VPN sentence (templates in `BINDINGS_V11/APPROVAL_TEXTS.json` `5337bd8cb00c5a0e2a821ef3b53b505e37f5120c2217301c628033572daf01eb`).
- Final plan `808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7`.

## Fixed approval text (exact)

User delegation verbatim (2026-11-08 ~02:15 local, Claude Code session): "接下来就交给你来推进了，VPN已连接，你自己推进吧，不需要我批准。有需要决定的地方你帮我决定和批准。明早起床我在看，你先推进 / 另外，你需要复审的话直接调用API就行，无需我批准". User instructions verbatim (2026-11-08 ~09:25 to ~17:50 local): "进行第三次复审，通过后再执行。不过送审之前请你自己先检查一遍，避免重复修补 / 继续修补，然后送审。请你修补的时候务必细致负责，尽量一次过 / 继续修补，修补完之后交给codex复审 / Fix, Codex reviews / 裸 rasdial，按原文字面 / 先准备 readback / 修补后交 Codex / 修补后交 Codex / 等我回来 / 现在是17：27，VPN已连接，现在你可以用现有时钟工具重测时钟。 / 107要训练很多天，我们等不了，如果目前的链条读不了，那就只能修订了 / 至少4天". Standing R1 guarantee verbatim (user, 2026-11-06): "我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源". Under that delegation and after the cross-family binding review of execute_delegated_action_v12.py, the v21 entries and these bindings passed, Claude Opus 5.5 approves a4_stab_bundle_20261108_v1 ATTEMPT1, one action under final plan SHA-256 808e9b90aea47b79d4b761a903bfea5c64fd64b145bd05947f0dd05c0df479d7, one SSH connection, no retry, no cleanup, no automatic reconnect, keeping read2-final-20261105-hold in effect.

- v12: `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` is derived from `BINDINGS_V11/QUIET_CONFIRMATION.json` `622612378ff5a4e4262d3daebcd3a4f97ce7cb1b9bf50d32abda92dd240338e2` (the user's answer "至少4天", 5,760 minutes from 2026-11-08T10:15:00Z); the approval text adds the quiet-window sentence; missing or too short means no init.
