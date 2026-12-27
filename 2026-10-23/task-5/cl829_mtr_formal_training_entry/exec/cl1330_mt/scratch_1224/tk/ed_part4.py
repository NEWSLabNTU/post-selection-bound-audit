from pathlib import Path
p = Path('site241/z01_start.part'); t = p.read_bytes().decode('utf-8')
R = [('echo "run rc $? $(tail -1 full/run.txt) $(date +%T)"\n', 'echo "run rc $? $(tail -1 full/run.txt) $(date +%T)"\n'
      'R=$(basename "$(ls -d $B/run_* | tail -1)"); [ $B = $A/base ] && { nice -n 19 $P -B -s rehearsal/with_without50.py $B $B $R=run_01 > full/pairs.txt 2>&1; echo "pairs $R rc $? $(tail -1 full/pairs.txt) $(date +%T)"; }\n'),
     ('tmux -L cl1345b15 -f /dev/null new-session -d -s b15 ', 'tmux -L cl1345b16 -f /dev/null new-session -d -s b16 '),
     ('tmux -L cl1345b15 new-session -d -s full ', 'tmux -L cl1345b16 new-session -d -s full ')]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
t = t.replace('tmux -L cl1345b15 ls', 'tmux -L cl1345b16 ls')
assert 'b15' not in t.replace('cl1344_full_b15', '')
p.write_bytes(t.replace('cl1344_full_b15', 'cl1344_full_b16').encode('utf-8'))
