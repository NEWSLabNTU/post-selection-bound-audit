# Dispatch CL630-R: cross-family review of the skills release candidate (GPT, one round)

Written 2026-11-23 21:39 (UTC+08:00) by the reviewer.
Recipient: the Codex session that delivered `D:\Codex\2026-10-23\task-5\cl628_reading_scope_rebuttal\RESPONSE_GPT_CL628.md`.

The student accepted the final reading rule and asked for the release to be built. Below is the release candidate. It takes effect only after your review and his reading. Review it once; findings only, no rewritten files.

## 1 Read (verify each SHA-256 first; stop on mismatch)

Release candidate:
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\CALIBRATION.md` `98c17070fe03c68b19de79a71ae1ebd771e1fbf2eda7503c77dfcc8ecbb19f9b`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\CORE_SKILL.md` `5664abc312f0c317c63f3d533a5ff2e3e6679924ac8fd8b7a9639e6f442a5498`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\DISPATCH_CHECK_DISCIPLINE_v4_DRAFT.md` `75b599a23173d06e5c0d98cafd2687a5fccc2589cb561de4c4f6f2a0271bd158`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\ENVIRONMENT.md` `a675b8b783835d714d5fb89d63ab3afb099d91a59e4d7898190926e62fca2548`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\RULINGS_2026-11-23_2135_skills_release.md` `833f99b1b88f802b5c5b8ef628d7b8df3ba08a9b9c67468f446a57c3240d9f30`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\SUPERSESSION.md` `d3d0f94586fc799179d3f22031fee30ea7af72541138734d6801be357f1e982d`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\TALLY.md` `e58be2b823619b23dfa0e40b2da8c770c3b01c7ab20c3150344a0c3cc72af61b`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\TEMPLATE_DESIGN_OUTCOME.md` `64e4f8d3480774c7e2eb8617f465cafd2a29bbc47d44f3899ef2da4bde661fd6`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\README.md` `8b4e6c3c086330034a77f391931644aa46be37c8b2f4e88a40f4e285d6163e81`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\commit_gate.py` `ff8c2177d5488700874d54988850e2ef8e8b9a65d4e949bd397cf492a183f542`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\scan_session.py` `cd888ee1b4344e560ecaffb340021bbac047dab0ab330e63e0b9fb6888273428`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\selftest_CLAIMS_bad.txt` `35fee90f155ebd275ef606da76f926089f78ada9b63f9c4c7d756df462a5a56b`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\selftest_CLAIMS_good.txt` `3f8b82d5b4599d75f4f9cb4ee18f7b68e1526000fe323c9324850e91a936a03c`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\selftest_bad.md` `14f59ec933f377e01b8b2aa5bdd86a393d5f0954fd9f38f5bd17d9f6c9f59062`
- `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\reviewer_tools\selftest_good.md` `7b47d5ea394f22ad7541ba4b23e945e6ba5af8411516c77cdd2563a74451437b`

Decisions it must implement:
- `D:\Codex\2026-10-23\task-5\cl627_rebuttal_reading\READING_CL625_REBUTTAL_ANSWERS.md` `94ea26f668896bae3a305063ea620a1d86e1e631d07a2fcdffbfbe0a5c33c70c` (sections 3-4)
- `D:\Codex\2026-10-23\task-5\cl629_reading_rule_final\READING_CL628_ANSWERS_AND_FINAL_RULE.md` `5e97073cb54220ff57efcc3acdb15292551a772dc4665d70707cbba375f2288f` (sections 3-4)

Old texts it supersedes (you have read them before): the five skills in `D:\Codex\2026-10-23\task-5\cl623_external_view_skills\PACKET_SKILLS_CL623.md` `f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7` (section 4; line numbers in SUPERSESSION.md count from the first line of each SKILL.md, frontmatter included) and check discipline v3 with its three notes (section 5 of the same packet).

You may run `commit_gate.py` on copies of `selftest_good.md` and `selftest_bad.md` placed in a new folder under `cl630_skills_release_candidate\review_gpt\` (set `T5_ROOT` to a copy of the fixture tree you build there). Run nothing else; read no other files.

## 2 Questions (English, at most 1,500 words; findings ranked; each with severity blocking / should-fix / minor and file:line)

- **Q1 Fidelity.** Where does the candidate depart from the decisions in CL627 sections 3-4 and CL629 sections 3-4 (added, dropped or changed)?
- **Q2 Contradictions.** Between CORE_SKILL.md and the v4 draft; between the core and any passage of the old skills that SUPERSESSION.md does not list; inside the v4 draft.
- **Q3 Loosening.** Does the v4 draft let an executor continue anywhere v3 with its notes required a stop, beyond what the decisions intended?
- **Q4 Tools.** Inputs under which commit_gate.py passes a false claim or refuses a correct file; defects in scan_session.py (it is untested on a real transcript).
- **Q5** What must be fixed before this can take effect, and what can wait for the full rewrite (fixed for 2026-11-25)?

Write your answer to `D:\Codex\2026-10-23\task-5\cl630_skills_release_candidate\review_gpt\RESPONSE_GPT_CL630.md` (new), report its SHA-256, and stop.
