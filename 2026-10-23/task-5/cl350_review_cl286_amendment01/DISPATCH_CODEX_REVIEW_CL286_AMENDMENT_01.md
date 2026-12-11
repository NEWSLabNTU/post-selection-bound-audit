# Dispatch: targeted pre-truth review of CL286 amendment 01 (Codex, fresh session)

Open a fresh Codex session. It must not have drafted, reviewed or executed any CL286 document or code, and must not have answered a consultation round of this project. Paste only the text below the line.

---

You are asked for one targeted review before 15 development-truth accesses are dispatched. You write one review only. Do not edit any file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Why this review

The truth stage opens the development H5 file 15 times: A1–A3, B1–B6 and C1–C6. An access that does not end in a usable, logged result cannot simply be repeated. The run has no resume, its run directory is fixed, and every repeat adds reads that need new authorization.

The acceptance suite passed with in-memory truth and stubs. The desktop controller entry and the remote command-line entry were never executed.

Your job:
- find what could stop or corrupt the run after the first H5 open, or leave an access unlogged;
- for each such point, say how it can be checked beforehand without reading truth.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any `.md`, `.txt`, `.json` or `.py` file in that folder.
- Do not open:
  - per-window or per-action result files, ledgers, prediction shards or scored tables;
  - `results\` folders beyond `SUMMARY*` aggregates;
  - any H5 or truth file.
- Never read, list or search for WOMD evaluation labels.
- Read the code yourself; do not rely on the executor's description of it.

## Inputs

In `cl286_noise_controls_execution\`:
- `CODE_FREEZE_CL286_AMENDMENT_01.md` — `066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d`
- `REPORT_CL286_AMENDMENT_01.md` — `ac36614c734d5782588624a541062a81a8696b7149ae3462a183d29151bd7628`
- `ACCESS_ENTRIES_CL286.md` — `e63ef171273593a9fae44ae58c5b5aa62546447efafa33cb1c277944b8d78506`
- `SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`
- the package in `amendment01\`; check every member against the freeze record's file table. At least:
  - `cl286_controller.py` — `8bbd03f3e83c832727b2f0b7a86888579e73d3bc042ec53a7f0c5ee41697f269`
  - `cl286_truth.py` — `4e9dfcfa26f00f5a0387159b61397e76f6b4466cbab03a584945837b67203bb9`
  - `cl286_roles.py` — `cf8d52cb781e619286678fb6c95242cbe22c99d19d9145df2d62c734a78104bb`
  - `cl286_runtime.py` — `ad5030b6ebfa1e4a4da519363894640582cf14feddb923b7788e4da258f7ddcb`
  - `cl286_analysis.py` — `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e`
  - `config.json` — `486464b1330c01c914155c35fb1473a709abae2ce8135526cb863b00bef231c4`
  - `tests\fixture.py` — `9d1f2afd18481f9539f8ffb0405f0e3fdfa2ce89f3f6814d1157a04b1ebca891`
  - `tests\acceptance.py` — `ddea1d6e7081f30844e33f0dd75fd9d58c59551af74a0e6fe474082d08328dd7`
  - `vendor\cl168_cross.py` — `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902`
  - `vendor\wrap_cl168.py` — `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301`
- in `amendment01_checks\`: `COVERAGE.md`, `ACCEPTANCE.json`, `STOP_EVIDENCE.json`, `GUARD_PROBES.json`, `WINDOWS_JOURNAL.json`, `DEPLOYMENT.md`, with the SHA-256 listed in the freeze record's "Signed evidence identities".

Elsewhere:
- The amendment specification: `cl337_noise_addendum03\SPEC_CL286_AMENDMENT_01_v1_0.md` — `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85`.
- The study helpers the roles call:
  - `cl131_post_seed2_tools\tools\cl131\scoring.py` — `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231`
  - `cl131_post_seed2_tools\tools\cl131\common.py` — `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa`
  - local copies of the CL152, CL167 and stat-inference modules whose SHA-256 match the freeze record's dependency table. If you cannot find a matching local copy, say so.
- The access log `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`, for its format only. Its current SHA-256 is `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`; another session may append to it.

## What to check

1. **Live entry.** Walk `cl286_controller.py` `main` (66–108) and `cl286_truth.py` `main` (235–243) line by line, on the Windows desktop and on 241. Check:
   - the SSH command and its quoting;
   - Windows text-mode pipes;
   - the remote flush/readline protocol, and what happens if the remote prints other lines;
   - stderr handling;
   - what happens if the SSH session drops during a role, and during a handshake;
   - the report fetch, and the append to the local `REPORT_CL286.md`.

   State which Windows Python the controller will run under, if the records say.
2. **Stops after the first open.** For each role (A, B, C), for CL168 and for the report, list every check or operation that runs after that role's H5 open and whose failure would stop the stage. For each, give:
   - `file:line`;
   - whether acceptance exercised it with inputs in the real format;
   - whether it can be checked on 241 without truth, and how.

   Examples to cover:
   - the formal S0 reproduction against `J_S0_mm` within 1e-6;
   - formal and noise shard reads;
   - `get_vfd_handle` and `pread` on a real `h5py.File`;
   - whether the C role's replacement of `SC.H5Truth` reaches the module instance that CL152 actually uses;
   - the CL168 guard counts;
   - wrapper reconciliation;
   - the free-space checks.
3. **Production versus fixture.** List every place where the fixture replaces a production object: the truth factory, the scorer module, `load_cl152`, the city map, the wrappers. For each, could production behave differently in a way the tests could not reveal?
4. **Access log.** Compare the appended entry with the prescribed template in `ACCESS_ENTRIES_CL286.md` and with spec §2(b). The entry is `cl286_controller.py` 55–58; its receipt fields are `cl286_truth.py` 50–60 and 72, and `cl286_runtime.py` 136–144. List what is missing. Also:
   - Is it a risk that the first desktop acknowledgment comes only after A1 has completed?
   - Give the smallest mitigation that needs no code change.
5. **Interruption.** Suppose the run stops after k accesses. Say:
   - what is on disk on each side;
   - what is logged;
   - what a rerun would require, given the fixed run directories and the need for new reads.
6. **Bindings.** From the code, list every key the bindings JSON must contain, with the line that reads it and the check applied to it, so that the truth dispatch can supply the file completely. Include `cross_permitted`. Also confirm, from `cl168_cross.py` and `wrap_cl168.py`: does CL168 write any quantile over a subgroup smaller than the three totals that `cross_guard` counts?

## Output

Write `D:\Codex\2026-10-23\task-5\cl350_review_cl286_amendment01\REVIEW_CODEX_CL286_AMENDMENT_01.md`. Then print it in your reply with its SHA-256.

Give numbered findings. For each finding give:
- severity:
  - MUST: it would waste or corrupt an access, or leave the code that runs ambiguous;
  - SHOULD;
  - NOTE;
- evidence (`file:line`);
- the smallest fix. Prefer fixes that need no code change: a check without truth before the run, the content of the dispatch, or operating conditions.

Then give:
- the post-open table from item 2;
- the bindings key list from item 6;
- what you did not check.

No praise, no summary of the project, no new experiments.
