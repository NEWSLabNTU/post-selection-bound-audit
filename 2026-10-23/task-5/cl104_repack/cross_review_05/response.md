Static review; line numbers count from the supplied code blocks.

| v4 finding | Status | Evidence and reason |
|---|---|---|
| **1. Allocation profile/bounds** | **PARTLY FIXED** | `repack_h5.py:171–177,197–210,220–226`: layout restrictions and vlen overhead are added, but compound root attributes containing vlen fields have dtype kind `V`, bypassing both the `kind == 'O'` rejection and heap-payload accounting. |
| **2. Reconciled reservation identity** | **FIXED** | `job_repack.py:461–475,524–538`: reconciliation returns without logging, and the identity is written and assigned before `reserve_reconciled` logging. |
| **3. Deadline before reserve** | **FIXED** | `job_repack.py:452–458`: a second deadline check follows status/budget work and immediately precedes reservation dispatch. |
| **4. Cross-tag exclusion** | **FIXED** | `job_repack.py:290–302,338–339`: all starts acquire the same nonblocking exclusive `flock` before taking their per-tag lock. |
| **5. Close-growth failure telemetry** | **PARTLY FIXED** | `repack_h5.py:296–325`; `job_repack.py:576–577`: successful/final-over-limit reporting is wired through, but the post-close `file_list.pkl` gate can raise before emitting or attaching the already measured close values, leaving failure `occupancy_close` null. |
| **6. Zero-sample pass** | **FIXED** | `job_repack.py:658–667,754–764`: empty passes return null rates/percentiles and reach the sample-count validity check instead of raising. |

**One-root pilot: not yet—remaining findings 1 and 5 still block the stated profile-plus-measurement approach.** Close growth and filesystem rounding need not become proven bounds, but the profile must actually exclude nested vlen attributes and close measurements must survive the post-close gate failure.

No additional **new [BLOCKER]** identified.