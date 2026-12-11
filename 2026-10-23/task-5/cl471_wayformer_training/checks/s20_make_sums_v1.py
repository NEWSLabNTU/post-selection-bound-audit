"""Write SHA256SUMS_CL471_CL580_RELEASE_R5_STOP_20261123.txt (exclusive create): the report, remote/release_hold_r5.sh, checks/s20_*,
records/s20_* (files, and the files inside records/s20_* directories).  Lists this task's own directories only."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
names = ['REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md', 'remote/release_hold_r5.sh']
names += sorted('checks/' + p.name for p in (H / 'checks').iterdir() if p.is_file() and p.name.startswith('s20_'))
for p in sorted((H / 'records').iterdir()):
    if not p.name.startswith('s20_'):
        continue
    if p.is_file():
        names.append('records/' + p.name)
    elif p.is_dir():
        names += [q.relative_to(H).as_posix() for q in sorted(p.rglob('*')) if q.is_file()]
lines = ['%s *%s' % (hashlib.sha256((H / n).read_bytes()).hexdigest(), n) for n in names]
with open(H / 'SHA256SUMS_CL471_CL580_RELEASE_R5_STOP_20261123.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('SUMS lines=%d' % len(lines))
