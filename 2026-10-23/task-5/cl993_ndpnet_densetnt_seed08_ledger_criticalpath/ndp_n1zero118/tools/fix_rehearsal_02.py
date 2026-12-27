"""make_rehearsal_02.py from make_rehearsal.py: twelve two-window shards in place of six, so that shards are left at the yield and the second start has work. Nothing else."""
from pathlib import Path
H = Path(__file__).resolve().parent; a = (H / 'make_rehearsal.py').read_text(encoding='utf-8')
for x, y in (('six two-window shards', 'twelve two-window shards'), ('for k in range(6)]', 'for k in range(12)]'), ('$(seq -w 6 47)', '$(seq -w 12 47)'), ('Usage: make_rehearsal.py', 'Usage: make_rehearsal_02.py'), ('run again "must do what is left"; until_log " JOB_END " 2 100;', 'echo "== left before the second start"; ls $K/done | grep -c _s; run again "must do what is left"; until_log " JOB_END " 2 100; ls $K/done | grep -c _s;')): assert a.count(x) == 1, x; a = a.replace(x, y)
(H / 'make_rehearsal_02.py').open('xb').write(a.encode()); print('made')
