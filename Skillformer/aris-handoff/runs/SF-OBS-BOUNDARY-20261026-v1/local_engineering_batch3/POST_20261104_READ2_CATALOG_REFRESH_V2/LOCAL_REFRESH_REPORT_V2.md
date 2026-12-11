# Read2 real receipt catalog refresh V2

Status: `UNFINISHED_NOT_EXECUTABLE`

This is a local metadata-only refresh from immutable ledger snapshots and
their authenticated terminal receipt pins.  It did not connect to a server,
open arrays/manifests/exclusions/DBs/maps, use a GPU, change the real policy,
or execute read2.

## Current snapshot

| Role | Frozen total | Engineering accepted | Unfinished |
|---|---:|---:|---:|
| D0 | 174 | 173 | 1 NOT_STARTED |
| V0 | 133 | 131 | 2 FAILED_PRESERVED |
| A | 45 | 45 | 0 |

Exact remaining gaps:

- D0 `2021.05.14.00.01.18_veh-30` — `NOT_STARTED`
- V0 `2021.07.22.17.54.22_veh-17` — `FAILED_PRESERVED`
- V0 `2021.07.23.00.10.00_veh-47` — `FAILED_PRESERVED`

The catalog therefore remains deliberately non-executable.  It does not
authorize read2 and cannot be promoted automatically after the three gaps are
filled.  A new snapshot, review, request and user approval will still be
required.

The V2 generator differs from V1 only where the current ledger requires it:
`FAILED_PRESERVED` is an explicit unfinished state, never acceptance.  Unknown
states and B scope remain fail-closed.  Synthetic tests cover a positive
FAILED_PRESERVED disclosure and both refusal paths; exit code is 0.

## SHA-256

- catalog sources: `27c59203701847716845d6486130d2452f66f0c14bb8087d65e86870c4ee9aca`
- generator: `9d0cd42f1df5e26409c81868724cea74c4a46df95890465f80b0884153da36e6`
- partial catalog: `89a7cb08393d2090ea985194682c037d891c608cfdf73f522a97b0dbe28d5628`
- catalog status: `6781e602b4ce5863fa35130abf0f8bfd41681d8213e21a76e5a64594a4d4cbf5`
- test: `9bb116bc1e140c9cc5494dd614ea38bf0b4b9e065faa0d3ce9449e3c52afe254`
- test result: `d32b55f4cd9d88a024484c1354ac77b5fb68ff851f8a7ff59835649d530d6c43`

Claude cross-family review is still required before this catalog can support
any execution-chain preparation.  The three missing engineering acceptances
are additionally mandatory.
