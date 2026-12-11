# Review dispatch CL882 (fourth file) · cross-family final review of WOMD reader amendment 02 r3

Tier 1 - Document-only review before the owner signs a pre-read clause amendment. A missed defect could waste the single WOMD label read or leave a registered output wrong; the review itself is redoable.
Action: read-only
Written 2026-12-04 16:37 by the coordinating session 科研（2）. Recipient: a Claude-family review session designated by the owner (the amendment was drafted on the GPT side, so the final review goes to the other family). Research-core current release, commit gate v5 [N01].

Sending condition: the owner forwarding this file to you is his request for the review [N01].

Inputs: the files in section 2. Writes: one review record in a new folder of your own under T5. Downstream: the owner's signature on the amendment, one candidate rebuild, rehearsal A on 241. Spend: no server, no labels [N01].

Subagents and workflows are allowed. A conclusion from an agent enters your record after you re-derive it yourself with file and line [N01].

## 1 What the paper needs from this amendment

The AutoBot WOMD read is done once. Its registered endpoints W4 (N6 against C-eval) and W2 (selection against N6) are three-second average errors of the selected trajectory. The owner ruled on 2026-12-04 that the read also keeps five descriptive endpoint-error aggregates, so the paper can say whether the improvement is also seen at the three-second endpoint and how large the hindsight headroom is under endpoint error. The same amendment carries two earlier rulings: a logged existence check on one named path before access, and the reader's refusal and stop rules (item D) [C03][C04][C05].

## 2 What to read

Read in full: the amendment r3 [C01]; the three rulings it implements [C03][C04][C05]; the two check records of the reviewing session [C06][C07]; the owner rulings on D and the existence check [C08]; the return thresholds [C09]. Read the cited lines and their surroundings in the reader specification v0.3 [C02] and WOMD supplement 04 [C10]. In the dev34 candidate [C11], read the source files named in section 2 of the amendment along the call path of each proposed observation point. List in your record what you read in full, in part, and not at all [N01].

Protected paths: follow section 1 of the coordinating handoff in full [C12]. Names containing truth, sealed, confirmation, judgement, the Chinese words for label truth and sealing, top-level folders ending in _s or numbered clNNNs, and the two access logs are never opened, listed or searched. No recursive search at the T5 root [N01].

## 3 One change already intended, to be reviewed together with r3

r3 drops the standard error for W4_FDE and W2_FDE because the pooled value needs cross-seed covariance that the serial seed processes do not pass on. The coordinating session intends the following replacement and asks you to judge it with the rest: [C01]

- each passing seed's W4_FDE and W2_FDE object carries its own cross-scene standard error, computed in that seed's process from that seed's per-scene paired differences with the same formula r3 uses for E_FDE; [N01]
- the pooled rows stay point-only; the text states that on a common roster the pooled standard error is at most the mean of the passing seeds' standard errors, and reports no pooled standard error; [N01]
- suppression and disclosure as for the other aggregates [N01].

## 4 Questions

Answer each with file and line. Classify every finding as must-fix or note. Must-fix means one of three things: left alone it would waste the formal read; it would make a registered number, row or reading disagree with the registration; or it would persist a quantity from which labels can be recovered. Everything else is a note, one line each. Do not propose additional local fixtures, tests or defensive checks; synthetic checks run inside rehearsal A on 241 [C09].

1. Definitions. Are the five aggregates defined on the registered scene sets, legal action sets, arms, folds, passing-seed rule and weights of their ADE counterparts? Is the realised endpoint of the N6 and S(F0) arms in section 2 of the amendment the endpoint of the same trajectory whose ADE the arm already reports [C01][C02][C10]?
2. Disclosure. Can anything the amendment persists (mean, standard error, count per aggregate, per seed and pooled) be combined with label-free ledger content to recover a label coordinate? Does any in-memory endpoint quantity reach disk through a path the text does not close [C01][C07]?
3. Existing outputs. Does any clause or proposed implementation location change an existing registered value, field or product [C01][C11]?
4. Access boundary and D. Do sections 1.5 and 1.6 contradict any cited line of v0.3 or the owner rulings? Is there a failure after the durable access record that the text leaves without a disposition [C01][C02][C08]?
5. Acceptance rows. For each row of section 3 of the amendment: can the check fail when the property is false [C01]?
6. The change in section 3 of this dispatch. Is the per-seed paired standard error well defined under the amendment's own data flow, and is the stated upper bound for the pooled value correct [N01]?
7. Missing facts. What did you need that neither the amendment nor this dispatch gave you [N01]?

## 5 Deliverable and stop

One review record with a first line VERDICT: SIGNABLE, SIGNABLE AFTER MUST-FIX, or NOT SIGNABLE; the answers; the reading list; a claims block; passing commit gate v5. Then stop. Do not edit the amendment, the candidate or any ruling. If a governing file contradicts this dispatch, report the contradiction with file and line before reviewing. Commit-gate refusals of your own draft that concern annotation alone are engineering: add the tag, re-gate, keep the refused receipt [N01]. The coordinating session holds a sealed prior for comparison; its digest is on record with the owner [N01].

```access
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
READ   | pc | T5\cl878_keyan2_ruling_womd_endpoint_outputs\RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md
READ   | pc | T5\cl879_keyan2_ruling_endpoint_in_memory
READ   | pc | T5\cl881_keyan2_note_endpoint_standard_error
READ   | pc | T5\cl877_keyan2_note_stop_local_rounds_a
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\CL876_REGISTERED_METRICS_DECISION.md
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md
READ   | pc | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md
READ   | pc | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r3_CL881.md | 978d5537a5879755d5fd7547287a19a699224fd8b8fcedf8c87af474f5825008
C02 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C03 | sha | T5\cl878_keyan2_ruling_womd_endpoint_outputs\RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
C04 | sha | T5\cl879_keyan2_ruling_endpoint_in_memory\RULING_CL879_ENDPOINT_IN_MEMORY_AGGREGATES.md | 76dd44de7cbe633a243ae0dd23ee782f41dfec2a5d2143dcd66c35be0f80af54
C05 | sha | T5\cl881_keyan2_note_endpoint_standard_error\NOTE_CL881_ENDPOINT_STANDARD_ERROR.md | 0df9109435702fe46c8fd8796cdbf2c79cb7ab2f1a81c2557d3755257395d56f
C06 | sha | T5\cl871_handoff_autobot_womd_access_review\CL876_REGISTERED_METRICS_DECISION.md | 3a0ca682328a3d0d3f4cc4425676113432671d26514e754d69d9748c584c46d6
C07 | sha | T5\cl871_handoff_autobot_womd_access_review\CL878_ENDPOINT_STORAGE_DISPOSITION.md | 40e6956966760030e8fa2e67a81bd224e9fc0574f0ce6bd402f53cfbd9d501c1
C08 | sha | T5\cl871_handoff_autobot_womd_access_review\RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C09 | sha | T5\cl877_keyan2_note_stop_local_rounds_a\NOTE_CL877_STOP_LOCAL_ROUNDS_MOVE_A_TO_241.md | 2d5928362586a71ce0ef1d5d721e4b1e6df2c18caa87b38d8fa5960c62c59eee
C10 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C12 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
N01 | nocode | The coordinating session's review request, scope, intended change and questions; it asserts nothing about code behaviour
```
