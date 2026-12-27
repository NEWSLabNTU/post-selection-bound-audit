"""The state of this seat after the S_donor column was put in: one block in the topic file, one line in the index."""
from pathlib import Path
m = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p = m / 'mtr-womd-codex-seat-takeover-20261222.md'
t = p.read_bytes().decode('utf-8')
old = '## STATE 12-24 16:50 PC (CURRENT)'
assert t.count(old) == 1
t = t.replace(old, '## STATE 12-24 16:50 PC (history)').rstrip('\n') + '''

## STATE 12-24 23:36 PC (CURRENT) — S_donor column is in, all small tests pass, WAITING for the mainline's word on "membership split", then the full-size run
- Order 22:43 in V\\records\\RULING_20261224_2243.txt (V = M\\first_read_s_donor, M = T5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt); owner's word "store" (T5\\cl1344_mtr_womd_s_donor_20261224\\OWNER_S_DONOR_STORE_20261224.txt 6209148d). Six points: change three files only; 统筹 asks 主线总表 whether the entered/left-six split needs grouped L (yes -> same change; the program list is fixed ONCE, after the answer); PC tests + 241 60 windows; full-size made-up run with the FINAL program (one seed to disk, joint with one passer); new candidate + old/new differences + list digest for the correction paper; cores 9,10,12,13,14,19,20,23; NDPNet's cores and folders untouched. First read NOT approved.
- Program now: list digest 33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497 (80 files; old 6915eaf0). New array F_statistics.Sdonor_choice = index in the DONOR window's menu, chosen with the RECEIVING window's predicted residual, -1 = no act. NOT the same as S_choice[donor].
- PC round sd2 77 outputs, all as asked (V\\records\\ROUND_sd2_all.txt); 241 round /mnt/evo/thsxw/cl1344_60_b14 all pass, 12 runs byte-equal to the delivered program but F_statistics (compared with b07, dress with b08; b07's dress never finished). Tests: donor_try45.py, with_without46.py, one_passes45.py, decision_try43.py; plan V\\ACCEPTANCE_PLAN_r5.md c7a20fb5.
- My tmux processes are in the login session group (user.slice/.../session-N.scope), systemd-oomd's kill setting does not cover them (241 #11485).
- **When the answer comes.** "No": nothing to change -> send V\\site241\\x03_full.sh (folder /home/thsxw/cl1344_full_a01, tmux -L cl1344full, about 1.5-2 h extrapolated; look with x05_look_full_group.sh). "Yes": add grouped cells in staged_r11 (raw_id of F_projection; projection39.py is bound by the registration page, never change it), check_records42, SHAPES42; rerun PC (all34.sh <new round>; ~17 min) and 241 (~14 min), then the full size.
- Then: make_candidate44.py (MSYS_NO_PATHCONV=1; tried, 6 open fields), delivery from N\\cand\\body_s_donor.md with fill_sd.py + make_walk42.py, gate v6, ONE delivery. Points for the correction paper are in that body, section 4.
- 23:07 the tunnel NEWSLAB442 said Connected but brought nothing back; hang up + redial of that entry alone helped (record net_tools\\records\\reconnect_20261224_231228_vpn442_only.txt).
'''
p.write_bytes(t.encode('utf-8'))
q = m / 'MEMORY.md'
rows = q.read_bytes().decode('utf-8').split('\n')
at = [i for i, x in enumerate(rows) if x.startswith('- [MTR WOMD executor seat, back from Codex 12-22 17:03]')]
assert len(at) == 1
rows[at[0]] = ('- [MTR WOMD executor seat, back from Codex 12-22 17:03](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT 12-24 23:36, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): '
               'S_donor column stored (program list 33a89aaf), PC and 241 60 windows pass; waiting for the mainline on the entered/left-six split, then full-size made-up run, new candidate, ONE delivery; first read NOT approved')
q.write_bytes('\n'.join(rows).encode('utf-8'))
print('line', at[0] + 1, len(t))
