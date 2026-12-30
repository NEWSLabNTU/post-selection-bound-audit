# AutoBot A24 Q5 six-entry archive check

Use `check_run_a24_joint_q5.py` SHA-256 `8682a7a417b85b8322b7d57c5133f8397637f2c877f7b4c67eaa7bfb7404b4c3` with `run_a24_joint_q5.py` SHA-256 `f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6`. Run once with `python -IB`. Keep the first stdout, stderr and exit.

| New property | Passing case | Single change that must refuse |
| --- | --- | --- |
| Exact original score roster and pre-read custody checks | Fabricated independently verified decisions for the three exact originally rostered paths. Each has the original six-array inventory, no truth payload, affirmative whole-byte authority and no controlling physical prohibition. Authorization does not call the reader. One admitted read returns the same bytes to the unchanged projection. | Change one decision's physical prohibition, leave truth-free evidence unset, or omit one declared array. In separate cases change the request path or call the read callback again without another authorization. |
| Digest precedes directory inventory and in-memory handoff | Same fabricated bytes, SHA attested by the decision and a directory of exactly the six original NPY entry names. The contents are deliberately not decodable arrays so this check can pass only by avoiding array decoding. | Add one extra entry and re-pin those fabricated bytes to reach the exact-inventory rejection. Separately keep the old pin when returning those altered bytes to reach the SHA rejection first. |

This checker uses synthetic byte buffers and custodian decisions. The existing Q4 bridge, seed intake and common statistics are reused unchanged as prior evidence. The check neither invokes the live opener nor reads a site artifact.
