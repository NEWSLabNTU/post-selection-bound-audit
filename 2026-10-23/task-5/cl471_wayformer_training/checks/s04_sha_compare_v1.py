"""CL471 supplement 04: deployed SHAs (from the 142 record) against the local files cited in the report."""
import hashlib, pathlib, re
H = pathlib.Path(__file__).resolve().parent.parent
n = bad = 0
for sha, name in re.findall(r'^([0-9a-f]{64})  (\S+)$', (H / 'records/s04_preconditions_142_v1.txt').read_text(encoding='utf-8'), re.M):
    local = H / name if name.startswith('entry/') else H / 'remote' / name.split('/')[-1]
    got = hashlib.sha256(local.read_bytes()).hexdigest()
    n += 1
    bad += got != sha
    print('SAME' if got == sha else 'DIFFERENT', sha[:8], name, '<->', local.relative_to(H).as_posix())
print('compared', n, 'different', bad)
