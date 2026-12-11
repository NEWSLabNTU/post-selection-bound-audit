"""CL471: check claims of REPORT_CL471_DDP_TEST.md (f8ec5ee5) and PROGRESS_CL471.md (19119a14) against raw files.  Read-only.
Prints each claim's reference value read from the raw file; judges nothing by hand-copied numbers except the claimed text itself."""
import glob, hashlib, json, pathlib, re, statistics as st
H = pathlib.Path(__file__).resolve().parent.parent
D = H / 'raw/claims_check_20261122'
rep = (H / 'REPORT_CL471_DDP_TEST.md').read_text(encoding='utf-8')
prog = (H / 'PROGRESS_CL471.md').read_text(encoding='utf-8')
def steps(tag, rank):
    f = glob.glob(str(D / 'ddptest' / tag / 'runs/*' / ('timing_rank%d.jsonl' % rank)))
    assert len(f) == 1, (tag, rank, f)
    r = [json.loads(l) for l in open(f[0])][20:]
    v = [x['before_batch_s'] + x['batch_s'] for x in r]
    return len(v), st.mean(v), st.median(v)
print('1. e from raw per-step timing (first 20 dropped)')
s = {k: steps(*a) for k, a in {'A': ('ddpt_single_s20261006', 0), 'B': ('ddpt_single2_s20261006', 0),
                              'D0': ('ddpt_ddp3_s20261006', 0), 'D1': ('ddpt_ddp3_s20261006', 1)}.items()}
for k, v in s.items():
    print('  ', k, 'n=%d mean=%.5f median=%.5f' % v)
es = {(a, b, n): s[a][i] / (2 * s[b][i]) for a in 'AB' for b in ('D0', 'D1') for i, n in ((1, 'mean'), (2, 'median'))}
for k, v in es.items():
    print('   e', *k, '%.5f' % v)
print('   main %.5f; min %.5f; max %.5f; all below 0.85: %s' % (es['B', 'D0', 'mean'], min(es.values()), max(es.values()), max(es.values()) < 0.85))
print('2. strategy in the two-rank run (claim: strategy=ddp)')
for f in sorted(glob.glob(str(D / 'ddptest/ddpt_ddp3_s20261006/runs/*/run_events*.jsonl'))):
    for e in map(json.loads, open(f)):
        if e.get('kind') in ('trainer_kwargs', 'sampler_record'):
            print('  ', pathlib.Path(f).name, e['kind'], e['kwargs'].get('strategy') if 'kwargs' in e else e.get('strategy'))
print('   report line:', [l for l in rep.splitlines() if 'strategy=ddp' in l])
print('3. run windows from the 2 s nvidia-smi samples')
for t in ('ddpt_single_s20261006', 'ddpt_ddp3_s20261006', 'ddpt_single2_s20261006'):
    L = (H / 'raw/ddptest' / ('smi_%s.csv' % t)).read_text().splitlines()
    print('  ', t, L[0].split(',')[0], '->', L[-1].split(',')[0])
print('   report lines:', [l[:120] for l in rep.splitlines() if '11:48' in l or '11:46）' in l])
print('4. batch 0011 failure times (claim: attempt 1 at 08:55)')
for l in (H / 'records/state_243_v1.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('{') and '0011' in l and 'FAILED' in l:
        r = json.loads(l); print('   attempt', r['attempt'], r['t'])
print('   progress line:', [l for l in prog.splitlines() if '08:55' in l and '0011' in l])
print('5. watcher SHA recorded vs on disk')
print('   recorded', re.findall(r'watch_launch\.sh` v3（`([0-9a-f]+)', prog), 'on disk', hashlib.sha256((H / 'remote/watch_launch.sh').read_bytes()).hexdigest())
print('6. dry-run output location (claim: in raw)')
print('   in raw/*.txt:', [p.name for p in (H / 'raw').glob('*.txt') if 'DRY_OK 20261007' in p.read_text(encoding='utf-8', errors='replace')])
print('   in ssh142_log:', [p.parent.name for p in (H / 'remote/ssh142_log').glob('*/stdout.txt') if 'DRY_OK 20261007' in p.read_text(encoding='utf-8', errors='replace')])
print('7. DDP diff size (claim: train_entry 102, entry_config 3 changed lines)')
for f in ('train_entry', 'entry_config'):
    L = (H / ('raw/diff_ddp_%s.py.txt' % f)).read_text(encoding='utf-8').splitlines()[2:]
    print('  ', f, 'added', sum(l.startswith('+') for l in L), 'removed', sum(l.startswith('-') for l in L))
print('8. formal config from current generator vs the pre-supplement-03 dry config: field by field, down to leaves')
def leaves(o, p=''):
    if isinstance(o, dict) and o:
        for k, v in o.items():
            yield from leaves(v, p + '/' + k)
    elif isinstance(o, list) and o:
        for i, v in enumerate(o):
            yield from leaves(v, p + '/%d' % i)
    else:
        yield p, o
old = json.load(open(D / 'dry/dry_formal.json', encoding='utf-8'))['fields']
new = json.load(open(glob.glob(str(D / 'cl471/*/configs/*.r_now.json'))[0], encoding='utf-8'))['fields']
print('   fields old', len(old), 'new', len(new), 'same names', set(old) == set(new))
diff = {}
n = 0
for k in sorted(set(old) | set(new)):
    a, b = dict(leaves(old.get(k))), dict(leaves(new.get(k)))
    n += len(set(a) | set(b))
    d = sum(1 for q in set(a) | set(b) if q not in a or q not in b or a[q] != b[q])
    if d:
        diff[k] = d
print('   leaves compared', n, 'fields with differences', diff)
