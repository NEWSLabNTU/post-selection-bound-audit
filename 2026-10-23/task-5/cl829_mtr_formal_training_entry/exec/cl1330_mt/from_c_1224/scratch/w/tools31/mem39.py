from pathlib import Path
p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md')
t = p.read_text('utf-8')
i = t.index('STATE 12-22 23:50 (usage limit reached; merged delivery supp 2 + reply 03 + supp 04 NOT delivered yet, target 12-23 12:00):\n- Version 8')
t = t[:i] + '''STATE 12-23 01:48 (merged delivery supp 2 + reply 03 + supp 04 + SUPP05 not delivered yet, target 12-23 12:00):
- SUPP05 (01:19, 3b2baa82) goes into the same delivery: programs aligned with the registration page T5\\cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md (275fcb66, unsigned). Decided by the coordinator: the 2,000 replicate means stay, only in the seed's private record; my five questions are closed.
- Owner 12-23 ~01:22: list separately in the delivery the final projection and endpoint files (full path + SHA-256); the mainline reads them whole and rebinds them on the registration page. They are projection39.py and endpoint39.py; never edit them once delivered.
- Version 9 written: staged_r9, projection39, endpoint39, profile39, mtr_sink39, check_records39, check_extra39, SHAPES39, run_*39, drive39; plan ACCEPTANCE_PLAN_r9.md. Trial run ff9_t4 all as expected. Review of the change running (wf_eb7526b8-a78). Then: scratchpad w\\tools31\\formal9.sh (digests, then records\\r9), body39.md / claims39.tsv / assemble39.py, gate v6, SendUserFile.
- Version 8 formal run (records\\r8, 86 of 86) stays valid for rows that did not change. Reviews of r6, r7, r8 found no wrong number; r8's MUST (check_extra38 called a folder complete when a fault came back in its own repeat) is fixed in r9.
- 12-23 09:55 single look at 08 C runs by itself (task bhym01qkf, look08.py phaseC08_fin0955); then RUNBOOK_20261223_r2.md. 08B and both O_CERT go first.
'''
p.write_text(t, 'utf-8', newline='\n')
print(len(t))
