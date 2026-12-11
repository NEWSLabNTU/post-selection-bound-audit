# Main-controller integration design

## Shared authority

`code/main_controller_held_exception.py` dynamically loads the D-owned module
after verifying its full SHA-256.  It invokes the module's existing
`validate_held_exception(database, binding, require_baseline=False)` function.
No reservation-row, event-chain, output-root, evidence-file, or
sole-unsettled-reservation rule is reimplemented in Task C.

`require_baseline=False` is intentional for a later main-controller run:
legitimate gate-only commits may have extended the ledger after the original
cold-backup baseline.  D's function still requires the exact bound HELD row,
exact two-event chain, absent output root, unchanged evidence hashes, and no
other ACTIVE or HELD reservation.

## Candidate admission behavior

`BatchRegistry` accepts an optional `ExactHeldExceptionValidator`.  When none
is supplied, its historical zero-in-flight rule remains active.  When the
validator is supplied, every admission attempt calls D's function again and
then requires:

1. the D result is PASS;
2. `other_unsettled_count` is zero;
3. the bound output root is absent;
4. live ledger in-flight bytes exactly equal `reserved_bytes - actual_written_bytes`;
5. the full live in-flight value is subtracted in the disk-floor calculation.

The result and controller event bind a digest of the shared proof and record
the exact number of old HELD bytes still charged.

## Minimal future wiring request

After a new explicit production authorization and plan/code-hash rebinding, an
authorized owner would construct:

```python
held = ExactHeldExceptionValidator.approved_d_v0_12(
    database=production_ledger,
    binding_path=d_v0_12_binding,
    checker_module_path=d_v0_12_held_exception_module,
)
serve(batch_db, endpoint, project_root, held_exception=held)
```

The exact server paths must be filled from the deployed, hash-verified D v0.12
package.  This candidate deliberately provides no CLI flag or enabled config
that performs that wiring.  No D file needs to be edited.

## Authorization state

- Production deployment: false.
- Production ledger access: false.
- Continuation or next batch: false.
- Old HELD close, extend, write, or commit: false.
- Test-generated production approval: none.

