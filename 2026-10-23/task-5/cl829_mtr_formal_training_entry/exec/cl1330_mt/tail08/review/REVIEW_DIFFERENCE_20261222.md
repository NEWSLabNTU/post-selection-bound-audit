# Independent difference review: 08B, order certificate 08, order certificate 07

Reviewer: a separate Claude Code session that did not write any of the reviewed code. PC only, reading only.
When (PC clock): begun 2026-12-22 19:03 +08:00, digests confirmed again 2026-12-22 19:14:34 +08:00, written 2026-12-22 19:16 +08:00.
Brief followed: `review/BRIEF_20261222_r2.md`.

## Verdict

| Item | Verdict | MUST | SHOULD | NOTE |
|---|---|---|---|---|
| 08B (`b08_r3`) | **PASS** | 0 | 0 | 3 |
| Number 08 (`ocert08_r4`, `MT_CL1330_ORDER_CERT_08`) | **PASS** | 0 | 0 | 2 |
| Number 07 (`ocert07_r4`, `MT_CL1330_ORDER_CERT_07`) | **PASS** | 0 | 0 | 2 |

PASS means that no MUST finding was found in the bytes named below. It does not cover what the ruling asks for outside these bytes: the walk-through of the exact bytes to be sent, and a stack sample from the same interpreter on the host. Neither had been done on the host when this was written; RUNBOOK step 5 asks for them, no program enforces them.

## Digests as read

| File (below `tail08\` unless a path is given) | SHA-256 |
|---|---|
| `review/BRIEF_20261222_r2.md` | a2433ee7870e075b476dd27cc0ce4c859e764392fcd510e53114cfb70d42bd56 |
| `RULING_08B_OCERT_20261222.md` | 99543af0f66eb073c8b8a83fa37a0eca97623842547ed997ff08956a449cfe13 |
| `REQUEST_08B_TAIL_CHECK_20261222_r2.md` | 3aa9be8555e076cb965a5c3f128c0fe65147e1f0ce53ae99a9639bd9b4fff5df |
| 08B listing (`wire08b.py listing`) | e8598f46ed922d0f2a8c323254b45a8cb93b1fb507361b0beef657c8c0590bf3 |
| `b08_r3/classify08.py` | bd1f9f2c6631f61006c8b61988f1de93fec2360c886ad273159ad81430c32193 |
| `b08_r3/entry08.py` | 369af08fad822e8be96e4e969f1c99caabe67c389a4633316cdebeb56fed4de3 |
| `b08_r3/recover08.py` | 72a1bf3a726dceed47f28f26e6d179e4fef570ce7c40aef8ba07c9f72c3c3ce8 |
| `b08_r3/wire08b.py` | ec1b6cd45f762443455fc0c1590e77f4a8dc59ff0b59cbfc3adc89cdb9532416 |
| `b08_r3/receive08b.py` | 0872945776d4023785d859ef5a17fb24bb0d08f5c26a10dbef6ac6791373782c |
| `ocert08_r4/FILES` | a72a3a266714cad67e6bfb3f146b422cdb9b6c537f247394c126cc89e49a3ebf |
| `ocert07_r4/FILES` | 10bacb5ed80a1819fd3e8d724fea1f60acd8703d2f78cc2ea6c5d2f5368ea06c |
| `intake/receive_tail.py` | e9acd8751267cf1f2d80013f8493f583ba72ebad392e90d5ea346f0524c8a7a0 |
| `intake/tickets.py` | 8a51d5d3535009ea34fef5da88745fdd64fd8355086a1227614ef9361a459828 |
| `intake/look08.py` | d89a62e102f330e8575f137ce5161c97869b4b29a641baced615655d685a5cff |
| `RUNBOOK_20261223.md` | c9d0e54980e8c77c1c580c24f35c6eb6731a4b4b36b3ebd79758ca81256bdc39 |
| `review/FINDINGS_ROUND1.md` | 3e984e6d4b7ed486cb4b43517db5b156893569b60a144801e906678f0a8fc0b3 |
| `..\order139s08\FILES` (approved original) | 706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55 |
| `..\order139s07\FILES` (approved original) | a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079 |
| `..\link08prod\contact08.py` | 7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33 |
| `..\link08prod\handoff.sh` / `handoff.tar` | 1114f195bbd4e270c5c8195aa5258d4b1963100d66cbb40f11eb190a7dc535a3 / 6e88d5c29119c22a6a5d356c48811926aa0875171bc324ceb25f2c5aee92070b |
| `cl1330_keyan10\mt\primary30\order_return.py` (pin in `receive_tail.py:10`) | 940fe799a2123d842283c1b213ebdaa90d85fed1e2dd2d1e50f3985640cbf00f |

Every digest that the brief states was found as stated.

## Findings

### MUST

None.

### SHOULD

None.

### NOTE, 08B

- **B1. The classification does not name every file that 08B opens.** `classify08.py:51-64` (`unfit`) covers the receipts, stage files, ledgers and diagnostics, but of the 08 C `code` folder the classifier opens only `PACKAGE.sha256` and the four programs of the stack. `recover08.py:69-70` opens all files of `PACKAGE.sha256` after `OUT.mkdir` (line 48), and refuses one with a second hard link, a write bit for others, or a change time after the stop (line 104). In that state the one start would be spent. The state is not reached by the way the folder was made: `builder.py:60-80` (inside `handoff.tar`) unpacks regular files with mode 0400 through `tar --keep-old-files -xf -` into a new folder of mode 700; `launch.sh` runs the interpreter with `-B`; `site139.py:35` already required exactly this set of names when 08 C started. Only a hand on that folder after the start could cause it. The sentence of the brief that 08B names any needed file it could not open is therefore not literally complete, without a known effect.
- **B2. `tickets.py:29-30` writes `verdict=PASS` for 08B from the digest of this report and does not read the verdict in it.** The runbook gives that step to a person. With the verdict above there is no wrong result.
- **B3. `wire08b.py:130-131` writes `dispatch08b.sh` with `xb` before the connection.** If the connection fails before the host receives anything, no number is used on the host, but the same program does not send a second time without a person's decision. Numbers 08 and 07 (`wire.py:66-68`) behave the same, as the approved originals do.

### NOTE, number 08

- **C1. The delivery and `previous()` also refuse when only the old 07 had begun its certificate** (`install.py:61-64`, `retired.py:37` through `supervisor.py:82`). This is stricter than the ruling's wording for one number; it refuses before the folder of the new number is made and costs nothing.
- **C2. `previous(g)` runs once more after the finished arm** (`supervisor.py:209`), with `retired.running` (`retired.py:18-31`). A python or shell of the same account that executes a `.py` or `.sh` by path out of the old code folders at that moment would turn a finished run into HOLD. No such program is known: the collectors of both old numbers come in on standard input and have no path. The same line exists in number 07 (`supervisor.py:208`).

### NOTE, number 07

- **D1. With `s08_expected=true` and an 08B or an 08 number that is never sent, 07 waits for room for two** (`share.py:27-30`). If the card never has that room, it ends as DEFERRED four hours before the end of its window (`supervisor.py:177-182`, about 2026-12-28 19:59), with nothing computed. The runbook and round 1 name this. The value in the grant must follow what is really still to come when it is written.
- **D2. See C2** for the second call of `previous(g)`.

## The questions, answered

**Can it accept something it should refuse?**
- 08B: no case found. Only the row RESOURCE_MARGIN continues. It needs the exact stop mark (category and parent), exit 1, no `CLOSED.json`, the five stack frames by file, line, function and error text, compared with the digest-checked source, both recorded processes gone by number and start tick, and no common stop mark. The other rows and the refusal cases of section 3 of the request go back. The classification is part of the ticket by digest and is repeated before anything is written and again before the seal. The original closing rules, the reconciliation of 5,858 diagnostics and the census projection are the original code, bound by digest. The 08B result keeps `scientific_release` and `release` false and does not name GPU or RAM as the separate cause.
- Number 08: no case found. It accepts 08 C only through the sealed 08B record, its ticket and its exit 0 (`accepted08.py:21-40`); the one old stop mark is accepted by digest only, any other mark refuses, before every window as well (`supervisor.py:97`).
- Number 07: no case found. It accepts the formal arm of the old 07 through `retired.unused` (stop phase, digest of the mark, start, closing record, both stage exits, all pins) and does not depend on the result of 08 C.

**Can it waste its only start?** No reachable case found; B1 and C2 describe the two states that would do it and why neither is known to occur. All checks that can fail for a known reason come before the folder of the number is made. A row other than RESOURCE_MARGIN found inside 08B ends with exit 3 and writes no supplement folder.

**Can it touch another run or other people's programs?** No case found. No program stops, signals or deletes anything of another run. 08B uses no GPU and runs with the lowest priority. Other people's programs count only as used memory. The two numbers write only into their own folders. The stop marks they obey, apart from the new names, are those of the approved originals.

**Does it deviate from the ruling?** No case found. The free memory asked for is 8,192 MiB for each program, room for two when the other one is loading, 07 waits when there is room for only one while 08B is open or has passed and 08 has not taken its memory, and 08 goes first. No pair of states was found in which both start with room for only one.

**Is every change against the approved originals covered by the ruling or declared in the brief?** Yes. Both packages were rebuilt in the scratchpad with `ocert_src_r4/build.py` from the approved originals: all bytes equal, `FILES` and `changes.diff` included, so `changes.diff` is complete.
- 08: 17 files unchanged, 6 changed (`collect`, `concurrent139`, `install`, `supervisor`, `wire`, `worker`), added `accepted08`, `retired`, `share`, dropped `current08`.
- 07: 16 files unchanged, 7 changed (the same six and `nss07`), added `retired`, `share`, dropped `current08`, `peer07`.
- `runtime()` and `live_gpu()` are byte-identical. `highest_order`, `original`, `verify_order`, `verify_ordercert`, `construct` and `evidence` are unchanged; so weights, inputs, highest precision, deterministic settings, host and card, the 32 windows with 11,603 actions of the host check, the negative control and the last-slot check are unchanged. The only threshold that changed is the free GPU memory, 12,288 MiB to 8,192 MiB plus room for a second program.
- The window of the grants is that of the approved originals (2026-12-21 00:32:21 to 2026-12-28 23:59:00).

**The three PC programs in `intake/`.** They send nothing. The argument orders of ticket and packet agree with the runbook and with the senders. The output formats of the collectors agree with what `receive_tail.py` reads, for the DEFERRED and the exit 1 cases as well. Only B2 is noted.

## Comparison with FINDINGS_ROUND1.md (read after the judgement above was formed)

The corrections were found in the code and introduced nothing new that is a MUST or a SHOULD: standard input of the 08B job stays on the terminal; both installers check both old programs and both old certificate folders before the new folder is made; the path of the transport; complete key set, format and saved classification checked on the PC; disk and inode limits doubled only when room for two is needed; the old stop bound by phase and digest; a delivery that broke off counts as ended after 600 s; the four-hour rule at the end of the window; an expired resource ticket is not a resource margin; the corrections in `intake/`. The correction "files that 08B would refuse to open are named by the classification" is complete for the receipts, ledgers and diagnostics and not for the code folder (B1).

## Checks run on the PC

1. All digests of the brief; `sha256sum -c FILES` in both `_r4` folders: all OK, at the start and again at 19:14. Only `FILES` and `changes.diff` lie outside the lists.
2. Rebuild of both packages in the scratchpad: all bytes equal.
3. Pins in `retired.py` and the recorded process numbers and ticks against the saved collector outputs and the originals: equal.
4. Digest of the interpreter in the 08B packet against the environment list of the original package: equal.
5. A small stand-in with Python 3.9: an error raised again through `request()` shows the line of the call and an absolute file name; the classifier accepts both the absolute and the relative name. This is not the interpreter of the host.
6. The delivery of the 08 C code folder, from the saved delivery files (B1).

Not checked by running: 08B and the two numbers themselves. Everything about the host is from saved outputs, none newer than those named here.

## What was read

- In full: the ruling, the request r2, the runbook, all five programs of `b08_r3`; the changed and added programs of `ocert08_r4` and `ocert07_r4`, for 07 partly as a difference to 08; the unchanged programs `closed08`, `budget30`, `cpu30`, `highest_order`, `original`, `verify_order`, `verify_ordercert`; the approved originals of the changed programs, directly or as a difference; the three programs of `intake/`; `ocert_src_r4/build.py` and its README; `FINDINGS_ROUND1.md`.
- `link08prod\overlay\`: `control`, `pair139`, `site139`, `terminal07`, `PACKAGE.sha256`. `cl1311_mtr139_r2\`: `caller`, `launch.sh`, `reconcile`, `placement`, `worker`, `downstream`, `metrics`, `evidence`, `receipt`, `collect.py`, the issue and collect commands of 07. `receive08\`: `capture08.py`; parts of `delta_only.py` and `wire08.py`; `SOURCE.tsv`; the start of `origins.json`.
- Opened one by one because a named file points to them: `link08prod\order139s08_collect08_handover_0704.out`, `order139s07_collect07_handover_0704.out`, `phaseC08.cmd`, `handoff.sh`, and from `handoff.tar` the member list, `builder.py`, `custody.py`, `launch.sh` and selected lines of `parent.py` and the overlay programs; `cl1330_keyan10\mt\decision08p\resource.json`; `primary30\DELEGATED_139_08.txt` (digest only); the first 80 lines of `order_return.py`. In `walk139`: the first 140 lines of `fixture.py`.

## What was not read

`construct06.py`; the unchanged delta, credit and flow helpers of the originals; the texts of `ORDER_HIGH.md` and `OWNER_ORDER_HIGH.md`; `SOURCE.tsv` in the packages; `aggregate30.py`; the rest of `order_return.py`; `review/fixes_round1.py`; the contents of `tail08/walk` and the rest of `tail08/walk139`; the superseded drafts named in the brief.

No server was contacted, nothing was sent, no ticket or grant was written, no existing file was changed or deleted. Try-out files lie only in the scratchpad of this session, and two small file lists in the Git Bash temporary folder.
