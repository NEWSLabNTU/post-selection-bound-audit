VERDICT: BLOCK
REVIEWED_INPUT_SHA256: e422805d0dd142d483d83e119c8c6904ce1843501ac80bfffccbad9ba5d9e424

## BLOCKING

1. Round-one B1 remains open for one unreachable test. PACKAGE2J_V64_CAP_DESIGN_V2.md line 105 expects an accepted run whose authorization or supervisor deadline falls earlier than start + 64,800. In P2B/a4_remote_stage_v20.py lines 475–493, the entry check and the assignment to started use the same monotonic sample. Both deadlines must be at least start + 65,400 to pass. Consequently, start + 64,800 always wins the minimum at line 501 for an admitted run. I verified this locally with a fixed clock. At exactly 65,400 s remaining, the hard and soft offsets were 64,800 and 64,200 s. Making either deadline earlier than start + 64,800 raised SpawnLate before worker handoff. Replace line 105 with the reachable boundary cases: accept at exactly 65,400 s remaining and refuse at 65,399 s for each entry clock independently. Keep the separate 65,460 s scheduler admission threshold and the 600 s worker reserve. The frozen execution logic already implements these boundaries.

## NON-BLOCKING

1. For the CPU test at design lines 100–104, a recorder at the supervise_and_accept handoff can capture the actual deadline, call the real soft_limits and stop the test there. Supply a deterministic startup GPU observation. Replacing training_worker alone leaves the startup GPU query, parent candidate validation and post-load file read on the accepted path. See P2B/a4_remote_stage_v20.py lines 496–524 and formal_training_run_v17.py lines 99–105, 576–583 and 598–608.

2. Round-one B2 is closed at design level. The positive walk can build the three Edet_Qa histories and matching report from test evidence in the copied workspace. The existing Qb fixture demonstrates how to supply the batch and run inputs that prepare uses to compute the report. The negative walk retains the PENDING refusal. See design lines 112–119, P2E/prepare_step2_v2c.py lines 261–278 and 296–303, and P2B/test_p2b_edet_v1.py lines 58–74 and 125–145. For the live-order wording at design line 123, Q2 may also use two lanes after a release of 2. A release of 1 permits one lane (P2B/edet_triple_state_v1.py lines 138–146).

3. Round-one B3 is closed at design level. Design lines 90–99 put the exact-cap and pin cases at both cap helpers and the schema and key cases at prepare.build and common.task_config. Those entry points reach the exact schema and key-set check before control reproduction. See P2E/prepare_step2_v2c.py lines 144–146 and 309–315 and CHAIN_S2EI/a4_action_common_v26i.py lines 273–277 and 302–314. The revised bindings import, fixture defaults and 14,400 s walk window also address the earlier notes.

REVIEWER_MODEL: gpt-6.2-astra
