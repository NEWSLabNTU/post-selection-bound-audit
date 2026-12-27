from pathlib import Path
p=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md'); t=p.read_text('utf-8')
a='## STATE 12-24 12:11 PC (CURRENT)'; assert t.count(a)==1
t=t.replace(a,'## STATE 12-24 12:11 PC')
i=t.index('largest distance of the fits 1.5e-11 mm, features 2.8e-14, so the dispatched tolerances are in the draft')
t=t.replace('largest distance of the fits 1.5e-11 mm, features 2.8e-14, so the dispatched tolerances are in the draft','(corrected 12:30, see the next block)')
t=t.rstrip('\n')+'''

## STATE 12-24 12:36 PC (CURRENT) — 27 real findings applied, WATCH formally gated, delivery next
- **Unit trap:** the N6 threshold (and projection) is a sum of 30 frames in METRES; everything else in apart_mm is mm. Largest N6 distance 7.3e-12 m = 7.3e-9 mm, not below 1e-9 mm, so by supplement 01 section 3 the two tolerance fields stay OPEN (draft 2 now c652e29d..., EIGHT open fields); I recommend to keep 1e-7 / 1e-10. independent.py compares the bare numbers.
- WATCH final R\\WATCH_MTR_WOMD_FIRST_READ_20261224.md 25d05000... gate PASS (source R\\records\\edits\\WATCH_SOURCE_20261224.md); walked on 241 with these bytes: b12 26 of 26 (b11: 25 of 26, my own expected text form of the core list was wrong).
- Recheck workflow wf_2bd374f3-9bd (two readers) runs since 12:33. Then: make_delivery42 -> R\\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md, gate, make_page42 -> page, gate, tell the owner.
'''
p.write_text(t,'utf-8',newline='\n'); print('ok')
