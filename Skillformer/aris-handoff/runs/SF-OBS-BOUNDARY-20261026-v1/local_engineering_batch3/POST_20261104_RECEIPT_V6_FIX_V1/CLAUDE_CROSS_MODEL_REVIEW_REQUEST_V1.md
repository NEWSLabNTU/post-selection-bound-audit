# Claude cross-model review request: receipt v6 and rcharv5tools02

Please review this tier-2 local engineering package. Record reviewer identity, model family, and whether the session is fresh. Do not connect to the research server, read real data, use a GPU, or modify the real execution policy.

## Required review

1. Verify that the `v0b05` state report is faithful: first parent remains `FAILED_PRESERVED`, other 51 planned parents remain `NOT_STARTED`, existing output is preserved, and the release statement does not overclaim a direct process scan.
2. Review `formal_parent_receipt_v6.py`. Confirm that it pins receipt v5 by exact SHA, adds only the worker-callable three-argument `run` API, and leaves the validation logic unchanged.
3. Run the exact WSL/Linux command in `CLAUDE_WSL_TEST_COMMAND_V1.md`. Inspect exit code, stdout, and stderr. Treat anything other than process exit 0 plus final JSON status `PASS` as blocking. Confirm that the test runs the real worker-v14, supervisor-v11, and receipt-v6 modules and that the extractor/store inputs are synthetic.
4. Review the `rcharv5tools02` upload package: 13-file dependency closure, new non-overwriting remote directory, fixed per-file SHA, readback verification, mode 400, one hard link, and fixed upload-size limit.
5. Verify `batch_sources_v5.json` and the real-preparer test: receipt v6 is pinned under `scaleout_rchar_v5_v2`; worker v14 and supervisor v11 remain byte-identical and do not require new versions because the receipt path/SHA comes from the worker request.
6. Verify that `V0_REMAINING_NORMAL_SELECTION_V1.json` uses ledger revision 136, contains only the 65 ordinary `NOT_STARTED` parents, and excludes both `FAILED_PRESERVED` parents for the separate retry path.
7. Confirm that no executable remaining-V0 bundle should be generated before the tool upload is accepted and the user provides a new runtime window.

## Expected response

Return `PASS` only if the WSL/Linux chain passes and there are no blocking findings. Otherwise return `BLOCK` with precise file/line references. Keep non-blocking findings separate; do not interpret review PASS as server authorization.
