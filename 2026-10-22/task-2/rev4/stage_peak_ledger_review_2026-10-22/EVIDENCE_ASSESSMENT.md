# nonwriter remaining peak evidence assessment

The frozen protocol requires a stage-by-stage peak ledger covering source ZIPs,
extracted DBs, ScenarioNet, retained development cache, current H5 work, temporary
files, checkpoints, action labels, and logs. Existing files already reflected in
the live `df` value must not be deducted again.

## Evidence already present

- Source ZIP inventory: 11 archives totaling `1,210,154,842,352` bytes, recorded in
  the accepted extraction runtime review. This is an observed inventory size, not
  proof that the ZIPs remain present at the future writer stage.
- Selectively extracted DB target/accepted total: `784,557,981,696` bytes for 6,887
  members / 710 recordings / 179 vehicle-days. This is an exact completed artifact
  count, but its future `current_df` status must be checked on the server.
- Frozen writer budgets: ScenarioNet `900,000,000,000`, Wayformer H5
  `2,250,000,000,000`, AutoBot H5 `1,100,000,000,000` bytes. These belong to the
  writer reservation itself and must not be copied wholesale into
  `nonwriter_remaining_peak_bytes`.
- Permanent free-space reserve: `4,000,000,000,000` bytes. This is separately
  enforced and is not part of the non-writer peak.

## Missing inputs

- A lifecycle/co-residency decision for ZIPs, extracted DBs, ScenarioNet, retained
  development cache, and the two model H5 products at every execution stage.
- Server-current presence/allocation evidence identifying which bytes are already
  reflected in `df`; local historical totals cannot answer this.
- Exact upper bounds for H5 non-writer temporary data, checkpoints, action labels,
  and logs.
- Explicit stage ordering and which components coexist. Without this, summing all
  components would be an unjustified overestimate and taking a maximum component
  would be an unjustified underestimate.

## Accounting not previously implemented

No stage ledger with exact component bounds, `current_df` flags, evidence links,
and stage co-residency was found. The adapter configuration therefore correctly
retains `REQUIRED_EXACT_STAGE_LEDGER_VALUE` and Gate F must remain closed.

`stage_peak_ledger_validator.py` supplies the missing fail-closed derivation
mechanism. It does not supply or estimate missing scientific/operational inputs.
