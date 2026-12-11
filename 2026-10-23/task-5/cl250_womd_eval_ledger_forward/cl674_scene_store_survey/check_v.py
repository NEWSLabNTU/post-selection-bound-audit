"""CL674 checks on a saved output of s01_list_scene_stores_241.sh and the expected JSON from build_expected.py.

  V1  training converted scenes: converted_v2 listed; every training row's expected one-level name present as a directory;
      missing and extra names printed. Root listing of /mnt/evo/thsxw/womd_train printed.
  V2  eval converted scenes: formal_v1/converted listed; the 20 expected shard names present as directories; dir count; extras.
  V5  df block: exactly 2 lines (header + one data line mounted on /mnt/evo); the data line parses into 6 fields.
  U1  converted_v1 is absent now (CL211 report lines 65 and 73 record its deletion).
  U2  per shard: CL211 table H5 SHA == config artifact_sha256 and CL211 samples == config h_count; sum of samples == the total
      in REPORT_CL211.md line 9 (read by this script).
usage: python -I -B check_v.py --server <saved s01 output> --expected <expected json> --out <new result file>
"""
import argparse
import json
import pathlib
import re
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
ap = argparse.ArgumentParser()
ap.add_argument('--server', required=True)
ap.add_argument('--expected', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
out = pathlib.Path(a.out)
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
lines, result = [], dict(server=a.server, expected=a.expected)


def emit(text):
    lines.append(text)
    print(text)


def check(prop, name, observed, expected, ok):
    result.setdefault('checks', []).append(dict(property=prop, name=name, observed=observed, expected=expected, ok=bool(ok)))
    emit('%s | %s | observed %s | expected %s | %s' % (prop, name, observed, expected, 'PASS' if ok else 'FAIL'))
    return bool(ok)


raw = pathlib.Path(a.server).read_text(encoding='utf-8').replace('\r', '').splitlines()
dirs, missing, errors = {}, set(), []
for s in raw:
    tag, _, body = s.partition(' ')
    if tag == 'CL674_DIR':
        item = json.loads(body)
        dirs[item['dir']] = item
    elif tag == 'CL674_MISSING':
        missing.add(json.loads(body)['dir'])
    elif tag == 'CL674_ERROR':
        errors.append(json.loads(body))
begin = next(i for i, s in enumerate(raw) if s.startswith('CL674_DF_BEGIN'))
end = next(i for i, s in enumerate(raw) if s == 'CL674_DF_END')
df_lines = raw[begin + 1:end]
expected = json.loads(pathlib.Path(a.expected).read_text(encoding='utf-8'))
emit('parsed: listed dirs %s; missing %s; errors %d; df lines %d' % (sorted(dirs), sorted(missing), len(errors), len(df_lines)))


def entries(path):
    return {e['name']: e['kind'] for e in dirs[path]['entries']} if path in dirs else None


# ---------------------------------------------------------------- V1
root = entries('/mnt/evo/thsxw/womd_train')
emit('V1 root /mnt/evo/thsxw/womd_train one level: %s' % (json.dumps(root, sort_keys=True) if root is not None else 'NOT LISTED'))
v2 = entries('/mnt/evo/thsxw/womd_train/converted_v2')
rows = expected['training']['rows']
ok1 = [check('V1', 'converted_v2 listed (not missing)', v2 is not None, True, v2 is not None)]
table = []
for shard, row in rows.items():
    name = row.get('expected_converted_v2_name')
    kind = (v2 or {}).get(name)
    table.append(dict(shard=shard, expected_name=name, observed_kind=kind, cl211_line=row.get('cl211', {}).get('line'),
                      config_line=row.get('config', {}).get('line')))
absent = [t for t in table if t['observed_kind'] != 'dir']
ok1.append(check('V1', 'training rows whose expected name is a directory in converted_v2', len(table) - len(absent), len(table), not absent))
for t in absent[:10]:
    emit('V1 row not found: %s' % json.dumps(t))
extra = sorted(set(v2 or {}) - {t['expected_name'] for t in table})
emit('V1 names in converted_v2 not in the table (%d): %s' % (len(extra), extra))
result['V1'] = all(ok1)
result['V1_table'] = table
result['V1_extra'] = extra

# ---------------------------------------------------------------- V2
conv = entries('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
formal = entries('/mnt/evo/thsxw/womd_eval/formal_v1')
emit('V2 root /mnt/evo/thsxw/womd_eval/formal_v1 one level: %s' % (json.dumps(formal, sort_keys=True) if formal is not None else 'NOT LISTED'))
want = expected['eval']['expected_converted_names']
ok2 = [check('V2', 'formal_v1/converted listed (not missing)', conv is not None, True, conv is not None)]
found = [n for n in want if (conv or {}).get(n) == 'dir']
ok2.append(check('V2', 'expected eval shard names present as directories', len(found), len(want), len(found) == len(want)))
emit('V2 expected names not found: %s' % sorted(set(want) - set(found)))
dir_count = sum(1 for k in (conv or {}).values() if k == 'dir')
emit('V2 directory entries in converted: %d; all entries: %d; extras: %s' % (dir_count, len(conv or {}), sorted(set(conv or {}) - set(want))))
result['V2'] = all(ok2)
result['V2_dir_count'] = dir_count

# ---------------------------------------------------------------- V5
ok5 = [check('V5', 'df lines between markers', len(df_lines), 2, len(df_lines) == 2)]
fields = df_lines[-1].split() if df_lines else []
ok5.append(check('V5', 'df header starts with Filesystem', df_lines[0].split()[:1] if df_lines else None, ['Filesystem'],
                 bool(df_lines) and df_lines[0].startswith('Filesystem')))
ok5.append(check('V5', 'df data line: 6 fields, mounted on /mnt/evo', [len(fields), fields[-1] if fields else None], [6, '/mnt/evo'],
                 len(fields) == 6 and fields[-1] == '/mnt/evo'))
if len(fields) == 6:
    result['df'] = dict(filesystem=fields[0], blocks_1b=int(fields[1]), used=int(fields[2]), available=int(fields[3]), use=fields[4], mount=fields[5])
    emit('V5 df: %s' % json.dumps(result['df']))
result['V5'] = all(ok5)

# ---------------------------------------------------------------- U1
result['U1'] = check('U1', 'converted_v1 absent (CL211 lines 65, 73 record its deletion)',
                     '/mnt/evo/thsxw/womd_train/converted_v1' in missing, True, '/mnt/evo/thsxw/womd_train/converted_v1' in missing)

# ---------------------------------------------------------------- U2
pairs = [(s, r) for s, r in rows.items() if 'cl211' in r and 'config' in r]
sha_diff = [s for s, r in pairs if r['cl211']['h5_sha256'] != r['config']['artifact_sha256']]
count_diff = [s for s, r in pairs if r['cl211']['samples'] != r['config']['h_count']]
line9 = (T5/'cl211_womd_train_repilot'/'REPORT_CL211.md').read_text(encoding='utf-8').splitlines()[8]
total = int(re.search(r'样本 ([\d,]+)', line9).group(1).replace(',', ''))
okU2 = [check('U2', 'shards in both CL211 table and running config', len(pairs), len(rows), len(pairs) == len(rows)),
        check('U2', 'CL211 H5 SHA != config artifact_sha256', len(sha_diff), 0, not sha_diff),
        check('U2', 'CL211 samples != config h_count', len(count_diff), 0, not count_diff),
        check('U2', 'sum of CL211 per-shard samples == REPORT_CL211.md line 9 total', sum(r['cl211']['samples'] for _, r in pairs), total,
              sum(r['cl211']['samples'] for _, r in pairs) == total)]
result['U2'] = all(okU2)
result['missing_dirs'] = sorted(missing)
result['errors'] = errors
for prop in ('V1', 'V2', 'V5', 'U1', 'U2'):
    emit('RESULT %s %s' % (prop, 'PASS' if result[prop] else 'FAIL'))
out.write_text(json.dumps(result, sort_keys=True, indent=1, ensure_ascii=False) + '\n' + '\n'.join(lines) + '\n', encoding='utf-8')
