VERDICT: PASS
REVIEWED_INPUT_SHA256: b19dcd09824aa03c94954174239e433a7e14596e1e8b7659ce9c07bd79083f59

BLOCKING

None found for the reviewed package-2d code's use in the b2 bundle-upload and launch chain. This is code-review acceptance, not approval of a particular server action, its window, or a U result.

NON-BLOCKING

1. Original-failure eligibility and retry accounting are preserved.

The t schema binds the exception to the original plan, row, attempt, request, stage-1 summary, stage-2 summary and failure-record SHA. It also checks the eligible failure projection and the confirmed amendment and decision text. It does not grant an exception to another timeout merely because its failure kind matches. prepare_step2_v1t reopens the pinned original summaries and returned failure file before producing the applicable continuation; the view repeats that verification.

TIME_LIMIT_EXTENDED permits the original attempt to be followed by a new attempt without consuming the registered OOM retry. The existing OOM dispositions still determine retry consumption. A subsequent timeout cannot acquire the original exception. The regression cases cover a second timeout, numeric and gate failures, tier-A OOM, tier-B rulings, exhausted retry, transport failure and unresolved evidence. The paused output rows retain their distinct treatment.

2. The time cap and derivative separation match design V2.

Both prepare_step2_v1t and common v25t enforce the two-way cap rule: a batch containing a v6.2 output row contains only those output rows, pins the confirmed amendment and uses exactly 36,000 seconds per run; the other branch retains the 21,600-second maximum and excludes the v6.2 pin. The generator retains serial calibration, and the reviewed changes do not introduce checkpoint continuation or change the calibration plan, training schedule or diagnostic gate definitions.

The stage changes are limited to the added t-module pins, calibration-only purpose and continuation-validator imports. The t chain names, bundle closure and command forms consistently target the t derivatives. The frozen-file checks passed for 2a (13 files), 2b (37), 2c (21) and the package-1 re-freeze (38). compute_u_v4 also matches u_approval_check_v2's pinned SHA-256.

3. The verified view and binding implement the approved U interface.

derive_view compares the bundle histories with the authoritative ledger, validates the exception, removes only the original exempt attempt and its extension ruling, and preserves subsequent attempts, their identifiers and other rows. It refuses to produce the view while the original is still the last attempt.

bind reconstructs the view from its sources, invokes the pinned frozen compute_u_v4, compares the output bytes and canonical report bytes, and checks selected attempt identifiers and OOM retry counts. The supplied regressions exercise altered outputs, reports, snapshots, selected attempts, retry counts, histories and view files. Numeric selection, verified stop results and refusal without output remain distinct. A bound STOPPED_REPORT does not authorize U or batch E.

4. The disclosed deviations are acceptable within the tested scope.

Section 2.1: testing check_continuation directly exercises the changed stage decision, and check_batch calls that function on the assembled rows. This supports the continuation-refusal claim, but is not an end-to-end test of closure loading and all server-side run gates.

Section 2.2: LedgerError from preparation remains a refusing failure before generated files are written. Its traceback instead of a normalized PrepareError message is a usability issue, not an admission bypass.

Section 2.5: the patched H arm and synthetic calibration artifacts make the U tests interface and decision regressions. Production bind invokes the unpatched frozen computation; the tests do not establish successful recomputation against the eventual live H sources.

The omitted dedicated build_u_inputs_v1t regression is not a blocker here: its substantive change is the ledger import, and downstream view/binding checks reject inconsistent inputs. A future regression should connect that actual producer to view and bind with an extended history, rather than constructing the bundle directly. The complete stage check, C7 walk and ten-hour GPU execution remain untested by this package's supplied tests; they must not be described as having passed.

5. Tighten redundant check-record metadata validation.

bind revalidates the authoritative extension and amendment through derive_view, but does not compare check["amendment_excerpt_sha256"] with the re-derived amendment constant. An edited value can therefore survive in the check record whose hash is carried into the binding, although it cannot change extension eligibility or the recomputed U result. Explicitly compare this field and add a metadata-mutation refusal test in a subsequent reviewed revision. This is audit-record consistency hardening, not a computational blocker.

6. Evidence and execution scope.

The input hash, all eight REQUEST_RECORD file hashes, all 35 P2D_REVIEW_FILES entries and the fixture-manifest hashes matched. I inspected both recorded server-test logs: the initial run contains the disclosed three test-side failures; the final run reports all nine suites passing.

The ws2t_w1 walk records one injected connection-failure call per action and the expected launch-pending and readback-transport bookkeeping. Its synthetic approvals and injected transport do not demonstrate an actual upload or launch. The 124,380-second action window is a generated requirement, not an authorization.

I performed local read-only inspection and hash/diff checks, not a test rerun. No SSH, server, training, VPN or network command was run. Actual b2 actions still require their reviewed concrete plans, applicable approval and window, and the existing fresh admission evidence. The eventual U confirmation must retain the full ledger, view check, binding, output and report.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
