"""The state of this seat on 12-25 11:36: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-24 23:36 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-24 23:36 PC (history)').rstrip('\n') + '''

## STATE 12-25 11:36 PC (CURRENT) — post-label stop table being written, three runs on 241, ONE delivery outstanding
- Three requests, verbatim in V\\records\\RULING_20261225_TIES.txt, _SUPPLEMENT.txt, _RESPONSE_TABLE.txt. A+B: a table of every check that can stop a seed / the run / the joint after labels are opened (six columns, four special places), in the same delivery as the S_donor change; 统筹 must pass it before the owner signs the correction paper. C: model response table, MTR part, AFTER the delivery, before the first read if in time; results only to 主线总表（二）, per-window table stays on 241; computing code = 科研（11）'s file (path will be given), I write only the reader.
- Membership split: mainline said counts only, projection39.py untouched. Program stays at list 33a89aaf unless the stop table leads to a change (my one proposal: two lines of staged_r11.py:522-523 so that a fault of the supplement leaves the main table; tried in scratch only, V\\records\\stops47\\ISOLATION_TRY.txt).
- Files: V\\records\\stops47 (STOPS_LONG.md, STOPS_FINAL.tsv, short47.py, TIE_WORDS.txt, many48_*.txt, hostile*.txt, read_many.py); draft = N\\cand\\body_1225.md + sec2.md + parts_1225.md + fill_1225.py -> make_walk42.py -> N\\walk\\columns.py -> gate v6. Trial pages N\\cand\\try\\t*.md. Candidate V\\RELEASE_CANDIDATE_MTR_WOMD_20261225.json a80f772e.
- 241: /home/thsxw/cl1344_stops_a01 (tmux -L cl1344stops: many48 15 made-up truths x 3 seeds on the real ledgers, chain48 whole read on the real ledgers with a made-up truth), /home/thsxw/cl1344_full_a01 (tmux -L cl1344full, waits for MANY_DONE, then the full-size made-up run). Look: V\\site241\\y05_results.sh, few times; lay out with read_many.py.
- Response table reader: M\\response_table\\read_mtr.py + test (passes on made-up ledgers).
- First read NOT approved.
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = ('- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-25 11:36, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): '
               'table of post-label stops + S_donor delivery being written, two runs on 241; then the model response table (reader ready); first read NOT approved')
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1, len(t))
