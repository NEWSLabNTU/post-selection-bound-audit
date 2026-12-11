"""Write SHA256SUMS_CL471_CL565_PACKAGE_STOP_20261123.txt (exclusive create): the report and every file this delivery made: checks/s19_*,
the files of this round under remote/, checks/s18_rederive_agents_v2b.py and its records, and records/s19_* (files, and the files inside
records/s19_* directories).  Lists this task's own directories only."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
names = ['REPORT_CL471_CL565_PACKAGE_STOP_20261123.md', 'remote/start_v3_2_r4.sh', 'remote/release_hold_r4.sh', 'remote/watch_probe_v5_3.py',
         'remote/watch_v5_4.py', 'checks/s18_rederive_agents_v2b.py', 'records/s18_rederive_agents_2b.txt', 'records/s18_rederive_agents_v2b.sha256',
         'records/s18_rederive_agents_v1_v2b.diff']
names += sorted('checks/' + p.name for p in (H / 'checks').iterdir() if p.is_file() and p.name.startswith('s19_'))
for p in sorted((H / 'records').iterdir()):
    if not p.name.startswith('s19_'):
        continue
    if p.is_file():
        names.append('records/' + p.name)
    elif p.is_dir():
        names += [q.relative_to(H).as_posix() for q in sorted(p.rglob('*')) if q.is_file()]
lines = ['%s *%s' % (hashlib.sha256((H / n).read_bytes()).hexdigest(), n) for n in names]
with open(H / 'SHA256SUMS_CL471_CL565_PACKAGE_STOP_20261123.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('SUMS lines=%d' % len(lines))
