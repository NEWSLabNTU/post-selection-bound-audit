from pathlib import Path
M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_text('utf-8')
t = t.replace('## STATE 12-23 11:21 PC (LAST block, read this one)', '## STATE 12-23 11:21 PC').replace('## STATE 12-23 10:25 PC (LAST block, read this one)', '## STATE 12-23 10:25 PC')
t = t.rstrip('\n') + '''

## STATE 12-23 11:50 PC (LAST block, read this one)
- Registration pages SIGNED 11:33 (record T5\\cl1340_signatures_womd_pages 082df4f1): MTR page 6d87b6c7... = cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md; owner says the digest may now be filled in. records\\page01.txt: the page names projection39 and endpoint40 (right). It goes into the release file or template only, never into a program. No first read released.
- Reviews 1 to 4 of wf_e8b425a8-030 are back, all real findings fixed by records\\edit10.py ... edit15.py; candidate = scratchpad w\\next5 (NOT yet copied into Q\\code). The 5th (evidence) still runs. Second look at the changes: workflow wf_9fc9fcbd-fe0 (task weovqr1qb).
- New in the candidate: the label-free pass runs the whole stage on a truth made from the forecasts with a tenth of the tolerance; 'accept' where one analysis never succeeds; STATE + 'close'; period asked only until the first access; .USED mark; object kinds and annotation form checked.
- 241 trial a02 (candidate next5) started 11:47:28 in tmux -L mtrfrA02, folder /home/thsxw/cl829_mtr_first_read_trial_a02 (wrapper #11083 placed, #11084 started): 60 windows, then by itself full size plus the fault cases. Look with a script like site241\\s06_look_a02.sh (probe/ and full/). Do not start a second one.
- Unannotated windows: with the one-line change in fit29/main.py line 43 the rule 'no_label_rows' runs (w\\next5_none, plain 14 of 14); needs the owner's ruling since that program is accepted.
'''
p.write_text(t, 'utf-8', newline='\n')
i = M / 'MEMORY.md'
s = i.read_text('utf-8')
a = 'now writing the first-read parent, store and release check (exec\\cl1330_mt\\first_read_parent), due 17:00 to 19:00 with one 241 trial;'
assert s.count(a) == 1
i.write_text(s.replace(a, 'registration page 6d87b6c7 signed 11:33; first-read parent, store and release check (exec\\cl1330_mt\\first_read_parent) due 17:00 to 19:00, 241 trial a02 running since 11:47;'), 'utf-8', newline='\n')
print('ok')
