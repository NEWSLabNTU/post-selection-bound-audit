# Fresh cross-family review request: K reader operational fix v1

Review this as a fresh, read-only Claude Opus 5.5 cross-family review.  The
failed production reader stopped before any numeric array was read.  This scope
is only the versioned operational fix, its new upload/read package, and the two
local tests.  Do not approve K freeze, A4, training, GPU use, or broader data
access.

Return PASS only if every obligation below is verified from supplied evidence:

1. **Root cause and least-change fix.** Confirm that the returned stderr and
   supplied old code support the stated schema-adaptation root cause; confirm
   v7 authenticates the original input-only K policy and uses only a
   validation-only projection for the unchanged shared validator.  Reject any
   change to role membership, thresholds, registered K logic, or policy
   authorization semantics.
2. **No remaining legacy-validator path.** Trace worker v4 through the K gate
   and input stream v2 and verify that the second legacy call present in input
   stream v1 is gone, while all existing manifest, receipt, array, request and
   result checks remain in force.
3. **Fixed-byte closure and new root.** Verify the versioned common/gate/runner/
   remote chain pins the changed modules, the dependency lock/upload plan are
   internally consistent, and the execution request can only target the new
   root.  The old failed root and evidence must not be modified or cleaned.
4. **Control bindings and research boundary.** Verify the v2 request/policy
   retain D0/A input-only scope, existing registered K rules and original
   contract/preregistration/freeze/parents bindings; `actual_K_frozen` must
   remain false.  No B, targets, DB, map, exclusions, GPU, A4, training, contract
   or preregistration change may be introduced.
5. **Tests are meaningful.** Check the boundary and real synthetic worker tests
   against their source and evidence, including wrong-freeze rejection, policy
   copy open/close, exact-plan loading, real store/loader path, byte-equivalent
   registered result, tamper rejection, and GO/STOP behavior.  Identify any
   untested path that blocks one real upload followed by one final read.
6. **One-shot action readiness.** Verify the upload and read plans/templates are
   complete enough for exact approval-time binding and fail closed.  A PASS may
   authorize only these two one-shot actions under the user's standing
   authorization.  It must not claim that K is frozen.

Also report non-blocking issues separately.  If any required evidence is absent,
the scope is incomplete, or a real defect remains on the authorized path,
return BLOCK.
