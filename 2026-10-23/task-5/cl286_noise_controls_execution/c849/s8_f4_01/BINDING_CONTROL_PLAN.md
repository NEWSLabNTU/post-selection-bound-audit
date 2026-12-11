# Local continuation authority and archive controls

Run binding_controls.py once after recording the source and this plan's digest. Source hashes are recorded in LOCAL_CONTINUATION.json and the pre-send pin record. Success requires rc 0 and every recorded assertion passing. The expected facts below come from the S8 supplement and authentic saved S7 artifacts, not new remote observations.

| Property | Production path and positive evidence | Single-field negative |
|---|---|---|
| Independent local/remote authority | native_driver.validate_binding consumes the actual generated LOCAL_CONTINUATION.json, authenticates S8, every new local executable, original S7 approval and original old driver, manifest and members | Wrong S8, remote approval, saved preparation or new driver hash refuses |
| Exact saved transport and mapping | native_driver.verify_archive reads all seven actual base64 archives, validates exact member identities, and validates PLAN generated from S7 with only F4a destination changed | Wrong archive hash, missing member or changed member hash refuses; old F4a destination and other remote root refuse |
| Initial semantics and path capacity | Seven new local roots are absent; baseline equals the original. Actual candidate bounded_evidence function body, extracted without importing the candidate module, accepts initial and continuation paths for both candidate versions | An overlong synthetic path refuses; no directory is created in these controls |
| Original time and resource conditions | Actual generated authority at original inclusive start passes; actual gate checks current original window and local 80 GB floor | Before start and exact expiry refuse; no extension is created |

The guard controls and prepared-state predicate controls have their own pinned plans. The original F4 checker and remote main witness remain byte-identical to S7. Native F4 execution follows the original case order, generation counts, positive and negative criteria and reference comparisons, with a fresh gate before each generation and main start. Any unexpected send check or execution failure stops; no re-execution or repair in this round. All processes must reach a recorded terminal disposition before delivery.
