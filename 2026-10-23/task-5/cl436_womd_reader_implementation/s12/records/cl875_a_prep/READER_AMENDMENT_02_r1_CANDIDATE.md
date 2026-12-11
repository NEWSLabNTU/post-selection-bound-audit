# WOMD reader specification v0.3 · amendment 02 r1 candidate

Proposed text for review by the AutoBot WOMD reviewer. Prepared by Codex for CL298. The controlling base and projection specification are identified by their registered SHA-256:

```text
base v0.3            6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
amendment 01 r3      f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
```

## Preflight, release verification and access order

Apply to v0.3 lines 12, 41, 43, 49 and 503. A verified release may nominate an exact path for an existence and regular-file check before the first protected lookup or opening. Nominate the release's exact annotation file with operation `exists_regular_file`. An invocation must durably record its release digest, release path identity, operation and sequence before querying metadata, then durably record the Boolean result. An absent designation, out-of-scope path, false result or audit-write failure blocks that invocation. This provision permits an exact metadata result. Reading file bytes, hashing, checking readability, following a terminal symlink, directory discovery, and checking scene shards remain outside this exception.

Before the first actual protected lookup or opening, commit the seed's exclusive access record durably. This includes an attempted first lookup that would fail. A record that cannot be made durable blocks the lookup. A failed or uncertain write must be treated as an occupied attempt when assessing a later invocation. The designated existence observation and its external audit are distinct from the seed access record.

Run all established label-free checks before a source is enabled. The release must bind the code, configuration and dependency identities used by any proposed earlier runtime setup. Resolve unresolved potentially protected initialization under the recorded-access boundary pending a specific contrary disposition. A failed initialization at that point ends the run and leaves its occupied access record.

## State, refusal and resumption

Apply to v0.3 lines 441, 445, 460 and 503. Seed one refuses when any later seed has state or access. Each seed refuses a prior own state or access and requires earlier registered seeds to be complete. A pre-claim refusal leaves no new seed state or internal STOP. Preserve earlier records and record the bounded reason, invocation identity and outcome externally. Claim begins with the first state-write attempt, including an uncertain write. After claim, record a bounded internal stop where the writer is usable. A clean-refusal disposition requires affirmative evidence that no access occurred. Both stand-in entry paths refuse a root carrying a real release before writing it. A release summary states its mode, which later seeds compare with their verified mode.

Before first access, a cleanly refused invocation may be considered again under the applicable signed release and fresh-state requirements. After first access, a later refusal ends the entire formal run. The controller may issue neither a resumed seed nor a changed-root recovery nor a second joint. A wrapper nonzero, unexpected failure, failed opening or failed read also ends the run. A gate outcome still follows the specified scientific dependency rules. The external history records bounded administrative evidence and the internal seed and wrapper locations follow the projection and serializer clauses.
