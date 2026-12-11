# Existing AutoBot H5 — corrected read-only reassessment

## Final result

The corrected two-part acceptance check passed on the existing AutoBot H5 without rerunning preprocessing or rewriting the H5:

1. **Training targets:** PASS — exactly A's frozen 292 targets, with 0 missing, 0 unexpected, and 0 duplicate identities. A expects ego in seven anchors and all seven are present.
2. **Scene ego identity:** PASS — all eight `metadata.sdc_id` values resolve to the corresponding canonical ego track in their scenario.

The original unconditional requirement remains recorded as **7/8 FAIL**. It was wrong because it required the scene ego to be an H5 training target even when A's frozen training list excludes ego from that anchor.

This result does not invoke or certify the independent ego evaluation entry.

## Scene-level ego mapping

For every one of the eight frozen scenes, the corrected checker verified all of the following against the existing ScenarioNet pickle:

- the sample `start_token` matches `metadata.scenario_id`;
- the recording prefix matches `metadata.log_name`;
- `metadata.sdc_id` is the canonical `ego` identity;
- `tracks[metadata.sdc_id]` exists;
- the track type is `VEHICLE`;
- track metadata `object_id` equals `metadata.sdc_id`;
- track metadata `nuplan_id` is `ego`;
- track metadata type is `VEHICLE`;
- track length is 81;
- every stored ego state field has 81 frames.

This is stronger than checking that the string `sdc_id` exists. It proves that the metadata identity resolves to the actual scene ego trajectory object. It does not apply ego-evaluation scoring masks or declare ego-evaluation eligibility.

## Frozen training-target check

The checker read A's full registered list directly and verified its SHA-256:

`355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`

All eight frozen per-anchor target arrays match A exactly. Total expected and actual target triples are both 292. The seven A-eligible ego training targets each occur exactly once. The eighth scene's ego is not an expected training target because A excludes it for movement below 2 m.

## Original versus corrected standard

- Original standard: require the scene `sdc_id` to occur as an H5 center target in all eight scenes — **7/8, FAIL**.
- Corrected training standard: require H5 center targets to equal A exactly — **292/292, PASS**, including 7/7 expected ego targets.
- Corrected scene standard: require each scene `sdc_id` to resolve to the canonical ego trajectory — **8/8, PASS**.

The original code mixed the last two concepts. It first built the correct 292-target counter from A, but then independently required the SDC to occur as a training target for every scene.

## Execution record

The first checker candidate failed before writing a result because it assumed `metadata.log_name == recording_id`. Actual NuPlan `log_name` values append the shard range. That extra assumption was removed in a new checker version; the failed candidate remains preserved.

The successful checker is `code/reassess_existing_autobot_gate_v0_1_1.py`, SHA-256 `13e2d3d13901505aae986d9041a0bf57f55410b5bb067f239f4a9a81e301a700`. The server result is preserved locally as `evidence/READONLY_REASSESSMENT_RESULT.json`, SHA-256 `f75363b0b5e2d44c5edcada6202d3bc2b8b90e2ad6facf66689b4304d50af569`.

The run was CPU-only with internal threads limited to 1. It opened the existing H5 read-only, did not invoke preprocessing, did not rewrite H5, did not call the ledger, did not run Wayformer, and did not use the ego-evaluation entry.

## HELD state

The final read-only status check confirms the new token remains unchanged:

- token `c7544df5afc64bd6982c8eba301bb34e`
- state `HELD`
- reserved `1,073,807,360 B`
- actual `200,314,880 B`

The output root remains in place and is still not approved as a production training artifact. No accounting or finalization action was taken. Wayformer must not reuse the original checker.

