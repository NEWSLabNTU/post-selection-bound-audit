# Final acceptance bindings before full 118 readback

Tier 1. Governing properties, expected values and negative cases remain those in ACCEPTANCE_PLAN.md and ACCEPTANCE_ADDENDUM.md.

A uses readback_118_r2.py (55472e68247151635d9a70b752e4e3c4bc423f6066a66a527b25e1ff30661499), adding the direct raw20 pose comparison described in records/readback_r2_reason.txt before the first run. Its foreground wrapper is full_readback_118_r2.sh (73d6a8eba10a07b6e18cdc2bf36a1e328ea71bc0949fb20c60efcfe2c1279d2d). No earlier full 118 readback ran.

B final consumer is predict_ledger_r3.py (a98a65c13b5db52dee015979932796ce5f81c5de4c67354aee9ec22cb5cecdfa). Its source hash and checkpoint loader bind the same bytes. The R3_REGRESSION lines in records/rehearse_sample_118_r3.txt report identical trajectories, scores and ordered actor identities for both models' four actions against r2.

The successful streamed build compared all 5,858 native payload SHA-256 values against the first build and retained all original count and identity assertions. This was a second accounted input build, not a scoring run; its access events will be appended after the transfer receipt closes. The original source outputs and interrupted partial transfers remain intact.
