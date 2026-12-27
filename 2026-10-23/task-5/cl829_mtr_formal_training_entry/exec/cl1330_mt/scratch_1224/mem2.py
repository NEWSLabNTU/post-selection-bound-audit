from pathlib import Path
D=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p=D/'mtr-womd-codex-seat-takeover-20261222.md'; t=p.read_text('utf-8')
i=t.index('## STATE 12-24 12:36 PC (CURRENT)')
t=t[:i]+'''## STATE 12-24 12:42 PC (CURRENT) — round CL1341 DELIVERED, nothing runs, waiting for the owner
- Delivery R\\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md 5cc83166... gate PASS; page for the mainline T5\\cl_mainline_mtr_first_read_20261223\\FROM_MTR_FINAL_PACKAGE_20261224.md b96f5807... PASS; WATCH second version R\\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md 64a58789... PASS (first version in records\\edits\\before_recheck; same commands). Never rewrite any of them.
- **Unit trap:** the N6 threshold (and projection) is a sum of 30 frames in METRES; everything else in apart_mm is mm. Largest N6 distance 7.3e-12 m = 7.3e-9 mm, not below 1e-9 mm, so by supplement 01 section 3 the two tolerance fields stay OPEN (draft 2 c652e29d..., EIGHT open fields). I recommend 1e-7 / 1e-10, not tighter: in the real read a distance above the tolerance comes with labels open and F_product not sealed, so that seed is probably lost.
- 241 walk with the first version of WATCH: b12 26 of 26 (b11 25 of 26, my own expected text form of the core list was wrong). My cores on 241: 9,10,12,13,14,19,20,23 only.
- Waiting for: (1) the mainline's tolerance; (2) the owner on my three extra limits of the answers (refused label digest -> my session gives no stage; finish twice then report; under 5 GB no word); (3) a wide validity period (pass took 9.28 h, its own release had 72 h); (4) the owner's "删" -> run M\\c_drive\\delete_c_1224.py ONCE in background (`<python> -B -X utf8 delete_c_1224.py delete 6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91 <file with only 删>`). First read NOT approved.
'''
p.write_text(t,'utf-8',newline='\n')
m=D/'MEMORY.md'; s=m.read_text('utf-8'); a=[l for l in s.splitlines() if 'mtr-womd-codex-seat-takeover-20261222.md' in l]; assert len(a)==1
b='- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-24 12:42, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): round CL1341 DELIVERED (5cc83166, page b96f5807), label-free run ended, nothing runs; first read NOT approved; tolerance fields open for the mainline; C-drive deletion script ready, runs once only after the owner\'s "删"'
m.write_text(s.replace(a[0],b),'utf-8',newline='\n'); print('ok')
