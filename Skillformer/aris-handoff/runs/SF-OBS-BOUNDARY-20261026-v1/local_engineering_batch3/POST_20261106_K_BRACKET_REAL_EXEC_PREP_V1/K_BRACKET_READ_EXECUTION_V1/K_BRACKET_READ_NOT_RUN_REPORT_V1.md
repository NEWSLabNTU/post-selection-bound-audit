# K bracket read — NOT RUN

- Entry: `k_bracket_real_v1_read`
- Request SHA-256: `76abf5270f33563b5ec6ec36770d559aff491a7ee46db5e8169ac91a253722c4`
- Review SHA-256: `2ec5cd9d38fa68a1194485acbbce1494945682aa237dc863d56b97f756ec0af2`
- Outcome: `NOT_RUN_NO_RETRY`
- Server connection performed: **false**
- Numeric arrays read: **false**
- K computed or frozen: **false**

## What happened

The original local approval file was rejected before open because its two ISO timestamps contained seven fractional-second digits. The original file was preserved. `APPROVAL_V2.json` changes only those fractions to six digits; it has SHA-256 `1d7a170179797362e2bfe8793105fb67c690848ac6cba172fef0d5c42d18a769`.

The gate then initialized and opened successfully. The fixed runner was invoked exactly once. Before creating its record directory or starting SSH, it rejected with:

`REFUSED: authorization/quiet window insufficient for bounded action`

The runner formula is `1800 + reader_seconds + 60 + 300`. With `reader_seconds=21600`, the approval must have strictly more than `23760` seconds remaining at the runner boundary, while the user's quiet-window confirmation must be at least that value. The user-confirmed 400 minutes was sufficient, but the 400-minute `expires_at` was measured before local init/open work. By the runner boundary, it no longer had the required strict remaining duration.

No remote attempt or record directory was created. A first close call using `execution-started=yes` was rejected by the gate because the runner had not marked execution started; the successful close used `execution-started=no`. This accurately records that SSH was never started.

## Audit pins

- Init audit SHA-256: `465f68aeffc534273e84b359221595f83a17482bfba761cdba3b4b9706ce0b65`
- Open audit SHA-256: `423cc1b9c89f61e802f6d03f835fdbead70891ba7a3086472710faa382aa8ae3`
- Close audit SHA-256: `9e1676ec8a72c1e18daddf1cd877bab44b748ac5451e3e1b027ffe620abceccd`
- Final policy SHA-256: `2141037087b815f37d47807dc13c5ca40452cb075851a3ffc62d92e5c3aae0c4`
- Final entry status: `NOT_RUN_NO_RETRY`
- `attempts_started`: `1` (gate authorization attempt; no SSH or read attempt occurred)
- All authorization switches: `false`
- `execution_forbidden`: `true`

Per the user's explicit no-retry instruction, no second runner invocation is made. The hold `read2-final-20261105-hold` remains unreleased.
