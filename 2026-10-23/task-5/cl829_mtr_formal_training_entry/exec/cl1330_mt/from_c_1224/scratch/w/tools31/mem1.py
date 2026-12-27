from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
f = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = f.read_text('utf-8')
a = t.index('- Supplement 2 (projection S7 and item 12b')
b = t.index('- Local timer bhym01qkf looks')
t = t[:a] + '''- REPLY03 (22:11, 86210f04): supplement 1 ACCEPTED, staged route is the entry. Item 12b on F AND C; noise is a separate later read and does not block the main read (owner 12-11, CL1018: two reads per seed); per-action FDE out of the F and C journals; C-side other arms and 12a on C: write nothing until the owner decides.
- SUPP04 (22:23, 20ccf52c, owner said yes 22:21): five endpoint aggregates E, H, Hdel, W4, W2 _FDE (amendment 02 r5 of AutoBot), arm F; the per-window S0-minus-S number of REPLY03 is withdrawn.
- All three go in ONE delivery, aim 12-23 12:00; 08B and the O_CERTs go first. State 22:38: programs staged_r6, mtr_sink34, projection33, profile33, endpoint34, check_extra34, check_records34; plan r6, records\\r6 all pass; two independent reviews running (workflow wf_7808dd42-cd0); draft body35.md, claims35.tsv, assemble35.py. Next: fix findings under new names, rerun drive35, assemble, gate, send.
- Files to know: a version that ran is never edited (r3, r4, r5 kept); made-up runs in the scratchpad w\\ff6.
''' + t[b:]
f.write_text(t, 'utf-8', newline='\n')
i = M / 'MEMORY.md'
x = i.read_text('utf-8')
old = 'supplement 2 (projection S7 + 12b) in progress, aim 12-23 12:00'
assert x.count(old) == 1
i.write_text(x.replace(old, 'supplement 2 + REPLY03 + SUPP04 in ONE delivery (programs done 22:36, in review), aim 12-23 12:00'), 'utf-8', newline='\n')
