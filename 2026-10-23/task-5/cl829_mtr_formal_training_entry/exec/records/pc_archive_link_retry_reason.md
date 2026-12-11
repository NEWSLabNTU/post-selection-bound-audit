# PC archive hard-link permission recovery

The first real-checkpoint verifier reached `os.link` after source byte-hash and all typed-component comparisons, then received Windows error 5. The binary checkpoint and sender receipt are retained unchanged. The created archive parent is retained and the target link was not created.

The read-only diagnostic prints the exact source/parent attributes and ACLs, filesystem type and target presence. Retry the same workspace-contained hard-link operation once with the sandbox escalation review, using an r2 verifier that permits its own already-created parent directory and otherwise retains the same input checkpoint, tensor receipt, target and expected comparisons. No training or server data read is repeated. No file is deleted, overwritten or moved; the failed verifier and its raw output remain in records.
