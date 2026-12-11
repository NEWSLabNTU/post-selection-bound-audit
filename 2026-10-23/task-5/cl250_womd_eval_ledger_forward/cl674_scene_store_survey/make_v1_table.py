"""CL674: render the V1 per-shard table (one row per training shard) for the report from saved results only:
expected JSON r2 (CL211 row line, scenes, samples, config line, r1 and r2 expected names) and the two check results
(case_v_real_real.txt = r1, case_v_r2_real.txt = r2) for the observed kind of each name in converted_v2 (#117).
usage: python -I -B make_v1_table.py <expected r2 json> <r1 result> <r2 result> <new table md>
"""
import json
import pathlib
import sys

exp = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
r1 = json.JSONDecoder().raw_decode(pathlib.Path(sys.argv[2]).read_text(encoding='utf-8'))[0]
r2 = json.JSONDecoder().raw_decode(pathlib.Path(sys.argv[3]).read_text(encoding='utf-8'))[0]
out = pathlib.Path(sys.argv[4])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
k1 = {t['shard']: t for t in r1['V1_table']}
k2 = {t['shard']: t for t in r2['V1_table']}
rows = ['| 分片 | CL211 报告行 | 场景 | 样本 | CL213 运行配置 train_data_path 行 | 第一次期望名（配置路径） | 241 上该名 | r2 期望名（CL211 分片号） | 241 上该名 |',
        '|---|---:|---:|---:|---:|---|---|---|---|']
for shard, row in exp['training']['rows'].items():
    c = row['cl211']
    rows.append('| %s | %d | %d | %d | %s | `%s` | %s | `%s` | %s |' % (
        shard, c['line'], c['scenes'], c['samples'], ','.join(str(x) for x in row['config']['line']),
        row['expected_converted_v2_name_r1'], k1[shard]['observed_kind'] or '无', row['expected_converted_v2_name'],
        k2[shard]['observed_kind'] or '无'))
out.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('rows %d' % (len(rows) - 2))
