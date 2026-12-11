"""CL521 section 2 point 1: facts about each old run, from the two saved query outputs.  No tensor is loaded or compared.

There is no expectation and no verdict: the supplement asks for facts.  For each directory: is the file there; seed; phase; mode;
is the seeded torch state the one M_X v2 recorded; and, leaf by leaf against seed 2's formal run record:
  - the values and bound files that resolve_model_config uses to make the model config (MODEL below, fixed before the run);
  - for scope, how many leaves of all recorded values differ.

usage: python -I -B list_old_runs.py OUTPUT_241 OUTPUT_243"""
import base64, hashlib, json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'
MODEL = ('seed', 'exp_name', 'debug', 'devices', 'load_num_workers', 'cache_path', 'use_cache', 'train_batch_size', 'learning_rate',
         'lr_scale_with_batch', 'upstream_config_yaml', 'method_yaml', 'unitraj_root', 'bound_source_sha256')  # train_entry.py:292-322
MODEL_ROOTS = ('train_data_path', 'max_data_num', 'starting_frame')


def leaves(x, p='', out=None):
    out = {} if out is None else out
    if isinstance(x, dict) and x:
        for k, v in x.items():
            leaves(v, p + '.' + str(k), out)
    elif isinstance(x, list) and x:
        for i, v in enumerate(x):
            leaves(v, '%s[%d]' % (p, i), out)
    else:
        out[p] = json.dumps(x, sort_keys=True)
    return out


def model_view(values):
    view = {k: values.get(k, '<absent>') for k in MODEL}
    view['train_roots'] = [{k: r.get(k, '<absent>') for k in MODEL_ROOTS} for r in values.get('train_roots') or []]
    return view


def differ(a, b):
    a, b = leaves(a), leaves(b)
    return len(set(a) | set(b)), sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


collected = open(T5 + 'cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/collected.txt', 'rb').read()
if hashlib.sha256(collected).hexdigest() != '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8':
    sys.exit('STOP: collected.txt')
blobs = {}
for ln in collected.decode('utf-8', 'replace').splitlines():
    if ln.startswith('BLOB|'):
        tag, digest, body = ln.split('|')[1:]
        blobs[tag] = base64.b64decode(body)
s2 = json.loads(blobs['s2.run_record'].decode('utf-8'))
seeded = [json.loads(x) for x in blobs['v2.events'].decode('utf-8').splitlines()]
mx_state = next(e for e in seeded if e.get('kind') == 'seeded')
print('reference M_X v2 seed=%s torch_state_sha256=%s' % (mx_state['seed'], mx_state['torch_state_sha256']))
print('reference seed-2 formal run record sha256=%s' % hashlib.sha256(blobs['s2.run_record']).hexdigest())

tot = {'dirs': 0, 'state_present': 0, 'segment_mode': 0, 'seed_20261007': 0, 'same_torch_state': 0, 'same_model_config': 0, 'qualified': 0}
for host, path in (('241', sys.argv[1]), ('243', sys.argv[2])):
    raw = open(path, 'rb').read()
    print('== host', host, 'output sha256', hashlib.sha256(raw).hexdigest())
    rows = {}
    for ln in raw.decode('utf-8', 'replace').splitlines():
        t, _, rest = ln.partition('|')
        p = rest.split('|')
        if t in ('QUERY_START', 'QUERY_END', 'SWEEP', 'SWEEP_MSG', 'QUERY_ERROR'):
            print(' ', ln)
        elif t in ('DIR', 'STATE', 'RECORD', 'SEEDED', 'PARAM'):
            rows.setdefault(p[0], {})[t] = p[1:]
    for d in sorted(rows):
        r = rows[d]
        tot['dirs'] += 1
        print(' -', d)
        st = r.get('STATE', ['unavailable', r['DIR'][-1]])
        here = st[0] == 'present'
        tot['state_present'] += here
        print('    initial_model_state.pt', 'present bytes=%s mtime=%s owner=%s sha256=%s' % tuple(st[1:5]) if here else 'unavailable: %s' % st[1])
        if 'PARAM' in r:
            print('    param_sha.json sha256=%s' % r['PARAM'][0])
        same_state = same_config = seed_ok = segment = False
        if 'RECORD' in r:
            data = base64.b64decode(r['RECORD'][1])
            if hashlib.sha256(data).hexdigest() != r['RECORD'][0]:
                sys.exit('STOP: damaged transfer ' + d)
            rec = json.loads(data.decode('utf-8'))
            values = rec.get('values') or {}
            seed_ok, segment = rec.get('seed') == 20261007, rec.get('mode') == 'segment' or rec.get('test_submode') == 'segment'
            print('    run_record mode=%s test_submode=%s seed=%s run_phase=%s accelerator=%s run_identity=%s'
                  % (rec.get('mode'), rec.get('test_submode'), rec.get('seed'), values.get('run_phase'), values.get('accelerator'), rec.get('run_identity')))
            n, bad = differ(model_view(s2['values']), model_view(values))
            same_config = not bad
            print('    model-config leaves compared=%d differing=%d %s' % (n, len(bad), bad[:14] + (['... %d more' % (len(bad) - 14)] if len(bad) > 14 else [])))
            n, bad = differ(s2['values'], values)
            print('    all recorded value leaves compared=%d differing=%d' % (n, len(bad)))
        else:
            print('    run_record: none')
        if 'SEEDED' in r and r['SEEDED'][0]:
            for ln in base64.b64decode(r['SEEDED'][0]).decode('utf-8').splitlines():
                e = json.loads(ln)
                if e.get('kind') != 'seeded':
                    continue
                same_state = e.get('torch_state_sha256') == mx_state['torch_state_sha256']
                print('    seeded seed=%s torch_state_sha256=%s equals_M_X_v2=%s' % (e.get('seed'), e.get('torch_state_sha256'), same_state))
        else:
            print('    seeded event: none')
        tot['segment_mode'] += segment
        tot['seed_20261007'] += seed_ok
        tot['same_torch_state'] += same_state
        tot['same_model_config'] += same_config
        tot['qualified'] += here and segment and seed_ok and same_state and same_config
print('totals', json.dumps(tot, sort_keys=True))
print('listing_end')
