"""CL1017-16 acceptance row X3: a tmux-started program keeps logging after the SSH call that started it has ended.
Usage: <python> -B check_x3_s16.py <out (new)>
For C1 and C4 (133): PC_END of the start record vs the last log line in collect133_reh_01.txt for that log."""
import datetime, re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[2] / 'n0_entry/records'
col = (R / 'collect133_reh_01.txt').read_text(encoding='utf-8')
out = []
for t in ('C1', 'C4'):
    end = datetime.datetime.fromisoformat(re.search(r'^PC_END (\S+) EXIT', (R / f'start133_reh_{t}.txt').read_text(encoding='utf-8'), re.M).group(1))
    block = re.search(r'^=== LOG %s\n(.*?)(?=^=== )' % t, col, re.S | re.M).group(1)
    last = datetime.datetime.fromisoformat([x for x in block.splitlines() if re.match(r'^\d{4}-', x)][-1].split()[0])
    good = last > end
    out.append(f'{"PASS" if good else "FAIL"} X3 {t}: start call ended {end.isoformat()}, last log line {last.isoformat()} ({(last - end).total_seconds():.1f} s later)')
out.append('RESULT ' + ('PASS' if all(x.startswith('PASS') for x in out) else 'FAIL'))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
