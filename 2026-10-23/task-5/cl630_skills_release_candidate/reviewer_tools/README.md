# reviewer_tools (v1, 2026-11-23)

## commit_gate.py

Run on the PC's device shell before a dispatch, ruling, release or correction is handed to the user:
`python3 reviewer_tools/commit_gate.py <draft>`. Exit 0 = PASS; the CLAIMS file beside the draft is the evidence executors check at step 0.

Claims block, last fenced block of the draft, one claim per line; tag the prose sentence with `[Cnn]`:

```
C01 | line   | <path> | <line no> | contains "<text>"
C02 | sha    | <path> | <64 hex>
C03 | count  | <glob> | <n>
C04 | output | <stored output path> | regex <re> | exactly <n>
C05 | ruling | <RULINGS file> | <line no> | contains "<his words>"
C06 | time   | <event record path> | <line no> | contains "<text>"     (times that order two events)
C07 | server | <fact> | executor verifies in step 1
```

Paths may be `D:\Codex\2026-10-23\task-5\...`, `T5\...`, or relative to the draft's working directory.

Refuses on: a failed claim; a 64-hex digest in the prose with neither a `sha` claim nor its own file path on the same line; a `file:N` or `第 N 行` reference without a claim tag; an expectation word (exactly, must see, expect, 恰好, 必须看到, 应当看到, 预期) without a claim tag; a typed time in a header line (use `{{NOW}}`; override `--allow-typed-time` only for quoted historical times).

Not mechanised in v1 (stays a reviewer duty): recognising an implied behaviour claim; "an approval names no executable"; device-side digest after commit (do it with sha256sum as before).

## scan_session.py

Shared rule-12 scan and premise base list for **Claude Code** executor sessions:
`python3 scan_session.py --transcript <jsonl> --start-marker <text> --out <records\file.txt>`.
Lists every tool call from the first call mentioning the start marker: flags rm / rmdir / mv / move / kill / Remove-Item / Move-Item / Stop-Process / taskkill / Set-Content / Out-File / `>` redirects / del, and Write/Edit targets; and emits the base list of files read, written or run (Read, Write, Edit paths; paths in shell commands) and every ssh call, for the Premise section. Codex sessions: transcript format not yet verified on this PC; a Codex executor writes its own equivalent and states its source until a shared version is checked.
