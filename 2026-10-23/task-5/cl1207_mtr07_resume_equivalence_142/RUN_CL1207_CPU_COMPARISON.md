# CL1207 | Supervised synthetic comparison of epoch restart, seed 20261007 [C03][C05]
Tier 1 - A failed synthetic comparison costs CPU minutes. Keep every output and report the failure.
Action: run T5\cl1207_mtr07_resume_equivalence_142\arm_cpu.sh

科研（9） · 2026-12-14 20:47 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
The owner requests the same 142 R3 and R6 stop/resume comparison as 08 before any production change [C05][N01]. Run the attached CPU check once now and read it to its terminal result. No production control, restart, access, deletion, registration or GPU use. This is a repeatable engineering check with invented data and a small model [C01][C14][C15][N01].

The saved generator changes the test seed and leaves the comparator unchanged [C01][C02][C15][C16][C17]. The first and resume entries are pinned by the actual 07 config and facts. All 17 files in each local set matched and the launcher checks the remote copies first [C03][C04][C13][C14][C18]. The session runs in a fresh private directory at low priority on CPU with CUDA hidden. It compares A continuous, B ending after the first checkpoint and C resumed for epochs two and three with the existing six fault cases. Record all arms, environment, step, exposure and checkpoint comparisons, and terminal line. On any unexpected mismatch hold the real handoff and report. A pass cannot prove full CUDA training equality [C01][C02][C05][C14][C15][N01].

```access
READ | pc | T5\cl1207_mtr07_resume_equivalence_142
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl471_wayformer_training\remote
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log\*
RUN | 142 | T5\cl1207_mtr07_resume_equivalence_142\arm_cpu.sh
READ | 142 | /tmp3/thsxw_cl1103_rehearsal_20261213/exec/mtr0708_autoresume_20261212/entry_bound_142
READ | 142 | /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1/entry_resume
READ | 142 | /home/thsxw/cl464/venv310
WRITE | 142 | /home/thsxw/cl1207_s07
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\test_stop_resume_cpu_r4.py | 8d36ca8f7db0d4a704472ce2c61c9a931b223385ebc025bde21fed33123529a6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\compare_acceptance.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 3bdc535703b4a6ff967361faf3d1730660ec81b82be06f0bdc452ccfade91231
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s07.json | fe64079c438703d312bc3c04faa39096af7c893f1c927524e514ea3636cd254d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C12 | sha | T5\cl1104_ruling_mtr08_restart_basis_lab_card\RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md | 847c810bee5cd1fc94c4f5ece0171a6dfa5364f1ce44623357b64bef116f9ca4
C13 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt | 101a3c573128f079035d7015f48a67f7adf9bffd6293f3144b76bbd2d6d3a75b
C14 | exec | T5\cl1207_mtr07_resume_equivalence_142\arm_cpu.sh | 202a259bd747dcd7a9944dec2afa3c2ddf10f3cf1eb16a9c0fd503ad9c03deb2
C15 | sha | T5\cl1207_mtr07_resume_equivalence_142\test07.py | fe624e0153fec6288cf73ccbbebb6ed212920554764019d005f91fc70465b787
C16 | sha | T5\cl1207_mtr07_resume_equivalence_142\compare.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C17 | sha | T5\cl1207_mtr07_resume_equivalence_142\prep.py | a28913ae2930e93083e06ce52a37dde122f1f86134df8a76949b8df89953baed
C18 | sha | T5\cl1207_mtr07_resume_equivalence_142\prep_01.txt | 2b9096b50ae5e24df79036683f1af0a9efe9da1b90a374dc006c4d90925f04f0
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Scope and limits of the owner-requested supervised test
```
