"""Write SHA256SUMS_CL471_CL555_PACKAGE_STOP_20261123.txt (exclusive create): the report, its check, and every file this delivery made:
checks/s18_*, the four new remote files, records/s18_* (files, and the files inside records/s18_* directories, one level as the runs wrote
them, plus the drill's scratch directory).  Lists this task's own directories only; nothing is opened outside them."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
names = ['REPORT_CL471_CL555_PACKAGE_STOP_20261123.md', 'remote/start_v3_2_r3.sh', 'remote/release_hold_r3.sh',
         'remote/watch_probe_v5_2.py', 'remote/watch_v5_3.py']
names += sorted('checks/' + p.name for p in (H / 'checks').iterdir() if p.is_file() and p.name.startswith('s18_'))
for p in sorted((H / 'records').iterdir()):
    if not p.name.startswith('s18_'):
        continue
    if p.is_file():
        names.append('records/' + p.name)
    elif p.is_dir():
        for q in sorted(p.rglob('*')):
            if q.is_file():
                names.append(q.relative_to(H).as_posix())
lines = ['%s *%s' % (hashlib.sha256((H / n).read_bytes()).hexdigest(), n) for n in names]
with open(H / 'SHA256SUMS_CL471_CL555_PACKAGE_STOP_20261123.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('SUMS lines=%d' % len(lines))
