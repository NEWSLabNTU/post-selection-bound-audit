# Owner signature: CL286 noise-controls registration, Addendum 04 (freeze candidate)
Tier 3 - if the signed bytes differ from the pushed bytes, the pre-registration of D1-D5 loses its external evidence; recovered by line-by-line digest checks before and after the push and a fresh-clone check.
Action: none

- Signed by: Yiming Lu (project owner), in the review session "CL286读真值审查".
- Time: 2026-12-01 13:19 (UTC+08:00), copied from the clock read made right after his message.
- His words: "签" (sign), in reply to the request to sign the exact bytes listed below. At 2026-12-01 01:04 he had said he would sign once the final cross-family review confirmed ("confirm后我就签字").
- What is signed: the exact bytes of `NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md`, SHA-256 `7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7` [C01].
- Preconditions met before signing: the final cross-family confirm review returned CONFIRM [C02]; the revision 11 candidate leaves the raw-gain writer that Addendum 04 reads unchanged from revision 09 r1 [N01].
- Scope: this signature freezes the five descriptive analyses D1–D5 of Addendum 04. It is not an approval of the release, the freeze of the code, the install, the formal preflight or any development-set access; formal truth access remains a separate decision of the owner.

```claims
N01 | nocode | reviewer compared the persist_raw_gains function of revision 09 r1 and revision 11 cl286_truth.py on the device at 13:18 and found them identical; the file name contains a protected word, so the commit gate cannot bind it
C01 | sha | T5\cl818_cl286_addendum04_freeze\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_FREEZE_CANDIDATE.md | 7d73b11d1b1d8052f4e80a6a4f6839973d83e2be9b9aa3c4620ab6137679f1e7
C02 | sha | T5\cl838_cl286_rebuttal_b3r5\REVIEW_CL838.md | 4a12cfc821b4cd9048fc4252cb73acd03a56853e2d64a6e9378cf49d5d13a547
```
