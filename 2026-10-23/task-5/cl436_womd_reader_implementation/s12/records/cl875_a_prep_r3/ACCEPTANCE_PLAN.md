# CL436 A r3 local acceptance plan

The r2 review governs the two properties below. Execute one fabricated fixture invocation and preserve its combined original output. A positive-case or guard failure outside the expected cases stops the run under CL635. No host action is part of this plan.

| Property and source | Passing witness | Single-field negative witness |
| --- | --- | --- |
| Source inventory before adapter creation, r2 review finding 1 | Start with exactly six originating groups and 18 fabricated leaves, without placeholder markers. Produce and reverify the extract and synthetic adapter. Check the 11 / 2 / 9 pre-native, cached and exception partition. | Relabel one real input leaf as adapter and refuse before creating output. In a separate copy of the valid extract, swap only the trajectory rows and refuse against original payloads. The unchanged full release inventory must reject the six-group source plan as incomplete. |
| Clean refusal bound to invocation and known registry, r2 review finding 2 | Invoke the existing dev34 reader as a local child with fabricated administrative state. Use controller launch arguments and the actual child PID and exit code. A matching history and known-empty registry classify as a standalone refusal. A known earlier claim or pre-existing later seed state remains occupied. | Pass the intact matching history and a different controller root with its own empty snapshot, then separately keep the correct root and pass an unknown registry result. Both must be uncertain. Change just the recorded step, seed, mode, PID or exit code in separate histories. Each must be uncertain. |

The test uses an actual local child PID and exit status. On Windows its Linux resource import is stubbed for the reader's early-refusal path. The source and shutdown evidence here is fabricated. The run does not test the host registry, actual ledger leaves, Linux RSS or the four-phase A sequence.

## Pinned executable and reader identities

```text
ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f  build_a_release.py
e5602c49074d9fecf103eb64882733f623d3f4876ed4d9839dae12595aebebaf  extract_a_s0.py
1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7  a_control.py
38ec4fb1b58620f83efa5f8ca0f6611bbe84af0e653021504ba9626d645c9ead  closure_fixtures.py
6a2461ce81d3ca13771034766587f9ec1fe73fd254c64cffc4898012b3ed6ae0  A_SERIAL_BINDING_NOTES_r3.md
9c18d86865fb484ee508f0cd7d7493408119c2e7183d029cdd57d193074cde95  make_r3_diff.py
3fdf07ab6e2026405f4c1028aff8827f41dafee019a9045737be606c9e2cbae5  scan_prior_codex_turn.py
b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815  dev34.tar
```

