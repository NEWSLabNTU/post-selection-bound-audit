# CL829 reference-backward workflow smoke on 118

This new test uses only the previously bound CL820 sample1024 training subset. It does not replace the dataset-specific acceptance on actual WOMD or nuPlan training roots. It calculates no single-precision error against a double-precision reference.

Use seed 20261006 and the existing first-512 sample-index fixture, native attention v2 forwards and the saved PyTorch reference backwards. Each epoch has eight microbatches of 64, accumulation four and two optimizer updates. Independent starts A and B each run two epochs. Continuation C resumes A's complete epoch-1 checkpoint through epoch 2 using the existing formal recovery mechanism. Every invocation has a fixed 1,200-second subprocess deadline, one idle 4090, strict determinism, benchmark false and the exact approved environment-exception table. The segment length and all comparison expectations are specified here before these invocations.

| Property | Expected value and source | Passing case | Single-field failure |
|---|---|---|---|
| Two independent starts | `compare_acceptance.py identical`: equal sample manifests, ordered exposures, initial per-tensor model state, unrounded step losses and epoch-2 model/optimizer/scheduler/RNG state, as required by CL829 P11 | Identical A/B evidence | Change one loss value |
| Epoch-boundary continuation | `compare_acceptance.py resume`: C epoch-2 exposures, losses and resume components equal uninterrupted A, as required by P8 | Correct A epoch-1 checkpoint | Use the epoch-2 checkpoint as the boundary |
| Native forward identity | The reference context replaces only the two backward methods; both forward method objects remain unchanged, P10 pre-threshold smoke scope | Saved reference module | Replace a forward method |
| Data and write scope | Continuous strace for every segment; the only successful H5 opens are the bound sample H5, and successful writes remain in the authorized task roots or existing device/proc handles, P13/P14 | Bound sample opens | A protected H5 open |
| Card release | No remaining compute PID on the chosen UUID after each invocation, CL829 section 6 | Empty post-run compute list | A surviving training PID |

The preparation and supervision script digests and this plan digest are printed and saved before the first invocation. A real strict-mode error, unequal deterministic evidence or another scientific stop is preserved and reported under the original dispatch.
