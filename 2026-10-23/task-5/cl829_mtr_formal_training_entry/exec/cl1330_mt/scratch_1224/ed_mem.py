from pathlib import Path
D=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory'); p=D/'mtr-womd-codex-seat-takeover-20261222.md'; t=p.read_text('utf-8')
t=t.replace('## STATE 12-24 00:56 PC (CURRENT, read this block) — round CL1341','## STATE 12-24 00:56 PC (superseded by the next block) — round CL1341',1).rstrip('\n')+'''

## STATE 12-24 02:16 PC (CURRENT, read this block) — round CL1341, still ONE delivery owed
Paths: E = T5\\cl829_mtr_formal_training_entry\\exec; M = E\\cl1330_mt; R = M\\first_read_final; N = M\\scratch_1224.
- Owner 01:08 (R\\records\\RULING_20261224_0108.txt): windows off the time grid only counted; a read that fails by chance is repeated inside the same access; retry count goes into access log and delivery; C drive: delete once, only after the script has been read and the owner answered "删", together with the delivery.
- Program changed once more (e35-e38: every asking for a label file counted at once). FINAL list digest 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76, 80 files. PC: 74 tests clean (records\\final32). 241: b07+b08, 31 cases, all rc 0 (02:02).
- 241 label-free pass is the FOURTH folder: tmux cl1341free4, /home/thsxw/mtr_womd_label_free_4 (RELEASE a3017e9a..., valid 72 h from 12-24 01:58), code /home/thsxw/mtr_womd_first_read_4/code. It starts by itself when the 8th ledger is accepted and gives way to S5 (owner expects S5 to end 10:40-12:50; the pass ends 2.5-3 h later). _2 and _3 are superseded and end by themselves with rc 10. Never start a second one.
- PC waiter: R\\dress\\wait_night_r3.sh (every 40 min; night_log.txt). If gone: one look with R\\dress\\w18_night241.sh.
- When chain.txt says FINISHED rc 0: f04_fetch_dress.sh -> unpack_dress.py -> dress_numbers.py; fill {{DRESS_LINE}} {{APART_LINE}} {{DRESS}} {{TRANSFER}} in R\\DRAFT_DELIVERY_20261224.md; make_draft42.py; make_delivery42.py (claims + file table) for WATCH and delivery; gate v6 both; then the page FROM_MTR_FINAL_PACKAGE_<date> in T5\\cl_mainline_mtr_first_read_20261223.
- C drive: script M\\c_drive\\delete_c_1224.py 6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91 (77 cases clean, NEVER run on the real list, not even check); list r2 5c570b6f in T5\\cl1343_c_drive_20261224; evidence copied to M\\from_c_1224 and from_c_1224_b (keep both, and scratch_1223/1224). Run once in background only after "删".
'''
p.write_text(t,'utf-8',newline='\n')
q=D/'MEMORY.md'; m=q.read_text('utf-8')
a="CURRENT 12-24 00:56, read the LAST block: round CL1341, program final and tested; label-free run on the 12 real ledgers starts and ends by itself on 241 (tmux cl1341free2, never a second one); then ONE delivery; first read NOT approved; C-drive list awaits the owner's nod, delete nothing before"
assert m.count(a)==1
m=m.replace(a,"CURRENT 12-24 02:16, read the LAST block: round CL1341, final program 6915eaf0; label-free run starts and ends by itself on 241 (tmux cl1341free4, never a second one); then ONE delivery; first read NOT approved; C-drive deletion script ready, runs once only after the owner's \"删\"")
q.write_text(m,'utf-8',newline='\n')
