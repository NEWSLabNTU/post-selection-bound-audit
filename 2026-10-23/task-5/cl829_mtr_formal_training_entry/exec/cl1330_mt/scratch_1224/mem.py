from pathlib import Path
M=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p=M/'mtr-womd-codex-seat-takeover-20261222.md'; t=p.read_text('utf-8').rstrip('\n')
t+='''

## STATE 12-24 00:56 PC (CURRENT, read this block) — round CL1341
- Program FINAL in R\\code (edits e19-e29, scripts in R\\records\\edits): manifest digest 844d4905..., 80 files; independent.py df186662 unchanged. PC: 74 test files all clean (records\\final). 241 run b04: 31 of 31 rc 0 (00:30:59-00:46:17). Second review: 12 findings, all real, all remedied.
- Real windows have past times off the 0.1 s grid (865 above 1 ms, 226 above 10, 24 above 50): the label source now counts them instead of refusing. known241_r2 on the real bindings: 5858 of 5858 accepted.
- 241 runs by itself: tmux cl1341free2 session chain (/home/thsxw/mtr_womd_label_free_2, code in /home/thsxw/mtr_womd_first_read_2/code, RELEASE.json ce8521da..., valid 72 h from 12-24 00:33) waits for the 8th ledger (08_C, piece 11 of 26 at 00:51, tmux cl1341recv recv4), then check + prelabel on 12 real ledgers. Never start a second one. The _1 folders are superseded, not deleted.
- S5 is bound to cores 0, 1, 3: every program of mine on 241 with taskset -c 8-23. Reading /home slows S5 when S5 reads too (85.5 -> 66 %); brake govern241_r3.py. A CI build of another user (rustc, uid 1001) often fills all 24 cores.
- PC waiter: dress\\wait_night.sh (every 40 min, log dress\\night_log.txt). If it is gone, look once with dress\\w09_night241.sh.
- Next, when chain.txt says FINISHED rc 0: fetch admin/PRELABEL_*.json, fill {{DRESS_LINE}} {{APART_LINE}} {{DRESS}} {{TRANSFER}} {{FILES}} in DRAFT_DELIVERY_20261224.md, make_draft42.py, claims, gate the WATCH text and the delivery, then the page FROM_MTR_FINAL_PACKAGE. Records for claims: records\\site241\\*.txt, records\\edits\\old_program_on_F_again.txt.
- C drive (owner 12-24 00:08): list written to T5\\cl1343_c_drive_20261224\\LEFT_MTR-WOMD-241_20261224.md (30.8 GB mine, 26.4 GB not needed). Delete NOTHING until the owner has nodded; then only my own rows; links only as links. Temporary things from now on in M\\scratch_1224 on D:.
'''
p.write_text(t,'utf-8',newline='\n')
q=M/'MEMORY.md'; s=q.read_text('utf-8'); a='CURRENT 12-23 22:09, read the LAST block: round CL1341 (first-read prep, second program version in first_read_final) half done, usage limit reached; ledger move runs by itself on 241; first read NOT approved, science lock stays'
assert s.count(a)==1
q.write_text(s.replace(a,'CURRENT 12-24 00:56, read the LAST block: round CL1341, program final and tested; label-free run on the 12 real ledgers starts and ends by itself on 241 (tmux cl1341free2, never a second one); then ONE delivery; first read NOT approved; C-drive list awaits the owner\'s nod, delete nothing before'),'utf-8',newline='\n')
(M/'temporary-output-on-d-drive.md').write_text('''---
name: temporary-output-on-d-drive
description: Owner 2026-12-24 - big temporary output goes to an own folder on D:, not to C:; what is left on C: is listed first and deleted only after the owner's nod
metadata:
  type: feedback
---

Write big temporary output (test folders, made-up data) to an own task folder on D:, not to the scratchpad on C:.

**Why:** on 2026-12-24 C: had 22 GB free of 301 GB; 30.8 GB of it was test data of the MTR WOMD session in its scratchpad. The owner asked who used it and that the user of the space clears it "定点" when done.
**How to apply:** at the end of a round list what is on C: (path, size, purpose, still needed), wait for the owner's nod, delete only the own rows; session records, other sessions' things and system or application files stay. See [[never-rewrite-delivered-files]], [[server-deletion-rule-cl1017-25]].
''','utf-8',newline='\n')
s=q.read_text('utf-8').rstrip('\n')+'\n- [Temporary output on D:, not C:](temporary-output-on-d-drive.md) — owner 12-24: list own leftovers on C:, delete only after a nod, only own rows\n'
q.write_text(s,'utf-8',newline='\n')
