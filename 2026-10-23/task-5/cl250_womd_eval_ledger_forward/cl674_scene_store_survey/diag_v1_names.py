"""CL674 diagnostic for the V1 failure in records/case_v_real_real.txt, raw values only (no judgement, no fix):
names listed in converted_v2 on 241 (#117), shard numbers in the CL211 per-shard table, and the config train_data_path component
the frozen builder used as the expected name.
usage: python -I -B diag_v1_names.py <saved s01 output> <expected json> <new output file>
"""
import json
import pathlib
import sys

server, expected_path, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
listing = next(json.loads(s.partition(' ')[2]) for s in server.read_text(encoding='utf-8').splitlines()
               if s.startswith('CL674_DIR ') and '"dir": "/mnt/evo/thsxw/womd_train/converted_v2"' in s)
names = [e['name'] for e in listing['entries']]
kinds = sorted({e['kind'] for e in listing['entries']})
rows = json.loads(expected_path.read_text(encoding='utf-8'))['training']['rows']
cl211 = sorted(rows)
first = rows[cl211[0]]
lines = [
    'converted_v2 entries: %d; kinds %s; first five %s; last %s' % (len(names), kinds, names[:5], names[-1]),
    'CL211 table shard numbers: %d; first five %s' % (len(cl211), cl211[:5]),
    'converted_v2 names == CL211 shard numbers (as sets): %s; as sorted lists: %s' % (set(names) == set(cl211), sorted(names) == cl211),
    'frozen expected name for %s: %r (from config train_data_path %r, config line %s)' % (
        cl211[0], first['expected_converted_v2_name'], first['config']['train_data_path'], first['config']['line']),
    'config root_id for %s: %r; h5_dir %r' % (cl211[0], first['config']['root_id'], first['config']['h5_dir']),
    'any converted_v2 entry starting with "training-": %s' % any(n.startswith('training-') for n in names),
]
for row in lines:
    print(row)
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
