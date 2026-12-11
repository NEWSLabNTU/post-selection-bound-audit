"""CL470 file-size census: scandir/stat only, never open an input file.

SPEC is assembled from already available local frozen source/config/bindings.
"""
from pathlib import Path
import hashlib
import json
import os
import stat
import subprocess
import time

subprocess.run(['ionice', '-c2', '-n7', '-p', str(os.getpid())], check=True)
out_dir = Path(CENSUS_DIR)
assert out_dir.parent == Path('/home/thsxw/cl131/cl286_rehearsal241_02/engineering_priority')
out_dir.mkdir(parents=True, exist_ok=False)
deadline = time.monotonic() + 600
prior = Path('/proc/3456929')
while prior.exists():
    try:
        old = (prior / 'stat').read_text().rsplit(')', 1)[1].split()
    except FileNotFoundError:
        break
    if old[19] != '562613412' or old[0] == 'Z':
        break
    if time.monotonic() >= deadline:
        raise RuntimeError('prior metadata scan still active; no duplicate scan started')
    time.sleep(10)
started = time.time()
groups = []
all_names = set()
all_inodes = set()
errors = []
for spec in SPEC:
    directory = Path(spec['directory'])
    rows = []
    unexpected = []
    for entry in os.scandir(directory / 'w'):
        info = entry.stat(follow_symlinks=False)
        if not stat.S_ISREG(info.st_mode):
            errors.append(dict(path=entry.path, error='not regular file'))
            continue
        suffix = Path(entry.name).suffix
        if suffix not in spec['suffix_counts']:
            unexpected.append(dict(name=entry.name, bytes=info.st_size))
            continue
        key = (info.st_dev, info.st_ino)
        if entry.path in all_names or key in all_inodes:
            errors.append(dict(path=entry.path, error='duplicate path/inode'))
        all_names.add(entry.path)
        all_inodes.add(key)
        rows.append(dict(name=entry.name, bytes=info.st_size, suffix=suffix,
                         mtime_ns=info.st_mtime_ns, device=info.st_dev, inode=info.st_ino))
    counts = {suffix: sum(row['suffix'] == suffix for row in rows) for suffix in spec['suffix_counts']}
    if counts != spec['suffix_counts'] or unexpected:
        errors.append(dict(directory=str(directory), counts=counts, expected=spec['suffix_counts'], unexpected=unexpected))
    ancillary = []
    for name in spec['ancillary']:
        path = directory / name
        info = path.stat(follow_symlinks=False)
        if not stat.S_ISREG(info.st_mode):
            errors.append(dict(path=str(path), error='ancillary not regular'))
        ancillary.append(dict(name=name, bytes=info.st_size))
    rows.sort(key=lambda row: row['name'].encode('utf-8'))
    metadata_text = json.dumps(rows, sort_keys=True, separators=(',', ':')).encode()
    groups.append(dict(kind=spec['kind'], seed=spec.get('seed'), method=spec.get('method'),
                       amplitude_index=spec.get('amplitude_index'), directory=str(directory),
                       counts=counts, payload_file_count=len(rows),
                       payload_bytes=sum(row['bytes'] for row in rows),
                       bytes_by_suffix={suffix: sum(row['bytes'] for row in rows if row['suffix'] == suffix) for suffix in counts},
                       ancillary=ancillary, ancillary_bytes=sum(row['bytes'] for row in ancillary),
                       metadata_rows_sha256=hashlib.sha256(metadata_text).hexdigest()))
    (out_dir / ('group_%02d.json' % len(groups))).write_text(json.dumps(groups[-1])+'\n')
rosters = []
for path, multiplicity in ROSTERS:
    info = Path(path).stat(follow_symlinks=False)
    assert stat.S_ISREG(info.st_mode)
    rosters.append(dict(path=path, bytes=info.st_size, read_multiplicity=multiplicity))
shards = [group for group in groups if group['kind'] != 'cache']
output = dict(started_epoch=started, finished_epoch=time.time(), groups=groups, rosters=rosters,
              shard_bytes=sum(group['payload_bytes'] for group in shards),
              all_payload_bytes=sum(group['payload_bytes'] for group in groups),
              ancillary_bytes=sum(group['ancillary_bytes'] for group in groups),
              roster_unique_bytes=sum(row['bytes'] for row in rosters),
              input_content_bytes_read=0, errors=errors,
              scope='three formal ledgers, N1/N1b four amplitudes each seed, N2 two amplitudes each seed, shared cache and named index/header/roster file sizes')
output['unique_input_bytes'] = output['all_payload_bytes'] + output['ancillary_bytes'] + output['roster_unique_bytes']
output['approx_logical_read_bytes_two_pass_payloads'] = 2 * output['all_payload_bytes'] + output['ancillary_bytes'] + sum(row['bytes'] * row['read_multiplicity'] for row in rosters)
output['durable_output_directory'] = str(out_dir)
(out_dir / 'FINAL.json').write_text(json.dumps(output)+'\n')
print(json.dumps(output))
if errors:
    raise SystemExit(2)
