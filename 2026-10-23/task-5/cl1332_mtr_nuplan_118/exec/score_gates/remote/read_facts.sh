nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: every finished label-free result on one line, with the digest of the file it comes from
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import glob, hashlib, json, os
def show(tag, p, pick):
    if os.path.isfile(p) and os.path.getsize(p):
        b = open(p, 'rb').read()
        print(tag, hashlib.sha256(b).hexdigest(), json.dumps(pick(json.loads(b)), sort_keys=True), flush=True)
B = ('orders', 'informative', 'actions', 'windows', 'over_0_1mm', 'over_1mm', 'max_xy_mm', 'top1_changes', 'kept_changes', 'max_probability', 'base_differs_from_certificate', 'controls', 'controls_over_1mm', 'worker_rc', 'slot_parameters')
def b10(d):
    f = {k: d['facts'][k] for k in B}
    f['max_xy_mm'] = round(f['max_xy_mm'], 4)
    return dict(f, status=d['status'], seconds=d['seconds'], windows_over=len({r['window'] for r in d['over']}), over_listed=len(d['over']))
def cause(d):
    return dict(status=d['status'], rules=d['rules'], seconds=d['seconds'], worker_rc=d['worker_rc'], **{k: (round(v, 9) if isinstance(v, float) else v) for k, v in d['facts'].items()})
def rank(d):
    return {k: d[k] for k in ('status', 'actions', 'digest_differences', 'order_violations', 'controls', 'controls_refused', 'seconds')}
for s in ('06', '07'):
    show('RANK ' + s, 'rank_s%s.json' % s, rank)
    show('B10 ' + s, 'b10_s%s/SUMMARY.json' % s, b10)
    show('CAUSE ' + s, 'cause_r1/cause_s%s/SUMMARY.json' % s, cause)
    show('TIES ' + s, 'ties_r1/ties_s%s.json' % s, lambda d: {k: v for k, v in d.items() if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 400})
for f in sorted(glob.glob('index_*.out')):
    t = open(f).read().strip()
    if t: print('IDX', f, t[-260:])
for f in sorted(glob.glob('packing_s0?.out')) + sorted(glob.glob('receipts_s0?.out')):
    t = open(f).read().strip()
    if t: print('OUT', f, t[-700:])
EOF_P
cat local_r1/chain.log 2>/dev/null | cut -c1-300
grep -v smoke chain.log | tail -n 6 | cut -c1-300
echo FACTS_DONE
