# Dispatch: independent review of noise-controls addendum 03 and the CL286 code amendment (Codex, fresh session)

Open a fresh Codex session. It must not be the session that drafted the CL337 files or any CL286 specification, and it must not have answered a consultation round of this project. Paste only the text below the line.

---

You are asked to review three draft documents before the lead decides whether to freeze them. You write one review only. Do not edit any file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any `.md`, `.txt`, `.json` or `.py` file in that folder.
- Do not open:
  - per-window or per-scene result files, scored tables, ledgers or prediction shards;
  - `results\` folders beyond `SUMMARY*` aggregates;
  - any truth file.
- Never read, list or search for WOMD evaluation labels.
- Read the bound code yourself; do not rely on the drafter's description of it.

## Under review

In `cl337_noise_addendum03\`:
- `NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_1.md` — `85bc909be0dfc55c05352b37ec31358d76262a076597b29ff73a1ab25362e3f6`
- `SPEC_CL286_AMENDMENT_01_v0_1.md` — `46646721a10f0e427495bd5c853dbc36ccbee7dc4735ef495224dfd84791c096`
- `WOMD_CARRYOVER_FOR_ADDENDUM04.md` — `db898632f08235e3b4126e12a7421ad334d9a98aa61e51137d078b95e5f97fa7`

The drafter's supporting files (to check, not to trust):
- `SOURCES.txt` — `4f400524d16d4060b46674d929547a0b2c25d9dc43bd62b417e6111403325df0`
- `CONSISTENCY_CHECK.md` — `528f989d8d9525eade42a44f3199525159f0a1f8ef2eb1d5b3168a7a1ed79f04`
- `NOTES.md` — `2151b6bd0d8fb333f30fe633d4232faa50235d6a334c711a46ca905712edff06`

## What the drafts had to carry out

- The drafting dispatch: `cl337_noise_addendum03\DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md` — `f8f6f3c7064370263d3c28ad4320fec9aa44187117a884483f4393067bdaaad1`. Its section "What the addendum must say (decided)" is the specification.
- The lead's rulings:
  - `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` — `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`
  - `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` — `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`
- The round-25 packet and answers the rulings refer to:
  - `cl334_external_view_round25\PACKET_ROUND25.md` — `9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad`
  - `cl334_external_view_round25\response_codex\RESPONSE_ROUND25.md` — `ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992`
  - `cl334_external_view_round25\response_fable52\RESPONSE_ROUND25.md` — `6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555`

## Frozen texts, code and records

- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` — `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`
- `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`
- `cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md` — `6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b`
- `cl286_noise_controls_execution\CODE_FREEZE_CL286.md` — `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f`
- `cl286_noise_controls_execution\REPORT_CL286.md` — `03d284d229eca81f51b177cbdadc611f7328f945903cc019f91694d20ecb99e1`
- `cl286_noise_controls_execution\ACCESS_ENTRIES_CL286.md` — `e63ef171273593a9fae44ae58c5b5aa62546447efafa33cb1c277944b8d78506`
- Code in `cl286_noise_controls_execution\stageB\code\`:
  - `cl286_analysis.py` — `8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b`
  - `cl286_gpu.py` — `728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e`
  - `cl286_forward.py` — `713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2`
  - plus `cl286_gates.py` (`8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535`), `cl286_constructed.py` (`4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6`) and `tests/cl286_reference.py` (`cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69`) wherever the freeze record places them. Locate each and confirm its SHA.
- The wrappers and helpers these call, as listed in `SOURCES.txt` (including `cl168_cross.py`).
- The verifier's disclosure texts: `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` — `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c`, sections 17.2, 17.4, 18.1, 18.2 and 18.4.
- For the WOMD list: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`

## What to check

1. **Fidelity to the rulings.** Check each decided item of the drafting dispatch. Is it carried out exactly? Is anything decided reopened, or anything added that the rulings do not contain?
2. **Replacement map.** Check every sentence of the frozen v1.0 and addendum 01 that the addendum says it replaces. Does the map name the right lines? Does any frozen sentence that the rulings change remain in force unlisted? Does the addendum change anything it claims not to change: experiment definitions, amplitudes, random streams, predictions or numerical cutoffs?
3. **Disclosures.** Are the five disclosure texts verbatim?
4. **T′ and S′ against the code.** Check the definitions, denominators, paired draws, NA propagation and reading order in the amendment against `cl286_analysis.py` and its callers. Verify the three feasibility claims, or refute them with `file:line`:
   - no new forward pass is needed;
   - every incoming winner's action key exists on the target's perturbed ledger;
   - T′ fits inside the 15 truth reads.
5. **Walk the truth stage step by step.** At each step, say:
   - which inputs exist;
   - which come from sealed files and which from truth held in memory;
   - which code computes the step.

   Report any step whose code is not specified, or not frozen, before the first truth read. The drafter notes there is no end-to-end production caller for the reduction and reading functions and no renderer for the paper strings (`NOTES.md`, "Absent production entry"). Judge whether this is a gap that must be closed in the amendment before the truth stage, and what the smallest closure is.
6. **Tests and re-freeze.** Would the listed stub and synthetic tests exercise every changed line and every new branch? Do they include S passing while S′ fails, a negative S′-only witness, T′ = 1, H̄′ = 0 and a missing incoming winner? Is the new freeze record specified well enough to bind the code used at the truth stage?
7. **The drafter's open points.** For each point in `NOTES.md`, judge whether it needs a ruling before freezing, and propose the smallest resolution. This includes the paper wording for a branch-2 witness on S′ alone, which the rulings do not supply. For any wording you propose, use only quantities the rulings define.
8. **The WOMD carry-over list.** Check it for completeness against v0.10: every place where the round-25 rulings or T′/S′ must also apply to WOMD items 9 and 10.
9. **Consistency.** Within and across the three documents, is any number, rule or term stated two ways?

## Output

Write `D:\Codex\2026-10-23\task-5\cl339_review_cl337\REVIEW_CODEX_CL337_v0_1.md`, then print it in your reply with its SHA-256.

The review lists numbered findings per document. For each finding give:
- severity:
  - MUST: wrong, contrary to a ruling or to the code, or a gap that would let the truth stage run unfrozen or ambiguous code;
  - SHOULD;
  - NOTE;
- the line;
- the evidence (`file:line`);
- the smallest fix.

Then:
- the truth-stage walk-through, as a table;
- what you did not check;
- one line per document: "No MUST finding" or the count.

No praise, no summary of the project, no new experiments.
