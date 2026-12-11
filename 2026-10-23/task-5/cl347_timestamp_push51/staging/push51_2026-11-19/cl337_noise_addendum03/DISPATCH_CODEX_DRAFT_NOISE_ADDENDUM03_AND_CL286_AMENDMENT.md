# Dispatch: draft noise-controls addendum 03 and the CL286 code amendment (Codex)

Open the Codex session that drafted `SPEC_CL286_v0_2.md` / `SPEC_CL286_v0_3.md` if it is still available. Otherwise open a fresh session that has not answered any consultation round of this project. Paste only the text below the line.

---

You are asked to draft three documents that carry rulings already made into the frozen noise-controls registration and into the frozen CL286 code. You write documents only. Do not run study code, connect to any server, edit or delete any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. Every fact you write must come from an original you opened; cite it as `file:line`.

## Situation

nuPlan noise controls N1, N1b and N2 are registered in a frozen registration with two addenda. CL286 has finished its label-free stage: all eight pre-label gates passed, the positive-amplitude predictions are sealed file by file, and a code freeze record was signed at 14:36 on 19 November 2026. No noise-control truth has been read. The truth stage (15 dev-truth reads) waits for this addendum to be frozen and timestamped.

A consultation (round 25) asked whether the paper sentences follow from the frozen readings. The lead then ruled on the result. The rulings below are decided: carry them out exactly, and do not reopen them.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any `.md`, `.txt`, `.json` or `.py` file in that folder. Do not open per-window or per-scene result files, scored tables, ledgers, prediction shards, or `results\` folders beyond `SUMMARY*` aggregates. Never read, list or search for WOMD evaluation labels. Never open the dev-truth H5 or any truth file.
- Read the bound code before you write anything about it: at least `cl286_noise_controls_execution\stageB\code\cl286_analysis.py` (its `trs`, `paired_ratios`, `read_n1` and `read_n2` functions and every caller), `cl286_gpu.py`, `cl286_forward.py` and `cl286_gates.py`. Confirm that each file's SHA-256 equals the one in the code freeze record.

## Inputs

**The rulings:**
- `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` — `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e` (section "第 25 轮")
- The lead's further ruling choosing option C for T′ and S′ (below): `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` — `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`

**The round-25 packet and answers:**
- `cl334_external_view_round25\PACKET_ROUND25.md` — `9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad`
- `cl334_external_view_round25\response_codex\RESPONSE_ROUND25.md` — `ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992`
- `cl334_external_view_round25\response_fable52\RESPONSE_ROUND25.md` — `6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555`

**The frozen registration:**
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` — `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`

**CL286:**
- `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`
- `cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md` — `6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b`
- `cl286_noise_controls_execution\CODE_FREEZE_CL286.md` — `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f`
- `cl286_noise_controls_execution\REPORT_CL286.md` — `03d284d229eca81f51b177cbdadc611f7328f945903cc019f91694d20ecb99e1`
- `cl286_noise_controls_execution\ACCESS_ENTRIES_CL286.md` — `e63ef171273593a9fae44ae58c5b5aa62546447efafa33cb1c277944b8d78506`

**The disclosures to carry verbatim:**
- `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` — `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c`, sections 17.2, 17.4, 18.1, 18.2 and 18.4.

**For the WOMD carry-over note only:**
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`

## What the addendum must say (decided)

### 1. Search sentences (N1, N1b at 0.1 m; nuPlan)

- Keep the cutoffs, the all-three-seed requirement and the order: high branch first, then low branch, then numbers only.
- Equalities: l = 0.50 does not pass the high branch; u = 0.20 passes the low branch.
- Any NA band: numbers only.
- Replace the two paper sentences with round-25 Fable's literal wording:
  - high: "more than half of mean H", naming the qualifying method, with the other method's ρ and band given alongside;
  - low: "at most one fifth of mean H".
- Label the bands "nominal 98.75%".
- If only N1b reaches the high branch, add that its √14-larger joint displacement prevents attributing the result to the number of directions searched.

### 2. Retest (N2; nuPlan)

- Step 1 (prerequisites) is unchanged.
- **New step 1a — option C, ruled by the lead.** Compute T′ and S′ at 0.1 m:
  - T′_B scores each of the two incoming original winners on seed B's 0.1 m perturbed ledger.
  - Divide each signed population mean by B's perturbed headroom H̄′_B, then average the two incoming ratios.
  - S′_B = (R_B(0.1 m) − T′_B)/(1 − T′_B).
  - Bands come from the same paired stratified draws as S.
  - Also compute T′ and S′ at 0.01 m, as numbers and bands only; they do not enter any branch.
  - Report H̄′/H̄ per seed and amplitude as numbers.
- **Branch 2** fires if any seed has a defined u < 0 on S or on S′.
- **Branches 3 to 5** each require the condition on both S and S′ for all three seeds.
- **Wording:**
  - branch 4 says "at least half", not "most";
  - branch 5 is written literally, per round-25 Fable's branch-5 sentence;
  - no sentence claims a "seed-specific part" or component.
- **Branch 6:** numbers only. No "numerical accident" wording at either amplitude.
- **Undefined quantities:** a missing or undefined T′, S′ or band follows the frozen undefined-denominator rules (T′ = 1 or H̄′ = 0 makes the dependent point or draw undefined). A missing input never licenses a later branch; branch 2 fires only on a defined witness.

### 3. Disclosures

Insert the verifier's proposed English texts for 17.2, 17.4, 18.1, 18.2 and 18.4, verbatim, as a separate section.

### 4. Timing and scope

State that the addendum was written after CL286's predictions were sealed (14:36) and before any noise-control truth read. State that it changes no experiment definition, amplitude, random stream, prediction or numerical cutoff. List exactly which sentences of the frozen v1.0 and addendum 01 it replaces, by section and line. Addenda 01 and 02 otherwise stand.

## Output

All in `D:\Codex\2026-10-23\task-5\cl337_noise_addendum03\`. Write the addendum in Chinese, like v1.0 and addendum 01; keep the disclosure texts and the paper sentences in English.

1. **`NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_1.md`**: the addendum as specified above.
2. **`SPEC_CL286_AMENDMENT_01_v0_1.md`**, in English, for the CL286 executor:
   - **Code changes.** Every change by file, function and line. Give T′, S′ and the H̄′/H̄ display exactly as computed: inputs, the paired-draw use, the denominators, NA propagation, and where the outputs are written. Give the new `read_n1` / `read_n2` order, and the new sentence strings verbatim.
   - **Feasibility.** State whether T′ can be computed from the sealed 0.1 m and 0.01 m perturbed ledgers and the original winners without any new forward pass. State whether every incoming winner's action key is guaranteed to exist on the target's perturbed ledger, citing the code that defines the action keys and the perturbation.
   - **Truth reads.** State whether T′ can be computed inside the 15 truth reads in `ACCESS_ENTRIES_CL286.md` without adding a read, and how.
   - **Tests before re-freeze.** List the stub and synthetic tests, including constructed cases for T′ = 1, H̄′ = 0, a missing incoming winner, S passing while S′ fails, and a negative S′ upper bound alone.
   - **Re-freeze.** List what a new code freeze record must contain.
   - **Stop conditions.** If the executor finds that T′ needs a new forward pass, an additional truth read, or a change to any sealed file, it stops and reports.
3. **`WOMD_CARRYOVER_FOR_ADDENDUM04.md`**: a list, not a rewrite, of every place in WOMD addendum 04 v0.10 that items 1–2 above must also change for the WOMD noise items 9–10, citing v0.10 lines. Include what the not-yet-written WOMD reader would need for T′ and S′.
4. **`SOURCES.txt`**: every source opened, with path and SHA-256.
5. **`CONSISTENCY_CHECK.md`**: every rule, number and quoted sentence in documents 1 and 2, with its source `file:line`.
6. **`NOTES.md`**: anything the rulings leave undetermined, anything you could not establish, and every point where the frozen text or code contradicts the rulings. Do not resolve those points yourself; list them.

Reply with the six paths and their SHA-256. Do not send or dispatch anything.

## What happens next

A fresh Codex session will review your drafts against the frozen texts and code. The reviewer will then gatekeep, and the lead will decide on freezing. After that, the CL286 executor implements the amendment, runs the tests and re-freezes, before the truth stage is dispatched.
