from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md')
t = M.read_text('utf-8')
t = t.rstrip('\n') + '''

## STATE 12-23 12:36 PC (read this block)
- First-read parent: all three review rounds are in and repaired. `exec\\cl1330_mt\\first_read_parent\\code` and `rehearsal` are FINAL since 12:30 (records\\merge41.txt, edits 10-22). Last test run from there: records\\final41.sh streams a, b, c, outputs in records\\final.
- 241: trial a02 (older programs) full size running since 11:50, 06 reading since 12:25; trial a03 (FINAL programs, folder cl829_mtr_first_read_trial_a03, tmux -L mtrfrA03) started 12:32, full size since 12:33. Look with site241\\s10_look_full.sh (a02), s13_look_a03.sh, s14_look_full_a03.sh. Never start a third. S5 of 科研（11） not slowed (CPU share 95-98%).
- Next: 13:50 O_CERT look runs by itself (shell bzt20g5ra, tag c3), check with tail08\\intake\\receive_tail.py; then make_draft41.py, body41.md (draft in scratchpad w\\deliver\\body2.md), claims41.tsv, assemble41.py, gate v6, ONE delivery DELIVERY_FIRST_READ_PARENT_MTR_20261223.md, target 17:00, latest 19:00.
- Signed page digest 6d87b6c7 goes into the release draft only, never into a program. First read NOT approved.
'''
M.write_text(t, 'utf-8', newline='\n')
print('ok')
