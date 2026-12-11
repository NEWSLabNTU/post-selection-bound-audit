"""Write SHA256SUMS_CL471_FINAL_PACKAGE_20261123T143521.txt (exclusive create): the three FINAL_PACKAGE files (the last one is the delivery;
the two earlier ones are superseded and named in it), checks/s21_*, records/s21_* (files, and files inside records/s21_* directories)."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
names = ['FINAL_PACKAGE_CL471_20261123T143521.md', 'FINAL_PACKAGE_CL471_20261123T143357.md', 'FINAL_PACKAGE_CL471_20261123T1433.md']
names += sorted('checks/' + p.name for p in (H / 'checks').iterdir() if p.is_file() and p.name.startswith('s21_'))
for p in sorted((H / 'records').iterdir()):
    if not p.name.startswith('s21_'):
        continue
    if p.is_file():
        names.append('records/' + p.name)
    elif p.is_dir():
        names += [q.relative_to(H).as_posix() for q in sorted(p.rglob('*')) if q.is_file()]
lines = ['%s *%s' % (hashlib.sha256((H / n).read_bytes()).hexdigest(), n) for n in names]
with open(H / 'SHA256SUMS_CL471_FINAL_PACKAGE_20261123T143521.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('SUMS lines=%d' % len(lines))
