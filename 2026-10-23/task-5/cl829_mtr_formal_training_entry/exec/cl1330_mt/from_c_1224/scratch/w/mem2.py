from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md')
t = M.read_text('utf-8').rstrip('\n') + '''

## STATE 12-23 12:43 PC, stopped by the usage limit (read this block)
- All final PC tests passed on the merged programs (Q\\records\\final, programs digest fcb83a62). Origin of the taken-over files: records\\origin41.txt. Reading volume: records\\passes41.txt (285 GB label-free pass + 170 GB read per seed).
- 241 a03 (final programs): small scenarios right except expires, still running at 12:42; full size in the label-free pass since 12:34:43. a02: label-free pass 2115 s, peak 5.5 GB per seed; 06 being read since 12:25:17. Next look: site241\\s15_look_both.sh. S5 not slowed (97% CPU share 12:33 to 12:42).
- Last look wf_ae0244ca-93f (task wug081myl; repairs of edit20, facts of the delivery text) was started 12:41 and STOPPED by me at the limit; it can be resumed with resumeFromRunId.
- Delivery: text scratchpad w\\deliver\\body3.md (made by fill1.py from body2.md), claims by w\\deliver\\claims.py -> Q\\claims41.tsv. Open marks: CONCLUSION, TRIAL, OCERT, TOL, TOL_WHY, DRAFT, OPENLIST. Then make_draft41.py with the O_CERT digests, records\\check_draft41.py (output to records\\check_draft41.txt), copy to Q\\body41.md, assemble41.py, gate v6.
- O_CERT 13:50 look (bzt20g5ra, tag c3) needs the session alive; check link08prod\\ordercert07_collect07_c3.out and ordercert08_collect08_c3.out first. If they are not there, do that one look by hand.
'''
M.write_text(t, 'utf-8', newline='\n')
print('ok')
