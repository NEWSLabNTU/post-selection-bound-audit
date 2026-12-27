nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2 || exit 2
for r in r1 r2; do echo "== $r"; tail -n 2 writeback_$r/run.log; sha256sum writeback_$r/s07/ROWS.jsonl writeback_$r/s07/SUMMARY.json; cat writeback_$r/s07.err | tail -n 2 | cut -c1-200; done
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOP'
import collections, json
a, b = (json.load(open('writeback_%s/s07/SUMMARY.json' % r)) for r in ('r1', 'r2'))
keep = ('gate', 'windows', 'complete', 'replacements', 'over_1mm', 'over_tolerance', 'top1_changes', 'kept_changes', 'max_xy_mm', 'median_xy_mm', 'max_probability', 'unchanged_inputs', 'unchanged_inputs_over_1mm', 'unchanged_inputs_max_mm', 'labels_read', 'seconds')
print('WB07 r1', json.dumps({k: a[k] for k in keep}, sort_keys=True))
print('WB07 r2', json.dumps({k: b[k] for k in keep}, sort_keys=True))
print('WB07 same numbers in both runs', all(a[k] == b[k] for k in keep if k != 'seconds') and a['slots'] == b['slots'])
o = b['order_reading']
for k, v in o.items():
    print('READING', k, json.dumps(v, sort_keys=True))
print('WORST', json.dumps(b['worst'], sort_keys=True))
rows = [json.loads(x) for x in open('writeback_r2/s07/ROWS.jsonl')]
sw = [r for r in rows if r['kind'] == 2 and not r['top1_same']]
print('SWITCHED_BY_WINDOW', json.dumps(sorted(collections.Counter(r['window'][:10] for r in sw).items(), key=lambda x: -x[1])))
print('SWITCHED_BY_SLOT', json.dumps(sorted(collections.Counter(r['slot'] for r in sw).items())))
print('SWITCHED_LARGEST', json.dumps(sorted(((round(r['scored_mean_mm'], 1), r['window'][:10], r['slot'], r['candidate'], r['first_choice']) for r in sw), reverse=True)[:12]))
r = [x for x in rows if x['kind'] == 2]
print('REPLACEMENT_KINDS', json.dumps(dict(total=len(rows), replacements=len(r), scored_over_1mm=sum(x['scored_mean_mm'] > 1 for x in r), scored_over_10mm=sum(x['scored_mean_mm'] > 10 for x in r), windows_any_over_1mm=len({x['window'] for x in r if x['scored_mean_mm'] > 1}), windows_with_replacements=len({x['window'] for x in r}))))
EOP
echo READWB_END
