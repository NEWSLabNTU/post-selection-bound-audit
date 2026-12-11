# Synthetic Action Semantics Test Results

- Status: **PASS**
- Command: `python3 run_tests.py`
- Tests: 21 total; 21 passed; 0 failed; 0 errors; 0 skipped
- Elapsed: 0.010618 s
- Runtime: CPython 3.12.14 on Linux-6.18.55-x86_64-with-glibc2.41
- Execution: CPU only; Python standard library only; no model forward; synthetic data only

| # | Status | Test | Description | Seconds |
|---:|:---:|---|---|---:|
| 1 | PASS | `test_action_semantics.FixtureAndValidationTests.test_deterministic_fixture_same_seed` | The fixed seed generates byte-equivalent logical fixtures. | 0.000488 |
| 2 | PASS | `test_action_semantics.FixtureAndValidationTests.test_duplicate_occupied_ids_rejected` | Duplicate real IDs are never accepted. | 0.000423 |
| 3 | PASS | `test_action_semantics.FixtureAndValidationTests.test_no_op_roundtrip_is_exact` | A no-op serialization roundtrip preserves every value exactly. | 0.000444 |
| 4 | PASS | `test_action_semantics.FixtureAndValidationTests.test_nontrailing_padding_rejected` | Occupied members cannot appear after a padding slot. | 0.000342 |
| 5 | PASS | `test_action_semantics.FixtureAndValidationTests.test_schema_leading_axis_mismatch_rejected` | All representative arrays must have the same explicit agent axis. | 0.000402 |
| 6 | PASS | `test_action_semantics.PaddedPrimitiveTests.test_append_is_last_occupied_and_full_append_rejected` | Append fills only the trailing free slot and refuses a full batch. | 0.000596 |
| 7 | PASS | `test_action_semantics.PaddedPrimitiveTests.test_delete_compacts_and_zero_pads_tail` | Deletion keeps relative order and creates one canonical trailing pad. | 0.000441 |
| 8 | PASS | `test_action_semantics.PaddedPrimitiveTests.test_occupied_zero_values_are_not_padding` | K/occupancy uses explicit flags and IDs, never a numeric zero sentinel. | 0.000392 |
| 9 | PASS | `test_action_semantics.PaddedPrimitiveTests.test_primitive_swap_is_legal_for_padded_n_less_than_k` | Primitive swap may operate on padded slots while retaining active N and K. | 0.000600 |
| 10 | PASS | `test_action_semantics.PrimitiveSwapTests.test_all_per_agent_fields_and_masks_move_together` | History, future, masks, and static values retain ID alignment. | 0.000611 |
| 11 | PASS | `test_action_semantics.PrimitiveSwapTests.test_ego_deletion_rejected` | The protected ego cannot be selected as outgoing. | 0.000351 |
| 12 | PASS | `test_action_semantics.PrimitiveSwapTests.test_full_k_swap_identity_multiset_order_and_ego` | Full-K swap deletes, compacts, appends, and tracks the moved ego ID. | 0.000660 |
| 13 | PASS | `test_action_semantics.PrimitiveSwapTests.test_fully_masked_zero_real_is_eligible_outgoing` | An occupied all-zero/all-masked real member can be removed. | 0.000734 |
| 14 | PASS | `test_action_semantics.PrimitiveSwapTests.test_incoming_must_be_external_to_original_s0` | The outgoing member cannot be reintroduced as the incoming member. | 0.000410 |
| 15 | PASS | `test_action_semantics.PrimitiveSwapTests.test_incoming_schema_mismatch_rejected` | Incoming arrays with a wrong feature width are rejected. | 0.000464 |
| 16 | PASS | `test_action_semantics.PrimitiveSwapTests.test_invalid_outgoing_rejected` | A missing ID is not a legal outgoing member. | 0.000353 |
| 17 | PASS | `test_action_semantics.PrimitiveSwapTests.test_padding_cannot_be_selected_or_received` | PAD_ID is neither an outgoing candidate nor a valid incoming ID. | 0.000550 |
| 18 | PASS | `test_action_semantics.PrimitiveSwapTests.test_tied_values_do_not_trigger_resort` | A tied static score does not change delete/append order. | 0.000639 |
| 19 | PASS | `test_action_semantics.RegisteredPopulationTests.test_registered_incoming_must_be_in_external_population_suffix` | Registered incoming must exist after S0, not merely be an arbitrary ID. | 0.000300 |
| 20 | PASS | `test_action_semantics.RegisteredPopulationTests.test_registered_swap_applies_only_with_active_n_greater_than_k` | The registered population operation uses truncation N>K and external suffix. | 0.000562 |
| 21 | PASS | `test_action_semantics.RegisteredPopulationTests.test_registered_swap_rejects_n_less_than_or_equal_to_k` | A padded/non-truncation population is not mislabeled as a registered swap. | 0.000433 |
