# Recovery inventory discovery repair

The first local inventory refused before reading a trace because its invocation-name discovery found six records instead of the expected nine. The saved raw-header diagnostic identifies three missing entries: both original native invocations and the post-Supplement-05 native A invocation were recorded as INPUT_SCRIPT=request.py, with distinct source hashes. Their unchanged supervisor exit markers are present in the same saved logs. All other six records matched the original supervisor filename rule.

Save inventory_recovery_traces_r2.py. It changes only discovery to the union of the original filename rule and the retained supervisor exit markers. It imports the original ROWS and inventory function without changing them: same nine expected traces, exact byte hashes, stored child-status expectations, every parsed/unparsed call, write-scope comparisons and historical-tree limitation. The old actual outside writes remain failures. No live server request, training or trace export is repeated.

Retry once on these same saved local records, using a new output JSON and log. Preserve the first failure, this diagnostic, both scripts and their diff. Before that retry, separately run the two previously prescribed missing/duplicate inventory negatives; both must refuse before a historical trace is read.
