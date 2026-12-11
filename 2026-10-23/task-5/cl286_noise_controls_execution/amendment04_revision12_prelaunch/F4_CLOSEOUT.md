# Complete F4 synthetic acceptance [C01][C02][C03]
Tier 1 - an incorrect closure could carry unproven recovery behavior into release; recover by retaining exact raw evidence and separating synthetic acceptance from production readiness.
Action: none

Decision: F4a, F4b, F4c, F4d, F4e, F4old and F4main are accepted at their existing synthetic scope. This closes complete F4; it does not certify a production release or consume a development access.[C01][C02][C03][N01]

| Item | Evidence | Disposition |
| --- | --- | --- |
| F4a–F4e and F4old | Completed S10 gate, including saved-generation predicate replay, pending journal reconciliation, preservation and recorded-call audit | Retain accepted results; no repeat run.[C01] |
| Native main authentication and five existing counterexamples | Target result and raw archive | Six modes passed; saved comparison rows 121/121 match; entry exit 0, empty entry stderr.[C02][C03] |
| Positive closeout | Saved positive child authentication and closeout within archive | Native child exit 0 with authentication witness before Access; empty pipe is accepted with the original ownership and witness predicates.[C03] |
| Negative causes and lifetime | Saved per-case closeout, receipts and stalled-child stdout | Original negative causes retained; five children terminal. Stalled child exited -15, with recorded SIGTERM on its bound pidfd.[C03] |
| Loaded identity and preservation | Executed asset hashes, authority, before/after maps and returned archive | Executed assets match the local compatibility package; 306/306 installed input members match their pre-run manifest; transferred archive digest matches remote.[C03] |
| Compatibility correction | Retained code difference | Missing Python/libc wrappers are supplied by the same Linux pidfd syscalls, 434 and 424 on the observed 64-bit x86 target. No numeric-PID signal fallback, swallowed error or acceptance relaxation was introduced.[C04] |
| Failed attempts and local errors | Raw preflight outputs and local extraction note in target_execution_02 | Original missing-send and missing-open results retained. Local Python extraction rejected its filter argument before extraction; installed tar unpacked the checksum-verified archive. Neither event was hidden by overwriting the first output.[C03][N01] |

Release preparation: the revision-12 source snapshot now enumerates the existing 16 release source members using the existing builder's selection rule. Compared with revision 11, the changed production members are runtime and truth, as already allowed by the original revision-12 instruction and S1. The target compatibility helper is outside the production candidate and is not added to that release snapshot.[C05][N01]

The existing release chain remains distinct: revision-12 independent confirmation, the already required M2–M5 release operations, current WALK/EVIDENCE, final review, approved construction and installation, then production preflight and the registered launch. The current revision-11 procedure is not a revision-12 release. No production launch is certified by this closure.[C06][N01]

Closed by role: S10 accepted evidence at its recorded identities; current main entry and helper path, raw mode results, receipts and ownership, archive/member identities and compatibility delta; revision-11 source snapshot and builder selection; original scope and S1; CL848 release requirements. Excluded: real label contents, production access-log contents and private sealed judgements. Live production readiness is not inferred from the synthetic host preflight.[C01][C02][C03][C04][C05][C06][N01]

```claims
C01 | sha | T5\cl866_cl286_fable_process_consult\s10_gate_review\GATE_S10.md | d7ee57e4f34087c778a6c50165fd1c95349de941f37d89495b249cb202768504
C02 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\target_execution_02\F4main_S13_01\records\RESULT.json | f097fe6024244bd21fb51c3e8176f0789e20c1b2efe6c74a1f4e33a32cfad651
C03 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\target_execution_02\RAW_RESULTS.tar | 66d77f16d7da8fab240bbcb713fbd21bcd8a9aa44207eee58349b8c01efcb6de
C04 | sha | T5\cl286_noise_controls_execution\c849\s13_target_prepare_01\compat_02\COMPAT.diff | b963891ec3327494558f31edaacff86846c2dfa5368c895575d6d0af6c95e004
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\SOURCE_REVIEW_CANDIDATE_REV12.json | 319419b1fd4e0b3a3f923d47918255e43f0e5aa3e92b49ab4e8b50cab2167f0d
C06 | sha | T5\cl848_cl286_gate_cl847_review\GATE_CL848_CL847_REVIEW_r2.md | aff41564391701a59681b22c55236a93525572595b80c099de2260549152951d
N01 | nocode | Reviewer disposition, scope and limitations; no new execution order or production approval.
```
