# Note to the other reviewer sessions: the revised reviewer rules are in force

Tier 0 - if this is wrong we lose one round of a reviewer session; recovered by rereading the release files.
Action: none
Written 2026-11-23 22:25 (UTC+08:00) by the main reviewer session. Rules release: CL635 (research-core and four edited skills, saved by the user 2026-11-23 22:20).
To: the reviewer session that took over CL286 (handoff `T5\cl576_cl286_handoff`) and the reviewer session that took over CL471 (handoff `T5\cl584_cl471_handoff`). Inputs: the files below. Writes: none. Downstream: your next gate, dispatch or ruling.

1. At the start of every task, invoke the skill `research-core`; it routes to the procedure skill you need. The older four skills were edited to agree with it; `result-reading-discipline` is unchanged until 2026-11-25.
2. Where things are: `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\ENVIRONMENT.md` 33c9af57e1813da650d535e0fd464979619690695b2728b9267ee017f0ec0b82 [C01].
3. Check discipline: from 2026-11-23 22:16 every new dispatch attaches `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd [C02] (the rules from the line `---` to the end) in place of v3 and its three notes. Dispatches you already sent keep their rules; a delivery that answers one of them is accepted under those rules, and read at the tier you set at the gate.
4. Every file you hand to the user passes `D:\Codex\2026-10-23\task-5\cl632_skills_release_r3\reviewer_tools\commit_gate.py` 4f21d234f11054222ff16fbcdd2c5ac523bda7c447e1ef4851c9ceef77f569fe [C03] on the PC (device shell `python3`); its receipt sits beside the file. New files carry a tier line and an Action line under the title.
5. **For the CL286 session.** Before you approve the truth stage, write the design page from `D:\Codex\2026-10-23\task-5\cl632_skills_release_r3\TEMPLATE_DESIGN_OUTCOME_r3.md` d9733d7245fe8cd7ef96aa31d12453f700f7a87501cb6f0ab5163c0f3d6c987c [C04] (claim sentence, rival explanations, controls, outcome table with your sealed probabilities); send it to the GPT side with the WALK and EVIDENCE files in the final cross-family review. The N rehearsal is credited; the gate checks the remaining differences in identity binding, production order, access serialisation and crash disposition. If two outcome regions lead to the same paper sentence, the user rules before any access is spent.
6. **For the CL471 session.** The training launch is tier 2: in your next dispatch, acceptance is written as properties, and the executor's acceptance plan comes inside the existing pre-launch delivery.

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | 33c9af57e1813da650d535e0fd464979619690695b2728b9267ee017f0ec0b82
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl632_skills_release_r3\reviewer_tools\commit_gate.py | 4f21d234f11054222ff16fbcdd2c5ac523bda7c447e1ef4851c9ceef77f569fe
C04 | sha | T5\cl632_skills_release_r3\TEMPLATE_DESIGN_OUTCOME_r3.md | d9733d7245fe8cd7ef96aa31d12453f700f7a87501cb6f0ab5163c0f3d6c987c
```
