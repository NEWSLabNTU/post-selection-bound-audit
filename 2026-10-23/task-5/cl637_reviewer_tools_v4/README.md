# reviewer_tools v4 (2026-11-23)

## commit_gate.py

Run on the PC's device shell before a dispatch, ruling, release or correction is handed to the user:
`python3 reviewer_tools/commit_gate.py <draft>`. Exit 0 = PASS. Each run writes a new receipt `CLAIMS_<draft>[_n].txt`; executors check at step 0 that the receipt beside the received file ends in `RESULT: PASS` and records the digest of the bytes they received.

Required in the draft: a tier line (`Tier N - …` or `级别 N …`), an Action line (`Action: none | read-only | run | approve | release | launch | truth-read | seal | freeze | delete | push [script]`), and one claims block as the last thing in the file:

```
C01 | line   | <path> | <line no> | contains "<text>"
C02 | sha    | <path> | <64 hex>
C03 | count  | <glob> | <n>
C04 | output | <stored output path> | regex <re> | exactly <n>
C05 | ruling | <RULINGS file> | <line no> | contains "<his words>"
C06 | time   | <event record path> | <line no> | contains "<text>"     (times that order two events)
C07 | exec   | <script that will run> | <64 hex>                        (required for run, approve, release, launch, truth-read, seal, delete, push)
C08 | server | <fact> | executor verifies in step 1                     (listed as DEFERRED, not checked)
```

Tag each claim-bearing sentence with its id, e.g. `[C04]`. Paths: `D:\Codex\2026-10-23\task-5\…`, `T5\…`, or relative to T5. A literal pipe inside a field is written `\|`.

Refuses on: no claims block; text after it; a duplicate or undefined claim id; a failed claim; a path outside T5 or a protected-looking path (truth, 真值, sealed, 封存, DEV_TRUTH, confirmation), refused before it is opened; no tier line or no valid Action line; a tier below the minimum for the declared action (none/read-only 0, run/approve 1, release/launch 2, truth-read/seal/freeze/delete/push 3); an action that runs something without an `exec` claim; any match of a `count` glob that is outside T5 or protected-looking. Risky words mentioned in the text (truth, ssh, launch, approve …) are listed as warnings for the reviewer, never as refusals, so a dispatch that forbids truth access is not pushed up a tier; a 64-hex digest not bound to a tagged sha/exec claim or to its own path on the line; a line reference (`file:N`, `第 N 行`) or an expectation word (exactly, must see, expect, only, 恰好, 必须看到, 应当看到, 预期, 唯一, 仅) in a sentence without a tag; a typed time in a header line (use `{{NOW}}`; the exact filled line is remembered in `<draft>.nowfill`, so an edited time is refused).

v4 additions: a sentence that names another line (CLnnn) together with a status word (running, started, launched, released, finished, completed, has not run, stopped, in progress, 已启动, 已放行, 在跑, 未跑, 还没跑, 已完成, 已停, 已结束) needs a claim tag bound to that line's latest gate or delivery file; "only" used as a scope word at the end of a phrase ("… session only.") is no longer read as an expectation; `--expect-sha <digest of the local draft>` stops (exit 2) before checking anything when the file on disk is not the draft just committed (the stale-commit case): commit, then run the gate with the local digest; on exit 2 wait and re-commit, and after a second stale landing commit under a new file name.

Self-test: `selftest/run_selftest.sh` - 19 cases with an expected exit code each (4 PASS, 15 REFUSE), a rerun of the filled good case, an edited-time case and a stale-draft case; the script exits 1 if any outcome differs; result in `selftest/SELFTEST_RESULT.txt`.

Not mechanised (reviewer duty): whether each proposition is bound to the right source; implied behaviour claims; the device-side digest after commit (sha256sum on the device, as before).

## scan_session.py

Shared rule-12 scan and premise base list for **Claude Code** executor sessions:
`python3 scan_session.py --transcript <jsonl> --start-marker <text> --out <new file>`.
Stops (exit 2) when the output exists, the transcript is empty, or the marker is not found. Reports coverage (lines, malformed lines, subagent sidechain records, timestamps) and what it does not cover. Tested on a synthetic transcript only; the first Claude Code executor that uses it runs it next to its own scan once and reports both outputs. Codex sessions keep their own scan and state its source until a shared version is verified on a real Codex transcript (v4 draft r3, section C). Paths are captured as absolute Windows or Linux paths, ./ and ../ paths, and bare file names with common extensions.
