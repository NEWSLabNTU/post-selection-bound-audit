# CL516: cross-family final-diff review of the WOMD reader freeze candidate dev32 (read-only)

Clock read before writing: 2026-11-22 21:48 (UTC+08:00). For a Codex session. This is the single review before the freeze of a reader that performs one truth read per seed; a defect found after the read cannot be repaired by reading again.

No workflow skills, no subagents, no multi-agent orchestration.

## 1 What this is for

The paper tests, on the WOMD evaluation set (site S1, AutoBot, seeds 20261006/07/08), a pre-registered statistic L: among agent deletions that raise the error by more than 1 mm, the share whose first-order projection g is negative. The registration is frozen. The reader package dev29 already implements the host's registered endpoints (items 1–8, item 12, arms, noise). dev32 adds the projection–sign analysis (S1) as a hook inside the same single read. Nothing is frozen yet and no evaluation truth has been read by dev32.

The reviewer of record (Claude) has written its own judgement and sealed it before sending this: `D:\Codex\2026-10-23\task-5\cl516_cl436_final_review\SEALED_JUDGEMENT_CL436_DEV32.md`, SHA-256 `80822344fd8bc7f476939720f3cb52d3d1c64ea447f01c60649cc1f1727e5747`. Do not open that file or the directory `D:\Codex\2026-10-23\task-5\cl515_cl436_s11`. Your review is wanted as an independent reading.

## 2 Scope and limits

- Read-only. Do not edit, move or delete any file. Do not connect to any server. Do not run the package, its tests or its harness. Local read-only scripts for hashing, diffing and searching are allowed; save them under `D:\Codex\2026-10-23\task-5\cl516_cl436_final_review\codex\` and list them in your report.
- Do not open any file under a path containing `confirmation`, `sealed`, or WOMD evaluation labels. Nothing in the packet below is such a file.
- Do not propose additional test suites, defensive refactors, style changes or new documents. Report defects only.
- If a file's SHA-256 does not match the list in section 3, stop and report; do not review a different file in its place.
- If something you need is not in the packet, say so in the last section of your report instead of guessing.

## 3 Packet

All paths are under `D:\Codex\2026-10-23\task-5\cl436_womd_reader_implementation\`. Verify each SHA-256 by script before reading.

| File | SHA-256 |
|---|---|
| `REPORT_CL436_SUPPLEMENT_10.md` (executor's report; its section 6 lists the executor's own open points A–N) | `432332e39c9e79d02e0a09c60c90d1697b58b0a121cb5d1a0a4c17f21dffaa7e` |
| `FREEZE_CANDIDATE_CL436_dev32.md` | `d5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14` |
| `CODE_SHA256SUMS_CL436_dev32.txt` (member list of the package) | `097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c` |
| `s10\stage\dev32.tar` (the candidate; unpacked copy in `s10\stage\dev32\`) | `9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b` |
| `s10\stage\dev32_vs_dev29.diff` (1,720 lines) | `00b966d82652b4dacbb00dfb2c9d9dd80ee672865754c20ecbad14afcbf93e19` |
| `s10\records\S24_change_list.txt` | `dfa906178b17e61f0720e200262f73b63ed79d25bbc018bd59254b46bf39ad66` |
| `s10\records\S25_summary.txt` | `486c19b261c6c578c024b32aa1ccc130057f31f3edf26f3b0c78a6bfd53bd8ee` |
| `s10\tests\t_ref.py` | `44670e3d29af250f557dccf8d982c90217c12ac035ea1124537b303378444eec` |
| `s10\tests\t_boundary.py` | `90f7694a533bdeaaef7ef5db75e816b1d257f23d89f8aaadb57233700a6b98c4` |
| `s10\tests\t_expect.py` | `777e16990209a8e1e5c22f0614591aed017a4bd4c7ff6195fa5615ac5794085b` |
| `s10\tests\t_check_r2.py` | `c856dab0b5c000f27d3bd33126509a67a8572f97347a48408622ab9d9e19d200` |

Inside `s10\stage\dev32\`:

| File | SHA-256 |
|---|---|
| `womdr\projection_sign.py` (new) | `45998e39b3cfd6b9568dbb1b5c380a5c857a2f4437a027681a8b3ef45259f4ef` |
| `womdr\projection_sign_joint.py` (new) | `7bd7144bb2fb334a403a7b1c494c0510e8257a819535f86f2d76dbeb192dda2c` |
| `womdr\projection_bindings.py` (new) | `14a37b4b64c18a060f4326e871a84769bf410b8d32ff77a354ed7ca1c7383e1e` |
| `womdr\hooks.py` | `bdd1871a9e847223780c01f28d7bd83f814b339fe1825e499962ceb9ac5fa636` |
| `womdr\item12.py` | `ac6b191c72413783a0b71d939c057597ea15511d9e62c4850b63aa27831ce894` |
| `womdr\writers.py` | `b736399501e9c1ad0401c4ad222967ffb5bc655efc9fb65cdfd3e3111837bab9` |
| `womdr\joint_main.py` | `56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348` |
| `womdr\release.py` | `5cc3e624d94369547304f94b0cb3b8437352bf00f0ac711de3fd211002007a44` |
| `womdr\seed_main.py` | `659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517` |
| `frozen\cl485_core.py` (frozen statistic module) | `67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685` |
| `frozen\cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl298\cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `standin\rehearse_real.py` (changed, not run since) | `2be71c7c60ac04f7ed21ce4046e32bf9c1cbbcf7c9911cd802dbe725671e16b6` |
| `standin\real_preaccess.py` | `4ec6273e36eb014ef7d7fbab94461cfa6f0f08a35b971721ef9436dead5784d0` |
| `governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` (the frozen registration, "PS") | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
| `governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | `3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf` |
| `governing\projection_sign\IMPLEMENTATION_SPEC_v1.md` ("IS") | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |
| `governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md` (draft amendment) | `322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c` |

The host specification `SPEC_WOMD_READER_v0_3.md` has SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`. I did not find its path. Locate it by that digest; if you cannot, say so and answer question 3 as far as the package code allows.

Facts you may rely on, each checked by the reviewer of record against the file:

- Hooks run in the order item12, projection_sign, arms, noise (`womdr\hooks.py:21-39`), at `womdr\seed_main.py:289-291`; the host's items 1–8 files and the seed manifest are written after all hooks (`seed_main.py:293-324`).
- `ProjectionSignHook.run` catches `Exception` (`projection_sign.py:224-251`). Three added lines inside item 12 are outside that isolation (`item12.py:78, 93, 98`).
- Capacity (disk, free space on /mnt/evo, available RAM against `budget.ram_bytes`) is checked once, before access (`seed_main.py:102`, `environment.py:92-100`).
- PS §7 item 4: "A failure of this addendum's computation does not stop the host's registered endpoints. There is no re-read without a ruling."
- All tests so far used stand-in data only. Not run on dev32: the real-provider rehearsal on the training side, the real-receipt checks, the pre-access chain, and any run at the formal size of 5,858 scenes.

## 4 Questions

Answer each with `file:line` evidence from the packet.

1. **Host protection.** Is there any path, other than the process being killed, by which the S1 additions can change a host output, stop a host stage, or make the host's return code differ from dev29? Cover `item12.py:78, 93, 98`, `hooks.py`, `writers.py:41-42`, `joint_main.py:296-316`, and `release.py:219-222, 259, 324-325`.
2. **Definitions.** Does `projection_sign.py:161-212` compute what PS §1–§3 and §5 and IS define: population, best mode and tie rule, primary actions, donor directions taken from item 12's actual draws, empty pools, bound check, bootstrap and site index? List each deviation with the line of the code and the line of PS or IS.
3. **What is written.** Is any field written that the amendment's closed list (section 2.1) does not contain? Can any written value be turned back into a value for one window or one action: small cells, a suppressed split cell recovered by subtraction from the total and the other split cell, distribution minima and maxima, the 1,000 replicate values, zero-support counts? Is S1 looser than the v0.3 rule the host applies to its own cells anywhere other than the zero-support case the amendment states? Does v0.3 require complementary suppression for host cells?
4. **Cross-seed reading.** Does `projection_sign_joint.py` follow PS §2, §4, §5 and IS for: which seeds are interpretable, a gate value of NA, two passers (label on every combined block), one passer, zero passers, tier by exact integer arithmetic, NA propagation, and a passer whose S1 analysis failed?
5. **Checks that cannot fail, and lines never run.** Which of the tests in the packet would pass even if the implementation were wrong (for example because the reference calls the same frozen core or copies labels from the implementation)? Which changed or new lines run only in real mode and were therefore not executed by any stand-in test?
6. **Stand-in against real data.** What can differ between the stand-in inputs and real WOMD ledgers and truth that these tests did not exercise: shapes, nulls and non-finite values, candidate counts, ID types, empty pools, memory and time at 5,858 scenes? For each, name the line where it would fail and whether the failure would happen before or after truth access.
7. **Failures knowable before access.** A failed import of the frozen core is recorded as an S1 failure and the read proceeds (`projection_sign.py:218-222, 233-234`). Which S1 failures could be detected before truth access, and how could a release procedure detect them without changing production code?
8. **Missing facts.** List anything you needed and did not have.

## 5 Report

Save `D:\Codex\2026-10-23\task-5\cl516_cl436_final_review\codex\REVIEW_CL436_DEV32_CODEX.md` and give its SHA-256. Structure:

- A table of the packet files with the SHA-256 you computed.
- Findings in four classes, each with `file:line`, the evidence, and the smallest fix:
  - (a) would waste a truth access or lose a registered host output;
  - (b) a written number, field or reading disagrees with PS, IS or the amendment;
  - (c) a check that cannot fail, or a line never executed;
  - (d) anything else, one line each, at most ten.
- For each finding say whether you verified it from the code or inferred it.
- Answers to questions 1–8.
- What you did not read.

Then stop. Do not start fixes.
