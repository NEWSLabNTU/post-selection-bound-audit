# CL471 pre-launch audit on 142, read-only (CPU only; writes nothing on the server; prints no future/label value).
nvidia-smi -L >/dev/null
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import glob, json, os, pickle, sys, warnings
warnings.filterwarnings('ignore')
STEPS_PER_EPOCH, EPOCHS, N = 5515, 150, 705832
STEPS = STEPS_PER_EPOCH * EPOCHS
dump = lambda o: len((json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode())
def digits_sum(lo, hi):  # total decimal digits of the integers lo..hi-1
    t, d = 0, 1
    while 10 ** (d - 1) < hi or d == 1:
        a, b = max(lo, 0 if d == 1 else 10 ** (d - 1)), min(hi, 10 ** d)
        if b > a:
            t += (b - a) * d
        d += 1
    return t

print('== A. small-file bytes: gate2b (300 steps) and projection to the formal run')
root = '/tmp3/thsxw_wf/gates/gate2b_s1_pin'
rd = glob.glob(root + '/runs/*/')[0]
cfg = json.load(open('/home/thsxw/wf_train/configs/gate2b_s1_pin.json'))['fields']
reserve = cfg['budget_log_reserve_bytes']['value']
reservation = cfg['budget_reservation_bytes']['value']
sizes = {os.path.relpath(p, root): os.path.getsize(p) for p in glob.glob(root + '/**/*', recursive=True) if os.path.isfile(p)}
for k, v in sorted(sizes.items()):
    print('file', k, v)
def rows(name):
    return [json.loads(l) for l in open(rd + name)]
proj = {}
# step log: one representative row re-serialized with mid-range values of epoch, batch_idx and global_step
r = rows('step_log_rank0.jsonl')[200]
check = os.path.getsize(rd + 'step_log_rank0.jsonl'), sum(dump(x) for x in rows('step_log_rank0.jsonl'))
print('serializer_check step_log actual,reserialized', check)
s = dict(r, epoch=100, batch_idx=2500, global_step=400000)
proj['step_log'] = dump(s) * STEPS
t = rows('timing_rank0.jsonl')[200]
proj['timing'] = dump(dict(t, epoch=100, batch_idx=2500, end_s=2300000.123456789)) * STEPS
e = rows('exposure_rank0.jsonl')[200]
base = dump(dict(e, epoch=100, batch_idx=2500, global_step=400000, indices=[]))
proj['exposure'] = STEPS * base + EPOCHS * (digits_sum(0, N) + N - STEPS_PER_EPOCH)
man = os.path.getsize(rd + 'sample_manifest.jsonl')
proj['sample_manifest'] = man * N // 15772
bl = rows('budget_log.jsonl')
proj['budget_log'] = (max(dump(x) for x in bl) + 100) * 3 * EPOCHS
proj['lineage'] = 1500 * EPOCHS
proj['events_records_dirs'] = 4 << 20
total = sum(proj.values())
for k, v in proj.items():
    print('projected', k, v)
print('LOG_RESERVE', reserve, 'PROJECTED_TOTAL', total, 'RATIO', round(total / reserve, 4), 'RESULT', 'EXCEEDS' if total > reserve else 'FITS')
per_epoch = (total - proj['sample_manifest']) / EPOCHS
print('reserve reached at about epoch', round((reserve - proj['sample_manifest']) / per_epoch, 1), 'of', EPOCHS)
ck = max(os.path.getsize(p) for p in glob.glob(root + '/checkpoints/*.ckpt'))
print('checkpoint max bytes', ck, 'save_limit', cfg['budget_save_hard_limit_bytes']['value'])
other = cfg['budget_recovery_copy_reserve_bytes']['value'] + cfg['budget_failure_retention_reserve_bytes']['value'] + cfg['budget_verification_reserve_bytes']['value']
need = (ck + 8192) * EPOCHS + max(total, reserve) + other + 2 * cfg['budget_save_hard_limit_bytes']['value']
print('RESERVATION', reservation, 'NEEDED', need, 'RESULT', 'EXCEEDS' if need > reservation else 'FITS')

print('== B. the lzf roots present now: counts, key uniqueness across roots, h5_path mapping')
L = '/tmp3/thsxw_wf/repack/lzf'
old = '/mnt/disk1/thsxw/cl447_wayformer_h5/h5'
seen = {}
dups = bad = 0
prods = sorted(os.path.basename(p)[:-3] for p in glob.glob('/tmp3/thsxw_wf/repack/markers/*.ok'))
for p in prods:
    fl = pickle.load(open('%s/%s/file_list.pkl' % (L, p), 'rb'))
    want = '%s/%s/0.h5' % (old, p)
    b = d = 0
    for k, info in fl.items():
        if info['h5_path'] != want:
            b += 1
            example = info['h5_path']
        if k in seen:
            d += 1
        seen[k] = p
    bad += b
    dups += d
    print('ROOT', p, 'records', len(fl), 'path_not_mapped', b, 'cross_root_duplicate_keys', d, *([example] if b else []))
print('compared roots', len(prods), 'of 20; records', len(seen), 'path_not_mapped', bad, 'duplicate_keys', dups)

print('== C. OneCycleLR through 150 epoch-end steps, plain torch on CPU')
import torch
m = torch.nn.Linear(1, 1)
o = torch.optim.AdamW(m.parameters(), lr=1e-4, eps=1e-4)
sc = torch.optim.lr_scheduler.OneCycleLR(o, max_lr=2e-4, steps_per_epoch=1, epochs=150, pct_start=0.02, div_factor=100.0, final_div_factor=10)
o.step()
lrs = []
try:
    for i in range(150):
        lrs.append(o.param_groups[0]['lr'])
        sc.step()
    print('150 scheduler steps ok; epoch1 lr', lrs[0], 'max', max(lrs), 'epoch150 lr', lrs[-1])
except Exception as exc:
    print('scheduler failed at epoch', len(lrs), repr(exc))
PY
