# CL436 dev33 freeze candidate for review

Tier 1 - An incorrect package association would undermine the candidate review. The digest-bound archive, manifest, amendment and internal member establish the development identity.

Action: none. This is a candidate for review, prepared on 2026-11-25 (Asia/Taipei) by the Codex continuation of CL298. Production freeze, release, access and execution authority require separate decisions [C01][C02].

## 1. Candidate identity and provenance

This new candidate carries dev33 forward from the dev32 development candidate for the current Supplement 12 delivery. The rebuilt code package was produced earlier by the original build. Historical authorship of any standalone dev33 candidate, historical signatures and any historical decision beyond the cited contemporaneous records are unknown. The name of this new draft records its purpose. Authorship is Codex continuation and the date above is the date of this draft [C01][C02][C03].

| Artifact | Bound SHA-256 and scope |
|---|---|
| `s12/stage/dev33.tar` | `07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e` [C05]. The existing dev33 archive is the candidate code identity [C03]. |
| `s12/stage/dev33.tar.sha256` and `CODE_SHA256SUMS_CL436_dev33.txt` beside this draft | `eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5` [C06][C10]. The named export is a byte-for-byte copy, including the archive hash and 97 member entries [C03][C10]. |
| `s12/src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md` | `f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b` [C07]. The amendment supersedes r2 and its staged copy has the same digest [C03]. |
| `s12/stage/dev33/womdr/projection_bindings.py` | `411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c` [C08]. This module binds four governing documents, three core members and two adapters to the staged manifest, including amendment r3. It specifies the projection-sign stage and target-agent heading-aligned coordinates at prediction time, first two coordinates in metres [C03][C08][C10]. |
| `s12/stage/dev33_vs_dev32.diff` | `ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411` [C09]. This is the review diff against the predecessor [C03][C09]. |

## 2. Scope and delivery conditions

Supplement 12 limits the change set to small-cell action counts, suppressed contributing cells in the site means, donor-record isolation, bounded seed-failure categories, allowed joint failure-file classes, and revised wording and digest binding. The existing three frozen core files, registration and implementation specification remain the governing package inputs. Report 12 attaches the complete diff, identities and the historical comparisons for Supplement 10 and Supplement 11. The 120,901 scalar comparison establishes adapter/reference agreement for the shared core. Comparator controls carry separate evidence [C02][C03][C04][C09].

The historical release prerequisites include the T3-r2 joint `projection_sign_joint.wording()` check in the bound cross-seed environment, and disk provisioning derived from each run's S1 files plus host outputs. The proposed pre-access check is the pinned `s12/preaccess/s1_prepare_check_r2.py`. The historical dev33 formal-scale synthetic run used 6,467,423,079 output bytes, including 644,612 B of S1 and 6,466,778,467 B of host outputs. Any later operational reserve derives from that scope plus the applicable environment requirements [C02][C04][C11].

## 3. Unresolved production prerequisites

The reviewer still owns disposition of the full dev33 diff and the recorded release gaps. A later binding requires the signed production configuration and package/environment identities, the pre-access import and wording checks in that environment, the disk and memory checks, and the approved handling of pre-access failure and recovery. The existing gap table describes blockers and decision points. The formal-scale synthetic evidence and this candidate do not establish operation on formal inputs or resolve those decisions. Review this draft together with the existing Report 12 material and the new originals report [C01][C02][C04][C11][C12].

Author: Codex continuation, CL298.

```claims
C01 | sha | DISPATCH_CL298_REPORT12_CANDIDATE_AND_ORIGINALS_r2.md | 8282fb2e7dedba4c1d03973d66631bc4d11b0b98db439840243386043e126c11
C02 | sha | cl518_cl436_s12/PROMPT_CL436_SUPPLEMENT_12.md | 11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e
C03 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_local_provenance/REPORT12_LOCAL_PROVENANCE_ADDENDUM_r2.md | 6d17aa1bbca44d745147aa449351a644340371ac446b9bc46d67b49cda5fbc99
C04 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C05 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar | 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e
C06 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/CODE_SHA256SUMS_CL436_dev33.txt | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C07 | sha | cl436_womd_reader_implementation/s12/src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C08 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/projection_bindings.py | 411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c
C09 | sha | cl436_womd_reader_implementation/s12/stage/dev33_vs_dev32.diff | ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411
C10 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar.sha256 | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C11 | sha | cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py | 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa
C12 | sha | cl436_womd_reader_implementation/s12/src/SECTION_RELEASE_GAPS_r7.md | 4aaa710cea74273053f7a2a9b6973d3009ceb6e9c34c2076685da5c2d03bfd1e
```
