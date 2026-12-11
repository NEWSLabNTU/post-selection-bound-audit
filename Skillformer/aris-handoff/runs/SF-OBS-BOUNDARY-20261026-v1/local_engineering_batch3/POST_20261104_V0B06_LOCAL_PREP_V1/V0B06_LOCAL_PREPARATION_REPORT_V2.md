# v0b06 local preparation report v2

Preparer v6 selected the maximum lexicographic prefix of the fixed revision-136 set of 65 ordinary `NOT_STARTED` V0 parents. It selected 52 parents. The control-upload script is 1,042,262 bytes, below the fixed 1 MiB ceiling; adding the next parent would exceed that ceiling. The selected city distribution is Boston 5, Las Vegas 4, Pittsburgh 21, and Singapore 22.

Verifier v3 and static checker v3 both report local PASS. Every generated worker request pins receipt v6 in the accepted `scaleout_rchar_v5_v2` directory. The fixed plan, execution request, and fully locked init draft were not changed during the static-checker evidence correction.

The first preparation attempt preserved verifier PASS but failed closed at static checker v2 because v2 fixes the earlier batch-sources-v4 identity. Static checker v3 is separately versioned: it SHA-pins exact static checker v2 and changes only the fixed batch-sources identity to the reviewed v5 identity. Its final implementation also writes through a new pending file and atomically publishes the result. The positive and negative tests both pass, and Python compilation succeeds.

`V0B06_STATIC_VALIDATION_RESULT_V1.json` is retained as historical evidence from the pre-atomic v3 implementation. `V0B06_STATIC_VALIDATION_RESULT_V2.json` is the authoritative rerun from final static checker v3. The two result files have identical bytes and SHA-256 because the validation semantics and result schema did not change; only publication atomicity changed.

Both `FAILED_PRESERVED` parents remain excluded for the separately reviewed retry route. No server connection, real-policy mutation, initialization, real-data read, or GPU use occurred during v0b06 preparation. The batch remains pending Claude limited review and is not authorized to run.
