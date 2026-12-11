# Minimum §2.5 scope erratum draft — not approved

The approximately 0.779 TB ScenarioNet prior in §2.5 applies only to the legacy recording-level train+development conversion object. It shall not be used as the occupancy estimate for the new 81-frame anchor-scene layer.

For the new layer, rank anchors by eligible target count, `recording_id` UTF-8 bytes, and `actual_anchor_timestamp_us`; split each candidate with `lo=q*n//4`, `hi=(q+1)*n//4`; estimate scenario-file bytes with the registered pilot Q1-Q4 mean allocated bytes; add anchor-growing index/manifest bytes and one fixed auxiliary allocation for file floors, directories, and runtime font cache. Add the complete development tree actual once. The result is a planning point estimate, not a hard upper bound.

The 0.90 TB scene cap and 4 TB free-space floor remain unchanged. The retained 120-recording legacy tree, engineering trials, smoke, and retained Task E pilot remain separate committed charges unless a later explicit lifecycle decision authorizes reuse or deletion.
