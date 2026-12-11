# K bounded-bracket real execution request v2 (UNAPPROVED)

Status: LOCAL OPERATIONAL FIX COMPLETE; LIMITED CROSS-FAMILY REREVIEW AND
SEPARATE USER APPROVALS REQUIRED.

- Contract: SF-OBS-BOUNDARY-20261026-v1.
- The reviewed spec, dependency lock, upload plan and read plan are byte-identical
  to the package that received Claude Opus 5.5 PASS.
- Upload/read approval templates now contain every field consumed by the exact
  v3 approval validator and generic coexistence validator.  Runtime facts are
  still placeholders and cannot authorize an action.
- The exact 261-item upload payload was reconstructed with the runner v3 byte
  algorithm and passes both 2 MiB caps; see the pinned cap report below.
- The two historical anchor-difference labels are mapped to the same verbatim
  user decision in the provenance record; the executable request is unchanged.
- Roles remain D0 and A inputs only; A_future_read=false; B_access=false; CPU only.
- Upload and read remain separate one-shot actions.  The read requires the
  same-root upload PASS.  There is no retry, cleanup, automatic reconnect,
  threshold relaxation, DB/target/B read, GPU use or K freeze.
- A successful result still has actual_K_frozen=false and requires an explicit
  later user freeze decision.

Bindings:
- prior_cross_family_review: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\CLAUDE_FINALIZED_PACKAGE_REVIEW_CALL_V1\REVIEW_RESPONSE.md` (SHA-256 `54d31722afdeb639b51c5c261230f8022ea9a531812b3673ba896d7010d41737`)
- spec: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\spec.json` (SHA-256 `0ebffb6adae835d42f470d9587ccfd31f27e9383bacb49ae83f6c52ac534a89b`)
- dependency_lock: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\dependency_lock.json` (SHA-256 `85099d5dccca92945026e8c77f34b06aed762fec07e56f7e3d1914ed47ff7d09`)
- upload_plan: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\upload_plan.json` (SHA-256 `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`)
- read_plan: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\read_plan.json` (SHA-256 `11a77f889c2df2593a29f4a7a7d6227cb889b90880d2c5afa48c3cc8d9ebb7ec`)
- upload_approval_template: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\upload_approval_template_v2.json` (SHA-256 `b0326cecf0e0e22cdf92b2a096d1762b16ecf2404aa0a818ff5c94f6f279222a`)
- read_approval_template: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\read_approval_template_v2.json` (SHA-256 `caddcca758d103963c5c44bfeed63eaa198e65df71fcf1d028b7e9cd44b9685e`)
- transport_cap_report: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\transport_payload_cap_report_v1.json` (SHA-256 `acfdbe05c9b911783e9c05bfc415ee6227b102bdba91dcc9235cdd6deda1679b`)
- anchor_decision_provenance: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1\FINALIZED_REAL_BUNDLE_V2\ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md` (SHA-256 `6b47b55faca70617a997a9ea27192a1a524287a542e3615980ce61c25b14c089`)

Exact commands and live occupancy facts require later user approval.
