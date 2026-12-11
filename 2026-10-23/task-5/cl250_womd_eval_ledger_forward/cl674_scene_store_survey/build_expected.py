"""CL674: expected values read from the line's records (never typed in), written to one JSON file.

  training  per shard: CL211 report per-shard table row (REPORT_CL211.md lines ~99-198: shard, scenes, I, T, samples, cache bytes,
            H5 SHA, file_list SHA, with its line number) joined with the CL213 running config train_roots entry
            (restart_v2/config_actual_20261006.json, SHA 9dd4e6ea...: root_id, train_data_path, h5_dir, h_count, artifact_sha256,
            with the line number of its train_data_path). Expected one-level name under converted_v2 = the path component after
            'converted_v2/' in train_data_path. Also: the 20261007 running config's train_data_path list, for comparison.
  eval      shard numbers from convert_shards_cl250.py line 25 (SHARDS), directory name format from line 36 ('%05d').
usage: python -I -B build_expected.py <new output json>
"""
import hashlib
import json
import pathlib
import re
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
CL211 = T5/'cl211_womd_train_repilot'/'REPORT_CL211.md'
CFG06 = T5/'cl213_womd_training'/'restart_v2'/'config_actual_20261006.json'
CFG07 = T5/'cl213_womd_training'/'restart_v2'/'config_actual_20261007.json'
CONVERT = T5/'cl250_womd_eval_ledger_forward'/'convert_shards_cl250.py'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


rows = {}
row_re = re.compile(r'^\| (\d{5}) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| `([0-9a-f]{64})` \| `([0-9a-f]{64})` \|$')
for number, line in enumerate(CL211.read_text(encoding='utf-8').splitlines(), 1):
    m = row_re.match(line)
    if m:
        shard = m.group(1)
        assert shard not in rows, shard
        rows[shard] = dict(cl211=dict(line=number, scenes=int(m.group(2)), I=int(m.group(3)), T=int(m.group(4)),
                                      samples=int(m.group(5)), cache_bytes=int(m.group(6)), h5_sha256=m.group(7),
                                      file_list_sha256=m.group(8)))


def roots(path):
    text = path.read_text(encoding='utf-8')
    value = json.loads(text)['fields']['train_roots']['value']
    lines = text.splitlines()
    found = []
    for index, root in enumerate(value):
        target = '"train_data_path": "%s"' % root['train_data_path']
        numbers = [n for n, s in enumerate(lines, 1) if target in s]
        found.append(dict(index=index, line=numbers, **root))
    return found


r06, r07 = roots(CFG06), roots(CFG07)
config_only = []
for root in r06:
    m = re.search(r'/converted_v2/([^/]+)/', root['train_data_path'])
    shard = re.fullmatch(r'training-(\d{5})', root['root_id']).group(1)
    entry = rows.setdefault(shard, {})
    if 'cl211' not in entry:
        config_only.append(shard)
    entry['config'] = dict(index=root['index'], line=root['line'], root_id=root['root_id'], train_data_path=root['train_data_path'],
                           h5_dir=root['h5_dir'], h_count=root['h_count'], artifact_sha256=root['artifact_sha256'])
    entry['expected_converted_v2_name'] = m.group(1) if m else None

convert_lines = CONVERT.read_text(encoding='utf-8').splitlines()
shards = [int(x) for x in re.fullmatch(r'SHARDS = \[([0-9,]+)\]', convert_lines[24]).group(1).split(',')]
fmt = re.search(r"\('(%05d)'%number\)", convert_lines[35]).group(1)
result = dict(
    sources={str(p): sha(p) for p in (CL211, CFG06, CFG07, CONVERT)},
    training=dict(rows=dict(sorted(rows.items())), cl211_rows=sum(1 for r in rows.values() if 'cl211' in r),
                  config_roots=len(r06), config_only_shards=config_only,
                  cl211_only_shards=sorted(s for s, r in rows.items() if 'config' not in r),
                  config_07_train_data_paths_equal_06=[r['train_data_path'] for r in r06] == [r['train_data_path'] for r in r07]),
    eval=dict(source_line_25=convert_lines[24], source_line_36=convert_lines[35].strip(), shards=shards,
              expected_converted_names=[fmt % s for s in shards]),
)
out.write_text(json.dumps(result, indent=1, sort_keys=True) + '\n', encoding='utf-8')
print('training rows %d (CL211 rows %d, config roots %d, config-only %s, CL211-only %s, 07 paths equal 06: %s); eval shards %d'
      % (len(rows), result['training']['cl211_rows'], len(r06), config_only, result['training']['cl211_only_shards'],
         result['training']['config_07_train_data_paths_equal_06'], len(shards)))
