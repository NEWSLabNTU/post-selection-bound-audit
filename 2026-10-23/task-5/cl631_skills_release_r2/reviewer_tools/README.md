# reviewer_tools v2 (2026-11-23)

## commit_gate.py

Run on the PC's device shell before a dispatch, ruling, release or correction is handed to the user:
`python3 reviewer_tools/commit_gate.py <draft>`. Exit 0 = PASS. Each run writes a new receipt `CLAIMS_<draft>[_n].txt`; executors check at step 0 that the receipt beside the received file ends in `RESULT: PASS` and records the digest of the bytes they received.

Required in the draft: a tier line (`Tier N - …` or `级别 N …`) and one claims block as the last thing in the file:

```
C01 | line   | <path> | <line no> | contains "<text>"
C02 | sha    | <path> | <64 hex>
C03 | count  | <glob> | <n>
C04 | output | <stored output path> | regex <re> | exactly <n>
C05 | ruling | <RULINGS file> | <line no> | contains "<his words>"
C06 | time   | <event record path> | <line no> | contains "<text>"     (times that order two events)
C07 | exec   | <script that will run> | <64 hex>                        (required when the draft approves or releases anything)
C08 | server | <fact> | executor verifies in step 1                     (listed as DEFERRED, not checked)
```

Tag each claim-bearing sentence with its id, e.g. `[C04]`. Paths: `D:\Codex\2026-10-23\task-5\…`, `T5\…`, or relative to T5. A literal pipe inside a field is written `\|`.

Refuses on: no claims block; text after it; a duplicate or undefined claim id; a failed claim; a path outside T5 or a protected-looking path (truth, 真值, sealed, 封存, DEV_TRUTH, confirmation), refused before it is opened; no tier line, or a tier below the minimum implied by the text (2 for ssh, server addresses, launch, daemon, resume; 3 for truth, access log, seal, freeze, push); approval wording without an `exec` claim; a 64-hex digest not bound to a tagged sha/exec claim or to its own path on the line; a line reference (`file:N`, `第 N 行`) or an expectation word (exactly, must see, expect, only, 恰好, 必须看到, 应当看到, 预期, 唯一, 仅) in a sentence without a tag; a typed time in a header line (use `{{NOW}}`; filled lines are remembered in `<draft>.nowfill`).

Self-test: `selftest/run_selftest.sh` - one PASS case, eleven REFUSE cases each with one intended reason, one rerun; result in `selftest/SELFTEST_RESULT.txt`.

Not mechanised (reviewer duty): whether each proposition is bound to the right source; implied behaviour claims; the device-side digest after commit (sha256sum on the device, as before).

## scan_session.py

Shared rule-12 scan and premise base list for **Claude Code** executor sessions:
`python3 scan_session.py --transcript <jsonl> --start-marker <text> --out <new file>`.
Stops (exit 2) when the output exists, the transcript is empty, or the marker is not found. Reports coverage (lines, malformed lines, subagent sidechain records, timestamps) and what it does not cover. Tested on a synthetic transcript only; the first Claude Code executor that uses it runs it next to its own scan once and reports both outputs. Codex sessions keep their own scan and state its source until a shared version is verified on a real Codex transcript.
