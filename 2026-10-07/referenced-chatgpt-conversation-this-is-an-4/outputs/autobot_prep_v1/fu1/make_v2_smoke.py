"""Follow-up 1: produce smoke_v2/compare_runs.py from the frozen smoke/compare_runs.py by exact string replacement (smoke/ is only read)."""
import hashlib, io
def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, s):
    assert '\r' not in s
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha('smoke/compare_runs.py') == 'af0485f85d6a2e5b46cfe840eb76b481b069f925bc1ff894b3d04126516152cd'
s = rd('smoke/compare_runs.py')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep('usage: python compare_runs.py <runX> <runY> <out.json>"""',
    'usage: python compare_runs.py <runX> <runY> <out.json>\n'
    'v2 (follow-up 1): the order in which every epoch reads the samples is compared between the runs (order.jsonl) and checked against the native rule:\n'
    'the sequences read off the native pl.Trainer (fu1/probe, epochs 0-2), the native 12-epoch run (fu1/cmp12/native), and an independent regeneration\n'
    'torch.randperm(n, generator seeded with seed + epoch) written out here. The checkpoint part "sampler" is compared as well."""')
rep("X, Y, OUTF = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); HERE = Path(__file__).resolve().parent\n",
    "X, Y, OUTF = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); HERE = Path(__file__).resolve().parent\n"
    "PROBE = HERE.parent / 'fu1/probe/native_sampler_probe.json'; NATIVE12 = HERE.parent / 'fu1/cmp12/native/order.jsonl'\n")
rep("    return dict(steps=steps, eval=ev, ckpts=cks, npz=npz, epochs=eps, meta=", "    return dict(steps=steps, eval=ev, ckpts=cks, npz=npz, epochs=eps, order=[json.loads(l) for l in (r / 'order.jsonl').read_text().splitlines() if l.strip()], meta=")
rep("    cmp_obj(A['epochs'], B['epochs'], 'epochs.jsonl')                                # per-epoch lr before / after the scheduler step, scheduler counters, parameter-group hyper-parameters\n",
    "    cmp_obj(A['epochs'], B['epochs'], 'epochs.jsonl')                                # per-epoch lr before / after the scheduler step, scheduler counters, parameter-group hyper-parameters, order and state hashes\n"
    "    cmp_obj(A['order'], B['order'], 'order.jsonl')                                   # the index sequence every epoch was read in\n")
rep("for part in ['model', 'optimizer', 'scheduler', 'rng', 'epoch', 'global_step', 'eval_history', 'order_sha', 'model_kind', 'lr_after_epoch']:",
    "for part in ['model', 'optimizer', 'scheduler', 'rng', 'epoch', 'global_step', 'eval_history', 'order_sha', 'model_kind', 'lr_after_epoch', 'sampler']:")
rep("str(HERE.parent / 'impl/metrics.py')", "str(HERE.parent / 'impl_v2/metrics.py')")
rep("# ---- code identity: SHA256 of the code / configuration files recorded by every process at its start\n",
    '''# ---- follow-up 1: order checks (run X and run Y each against the native rule; run Y against run X)
import hashlib
def ints_sha(xs): return hashlib.sha256(np.asarray(xs, dtype='<i8').tobytes()).hexdigest()
pr = json.loads(PROBE.read_text()); n12 = [json.loads(l) for l in NATIVE12.read_text().splitlines() if l.strip()]; oc = {}
for name, R in [('X', A), ('Y', B)]:
    sp = R['meta']['loader']['sampler']; od = R['order']; n = R['meta']['train_samples']; regen = []
    for r in od:
        g = torch.Generator(); g.manual_seed(sp['seed'] + r['sampler_set_epoch']); regen.append(torch.randperm(n, generator=g).tolist() == r['indices'])
    oc[name] = dict(epochs=len(od), sampler=sp, sampler_equals_native_probe=(sp == pr['loader']['sampler']), same_number_of_samples_as_probe=(n == pr['loader']['dataset_len']), set_epoch_is_epochs_completed=all(r['sampler_set_epoch'] == r['epoch'] - 1 for r in od),
                    every_epoch_is_a_permutation=all(sorted(r['indices']) == list(range(n)) for r in od), epochs_0_1_2_equal_native_probe=all(od[e]['indices'] == pr['epochs'][str(e)]['indices'] for e in (0, 1, 2)),
                    first_12_epochs_equal_native_12_epoch_run=all(od[i]['indices'] == n12[i]['indices'] and od[i]['sampler_set_epoch'] == n12[i]['sampler_set_epoch'] for i in range(min(12, len(od)))) and len(od) >= 12,
                    all_epochs_equal_independent_regeneration=all(regen), distinct_orders=len({ints_sha(r['indices']) for r in od}), all_orders_distinct=len({ints_sha(r['indices']) for r in od}) == len(od),
                    order_hash_in_epochs_jsonl_consistent=all(e['order_indices_sha256'] == ints_sha(r['indices']) and e['sampler_set_epoch'] == r['sampler_set_epoch'] for e, r in zip(R['epochs'], od)) and len(R['epochs']) == len(od),
                    samples_excluded_for_no_valid_future=sorted({str(s.get('excluded_no_valid_future')) for s in R['steps']}), hashseed=R['meta']['numeric_state_at_train_start'].get('PYTHONHASHSEED'))
    oc[name]['ok'] = all(v for k, v in oc[name].items() if isinstance(v, bool))
oc['Y_order_equals_X_every_epoch'] = [(r['sampler_set_epoch'], r['indices']) for r in A['order']] == [(r['sampler_set_epoch'], r['indices']) for r in B['order']]
if B['resume']:
    e0 = B['resume'][0]['resumed_from_epoch']; oc['resumed_from_epoch'] = e0
    oc['Y_order_after_resume_equals_X'] = [r['indices'] for r in B['order'] if r['epoch'] > e0] == [r['indices'] for r in A['order'] if r['epoch'] > e0] and len([r for r in B['order'] if r['epoch'] > e0]) == len(A['order']) - e0
    oc['checkpoint_sampler_state_at_resume'] = B['ckpts']['last.pt']['sampler']
order_ok = oc['X']['ok'] and oc['Y']['ok'] and oc['Y_order_equals_X_every_epoch'] and oc.get('Y_order_after_resume_equals_X', True)
if not order_ok: note('order checks', 'see order_checks')
# ---- code identity: SHA256 of the code / configuration files recorded by every process at its start
''')
rep("res = dict(run_X=str(X), run_Y=str(Y), finiteness=fin, all_finite=all_finite, compared=all_finite, bitwise_identical=(all_finite and not diffs), first_difference=(diffs[0] if diffs else None), differences=len(diffs), exempt_fields=EXEMPT, functional_checks_run_X=checks)",
    "res = dict(run_X=str(X), run_Y=str(Y), finiteness=fin, all_finite=all_finite, compared=all_finite, bitwise_identical=(all_finite and not diffs), first_difference=(diffs[0] if diffs else None), differences=len(diffs), exempt_fields=EXEMPT, functional_checks_run_X=checks,\n"
    "           order_checks=oc, order_checks_ok=order_ok)")
rep("print(json.dumps({k: v for k, v in res.items() if k not in ('exempt_fields',)})[:1800])", "print(json.dumps({k: v for k, v in res.items() if k not in ('exempt_fields', 'functional_checks_run_X', 'order_checks')})[:1800])")
wr('smoke_v2/compare_runs.py', s)
import ast; ast.parse(s); print('syntax ok smoke_v2/compare_runs.py', sha('smoke_v2/compare_runs.py'))
