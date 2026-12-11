# CL999G: formal held-out label join — EVIDENCE (draft)
Tier 3 — If the recorded exposure status, input identity or result seal is false, the one-shot confirmation cannot be reconstructed honestly.
Action: none. This inventory reviews existing evidence and proposes acceptance of the S04 rehearsal only. It does not approve live release, a push or an API request.

| Item | Existing evidence / remaining evidence |
|---|---|
| Governing record | Signed 7b scope and frozen Stage 2, heldout registration v1.0/v1.1 and Supplement 05; no changes or additional read authority. |
| a1 identity | CL999F raw #6495 and report: 4817/4817, exit 0, combined bit 1, 910-byte manifest 52671643… plus PUBLIC/trace digests recorded separately. First pre-label checks: white-list only. Real timestamp for this a1 is not on remote main; existing plan timestamp is separate. |
| Local bindings | Existing check_real_bindings.py reproduced 16/16 locally on original receipts and bound local modules. This is not a live server check. S04 delivered code hashes match the report's manifest. |
| Synthetic behavior | #6553 tied deployment to the handed-off bytes. #6561 terminal recap: 14/14 assertions across 11 invocations; A has 2915 synthetic windows, all 22 top-level registered outputs present, then a/b/c; 8 numerical hand comparisons, C stream leakage 0 bytes. The status passed with fixture limitations, not proof of 4817 real results. No remake of the full fixture is planned. |
| Correct failure accounting | S04 B3b returns one window fewer without raising. Actual reader updates its completed-window count inside the loop; entry copies only after normal return. Local synthetic reproduction of the actual entry statements: exception after one completed window leaves entry count 0; a finally copies 1. The failure is audit-relevant (0 is not proof no labels were consumed). A separate PC-only candidate with that change was checked on the isolated statements; the 2-window normal case is unchanged. It is not deployed or bound to production, and exit 3/no reread are kept. |
| Two strata | Stage 2 names counts without an explicit graph definition at the referenced clause; Supplement 05 defines interpretation with exact-size-or-NA. Existing frozen training flag is same-city only, so label that stratum as a narrower proxy and keep unknown rather than inferring all-training status. No protected IDs or new metadata needed for this review. |
| Production before label access | Still required: final executable and module digests, exact source and config/paths, verified timestamp of a1, owner-signed release digest and cross-family dispositions. Intent receipt plus program/argument identity and counts are captured; exact bound production configuration not yet exercised. |
| Production after label access | One authorized reader's completion record and true count (or honest partial state), mask reconciliation and NA statuses restricted to private outputs, registered manifest earlier than supplementary outputs, separate supplementary skip records. Permit only the registered public fields and approved aggregates. |

Scientific decision: run only if the single-pass chain and its evidence are auditable. Registered comparisons S vs C-med and S vs strongest one-forward N6 distinguish baseline improvement from increment unique to selection; descriptive diagnostics cannot upgrade the registered verdict. The full candidate chain and exact final bytes go to review only after the owner approves the API request.

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\REPORT_CL999G_S04_STANDIN_REHEARSAL_EN.md | cac13d75acfe311ed56d10a40f8bf1fd227360cb5cb96792c9f793ca1e3f33bb
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6561_10.4.42.241\stdout.txt | f0e71fa33a7e04f2d336fd159aecdc375b4d3df25396e91b5df55b9c62c3704f
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\check_real_bindings.py | 82315b5cd8d4f396cd3913aabfd3fb37513834a23288cbe4b4f027d2f39d14ee
```


14:26:54 Asia/Taipei, SSH #6597: 15 existing pre-label artifacts rehashed and matched in PRELABEL_BINDING_READBACK_241_20261209.txt (SHA 226638711064ec8e74d439303c76b55ea6bb50e59f4c36aafb8974221800ef95). The proposed release root, once-only private output and old approval copy at that root were absent, as designed. Only non-label dependencies were checked. The final signed new release, staged executable/config identities, and independent review of the updated audit transport remain pending.
