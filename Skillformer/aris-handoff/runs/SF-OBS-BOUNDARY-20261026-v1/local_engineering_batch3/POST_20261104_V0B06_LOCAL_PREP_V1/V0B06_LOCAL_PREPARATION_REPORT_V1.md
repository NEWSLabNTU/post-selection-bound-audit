# v0b06 local preparation report v1

Preparer v6 selected the maximum lexicographic prefix of the fixed 65 NOT_STARTED V0 parents. The selected count is 52; control-upload script size is 1042262 B (<1 MiB). The next parent would exceed the fixed ceiling.

Verifier v3 and static checker v3 both PASS. City distribution: {"boston": 5, "las_vegas": 4, "pittsburgh": 21, "singapore": 22}. Every generated worker request pins receipt v6 in the accepted `scaleout_rchar_v5_v2` directory. Detailed planning quantities are in `V0B06_PLANNING_METRICS_V1.json`.

The first local preparation attempt preserved its verifier PASS but was fail-closed by static checker v2 because v2 fixed the prior batch-sources-v4 identity. Static checker v3 is versioned separately and changes only that fixed identity to v5 while retaining all v2 checks. The refusal and partial artifacts were not deleted.

Both FAILED_PRESERVED parents remain excluded for the separate retry path. No server connection, real-policy mutation, initialization, real-data read, or GPU use occurred.
