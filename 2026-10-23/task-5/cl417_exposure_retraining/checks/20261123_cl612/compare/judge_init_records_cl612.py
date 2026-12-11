"""CL612 section 3.4 (third item), SUPPLEMENT_01 item 4: judge the saved output of read_init_records_cl612_241.sh.  Written before any
run.  The rebuild's digests are read from the 11-22 verdict file (checks/20261122_cl526/records/rebuild_01/verdict_AB.txt, 8d8b53b2...,
lines 'RECORD mx_v2 cpu_capability=...' and 'RECORD my cpu_capability=...'), checked by SHA first.  Every check prints one CHECK line,
observed beside expected; then SUMMARY lines:
  per arm (v3, my):
    I1_RECORD     present; schema cl612-initial-state-v1; position epoch 1, batch_idx 0, global_step 0, lightning_current_epoch 0
    I2_OBJECT     pl_module is the built model, is trainer.lightning_module and strategy.model; training mode
    I3_CONSISTENT param_bytes_sha256 recomputed from the entries; entry_count; the state file's bytes and SHA as recorded; one event row with
                  the same digests; the budget's initial_state after_save row passed with the state file's SHA
    I4_RNG        rng_unchanged and before == after, with python, numpy, torch, cuda and loader-generator digests
    I5_BUILD      the model as built (read just before fit) equals the first-pass record (equal_to_first_pass, and recomputed)
    I6_REBUILD    param_bytes_sha256 and the state file SHA equal the 11-22 rebuild's for that arm (mx: mx_v2, my: my)
    I7_FORWARD    the first-forward record (revision r2): present; equal_to_batch_start; its digest and its batch-start digest equal the record's;
                  position epoch 1, global_step 0, lightning_current_epoch 0; rng equal to the batch-start record's after-digests; a module
                  named; one initial_state_first_forward event with the same digest
    I8_ALLOC      the caching allocator made no allocation during either CPU copy (counts before = after copy = after save; not null)
  It reads the output of read_init_records_cl612_r2_241.sh (build_init_records_cl612_r2.py).
  pair (v3-my):
    X1_ARMS       S4: the two arms' param_bytes_sha256, every entry (name, kind, shape, dtype, sha256) and the state file SHA are equal
Exit 0: all hold; 10: not; 40: incomplete (no R_BEGIN/R_END, an X_ERROR, or the verdict file is not the bound one).

usage: python -I -B judge_init_records_cl612.py STDOUT_FILE VERDICT_FILE VERDICT_SHA256"""
import hashlib, json, re, sys

ARMS = ('v3', 'my')
REBUILD_TAG = {'v3': 'mx_v2', 'my': 'my'}
RNG_KEYS = ['cuda_state_sha256', 'loader_generator_state_sha256', 'numpy_state_sha256', 'python_state_sha256', 'torch_state_sha256']
POSITION = {'batch_idx': 0, 'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0}
HEX64 = re.compile(r'^[0-9a-f]{64}$')
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
out_path, verdict_path, verdict_sha = sys.argv[1:4]
vraw = open(verdict_path, 'rb').read()
if hashlib.sha256(vraw).hexdigest() != verdict_sha:
    print('RECORD verdict file %s sha256 %s, bound %s' % (verdict_path, hashlib.sha256(vraw).hexdigest(), verdict_sha))
    print('JUDGE INCOMPLETE')
    sys.exit(40)
rebuild = {}
for ln in vraw.decode('utf-8').split('\n'):
    m = re.match(r'^RECORD (\S+) cpu_capability=\S+ .*param_bytes_sha256=([0-9a-f]{64}) initial_model_state_sha256=([0-9a-f]{64})', ln)
    if m:
        rebuild.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
for arm in ARMS:
    print('RECORD rebuild %s %s' % (REBUILD_TAG[arm], json.dumps(rebuild.get(REBUILD_TAG[arm]))))
lines = open(out_path, 'rb').read().decode('utf-8', 'replace').split('\n')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]


def observed(ln, n):
    rest = ln.split('|', n)[n]
    return rest[len('observed='):].rsplit('|expected=', 1)[0] if rest.startswith('observed=') else None


def as_json(text):
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return '<unparsable>'


D = {}
for arm in ARMS:
    d = D[arm] = {'fields': {}, 'entries': [], 'record': None, 'recompute': None, 'build': None, 'build_recompute': None, 'state': None,
                  'events': None, 'budget': None, 'forward': None, 'forward_events': None}
    for ln in lines:
        if not ln.startswith('I_') or ln.split('|')[1:2] != [arm]:
            continue
        tag = ln.split('|', 1)[0]
        if tag == 'I_RECORD':
            d['record'] = observed(ln, 2)
        elif tag == 'I_FIELD':
            d['fields'][ln.split('|')[2]] = as_json(observed(ln, 3))
        elif tag == 'I_BUILD':
            d['build'] = as_json(observed(ln, 2))
        elif tag == 'I_ENTRY':
            e = as_json(observed(ln, 3))
            d['entries'].append(dict(e, name=ln.split('|')[2]) if isinstance(e, dict) else {'name': ln.split('|')[2], 'bad': True})
        elif tag == 'I_RECOMPUTE':
            m = re.match(r'^([0-9a-f]{64}) entries (\d+)$', observed(ln, 2) or '')
            d['recompute'] = (m.group(1), int(m.group(2))) if m else None
        elif tag == 'I_BUILD_RECOMPUTE':
            m = re.match(r'^([0-9a-f]{64}) entries (\d+)$', observed(ln, 2) or '')
            d['build_recompute'] = (m.group(1), int(m.group(2))) if m else None
        elif tag == 'I_STATE_FILE':
            m = re.match(r'^bytes (\d+) sha256 ([0-9a-f]{64})$', observed(ln, 2) or '')
            d['state'] = (int(m.group(1)), m.group(2)) if m else None
        elif tag == 'I_EVENT':
            m = re.match(r'^(\d+) (.*)$', observed(ln, 2) or '')
            d['events'] = (int(m.group(1)), as_json(m.group(2))) if m else None
        elif tag == 'I_BUDGET':
            d['budget'] = as_json(observed(ln, 2))
        elif tag == 'I_FORWARD':
            d['forward'] = as_json(observed(ln, 2))
        elif tag == 'I_FORWARD_EVENT':
            m = re.match(r'^(\d+) (.*)$', observed(ln, 2) or '')
            d['forward_events'] = (int(m.group(1)), as_json(m.group(2))) if m else None
results = {}


def check(item, who, name, obs, exp, ok):
    print('CHECK %s %s %s | observed=%s | expected=%s | %s' % (item, who, name, obs, exp, 'ok' if ok else 'MISMATCH'))
    results.setdefault((item, who), []).append(bool(ok))


for arm in ARMS:
    d, f = D[arm], D[arm]['fields']
    sf = f.get('state_file') if isinstance(f.get('state_file'), dict) else {}
    check('I1_RECORD', arm, 'present', d['record'], 'bytes N sha256 S', bool(d['record']) and d['record'].startswith('bytes '))
    check('I1_RECORD', arm, 'schema', f.get('schema'), 'cl612-initial-state-v1', f.get('schema') == 'cl612-initial-state-v1')
    check('I1_RECORD', arm, 'position', json.dumps(f.get('position'), sort_keys=True), json.dumps(POSITION, sort_keys=True), f.get('position') == POSITION)
    obj = f.get('objects') if isinstance(f.get('objects'), dict) else {}
    for k in ('pl_module_is_built_model', 'lightning_module_is_pl_module', 'strategy_model_is_pl_module', 'training_mode'):
        check('I2_OBJECT', arm, k, json.dumps(obj.get(k)), 'true', obj.get(k) is True)
    rec_pb = f.get('param_bytes_sha256')
    check('I3_CONSISTENT', arm, 'param_bytes_recomputed', (d['recompute'] or (None,))[0], rec_pb, d['recompute'] is not None and d['recompute'][0] == rec_pb)
    check('I3_CONSISTENT', arm, 'entry_count', json.dumps([f.get('entry_count'), len(d['entries'])]), 'equal, above 0',
          isinstance(f.get('entry_count'), int) and f.get('entry_count') == len(d['entries']) > 0)
    check('I3_CONSISTENT', arm, 'state_file', json.dumps(d['state']), json.dumps([sf.get('bytes'), sf.get('sha256')]),
          d['state'] is not None and d['state'] == (sf.get('bytes'), sf.get('sha256')))
    ev = d['events'] or (0, [])
    ev_ok = ev[0] == 1 and isinstance(ev[1], list) and len(ev[1]) == 1 and ev[1][0].get('param_bytes_sha256') == rec_pb \
        and ev[1][0].get('state_file_sha256') == sf.get('sha256')
    check('I3_CONSISTENT', arm, 'event_row', ev[0], '1 row with the recorded digests', ev_ok)
    bud = d['budget'] if isinstance(d['budget'], list) else []
    bud_ok = [r.get('event') for r in bud] == ['before_save', 'after_save'] and bud[1].get('passed') is True and bud[1].get('checkpoint_sha256') == sf.get('sha256')
    check('I3_CONSISTENT', arm, 'budget_rows', json.dumps(bud), 'before_save, after_save passed with the state SHA', bud_ok)
    rb, ra = f.get('rng_before'), f.get('rng_after')
    whole = isinstance(rb, dict) and sorted(rb) == RNG_KEYS and all(isinstance(v, str) and HEX64.match(v) for v in rb.values())
    check('I4_RNG', arm, 'rng_before_complete', json.dumps(rb, sort_keys=True), 'the five digests %s' % RNG_KEYS, whole)
    check('I4_RNG', arm, 'rng_after_equals_before', json.dumps(ra, sort_keys=True), json.dumps(rb, sort_keys=True), whole and ra == rb)
    check('I4_RNG', arm, 'rng_unchanged', json.dumps(f.get('rng_unchanged')), 'true', f.get('rng_unchanged') is True)
    b = d['build'] if isinstance(d['build'], dict) else {}
    check('I5_BUILD', arm, 'equal_to_first_pass', json.dumps(b.get('equal_to_first_pass')), 'true', b.get('equal_to_first_pass') is True)
    check('I5_BUILD', arm, 'build_param_bytes', b.get('param_bytes_sha256'), rec_pb, b.get('param_bytes_sha256') == rec_pb)
    check('I5_BUILD', arm, 'build_recomputed', (d['build_recompute'] or (None,))[0], b.get('param_bytes_sha256'),
          d['build_recompute'] is not None and d['build_recompute'][0] == b.get('param_bytes_sha256'))
    fw = d['forward'] if isinstance(d['forward'], dict) else {}
    pos = fw.get('position') if isinstance(fw.get('position'), dict) else {}
    check('I7_FORWARD', arm, 'present', 'yes' if fw else json.dumps(d['forward']), 'present', bool(fw))
    check('I7_FORWARD', arm, 'equal_to_batch_start', json.dumps(fw.get('equal_to_batch_start')), 'true', fw.get('equal_to_batch_start') is True)
    check('I7_FORWARD', arm, 'digests', json.dumps([fw.get('param_bytes_sha256'), fw.get('batch_start_param_bytes_sha256')]), json.dumps([rec_pb, rec_pb]),
          rec_pb is not None and fw.get('param_bytes_sha256') == rec_pb and fw.get('batch_start_param_bytes_sha256') == rec_pb)
    check('I7_FORWARD', arm, 'position', json.dumps(pos, sort_keys=True), json.dumps({'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0}, sort_keys=True),
          pos == {'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0})
    check('I7_FORWARD', arm, 'rng_equal_to_batch_start_after', json.dumps(fw.get('rng_equal_to_batch_start_after')), 'true',
          fw.get('rng_equal_to_batch_start_after') is True and fw.get('rng') == ra)
    check('I7_FORWARD', arm, 'module', json.dumps(fw.get('module')), 'a submodule name', isinstance(fw.get('module'), str) and bool(fw.get('module')))
    fe = d['forward_events'] or (0, [])
    check('I7_FORWARD', arm, 'event_row', fe[0], '1 row with the first-forward digest',
          fe[0] == 1 and isinstance(fe[1], list) and len(fe[1]) == 1 and fe[1][0].get('param_bytes_sha256') == fw.get('param_bytes_sha256') is not None)
    alloc = f.get('cuda_allocations') if isinstance(f.get('cuda_allocations'), dict) else {}
    counts = [alloc.get('before'), alloc.get('after_copy'), alloc.get('after_save')]
    check('I8_ALLOC', arm, 'batch_start_copy', json.dumps(counts), 'three equal integers (no allocation)',
          all(isinstance(c, int) and c >= 0 for c in counts) and len(set(counts)) == 1)
    fa = fw.get('cuda_allocations') if isinstance(fw.get('cuda_allocations'), dict) else {}
    fcounts = [fa.get('before'), fa.get('after_copy')]
    check('I8_ALLOC', arm, 'first_forward_copy', json.dumps(fcounts), 'two equal integers (no allocation)',
          all(isinstance(c, int) and c >= 0 for c in fcounts) and len(set(fcounts)) == 1)
    rows = rebuild.get(REBUILD_TAG[arm]) or []
    for i, (key, val) in enumerate((('param_bytes_sha256', rec_pb), ('state_file_sha256', sf.get('sha256')))):
        want = rows[0][i] if len(rows) == 1 else 'one RECORD %s line, found %d' % (REBUILD_TAG[arm], len(rows))
        check('I6_REBUILD', arm, '%s_vs_rebuild_%s' % (key, REBUILD_TAG[arm]), val, want, len(rows) == 1 and val == want)
a, b = D['v3'], D['my']
check('X1_ARMS', 'v3-my', 'param_bytes_sha256', a['fields'].get('param_bytes_sha256'), b['fields'].get('param_bytes_sha256'),
      a['fields'].get('param_bytes_sha256') is not None and a['fields'].get('param_bytes_sha256') == b['fields'].get('param_bytes_sha256'))
key = lambda e: (e.get('name'), e.get('kind'), json.dumps(e.get('shape')), e.get('dtype'), e.get('sha256'))
ea, eb = [key(e) for e in a['entries']], [key(e) for e in b['entries']]
differ = [x[0] for x, y in zip(ea, eb) if x != y] + (['<counts %d/%d>' % (len(ea), len(eb))] if len(ea) != len(eb) else [])
check('X1_ARMS', 'v3-my', 'entries', 'differing %s' % json.dumps(differ[:20]), 'none, non-empty', bool(ea) and ea == eb)
sa = (a['fields'].get('state_file') or {}).get('sha256') if isinstance(a['fields'].get('state_file'), dict) else None
sb = (b['fields'].get('state_file') or {}).get('sha256') if isinstance(b['fields'].get('state_file'), dict) else None
check('X1_ARMS', 'v3-my', 'state_file_sha256', sa, sb, sa is not None and sa == sb)
for arm in ARMS:
    devs = sorted(set(e.get('device') for e in D[arm]['entries']))
    print('RECORD %s devices %s dtypes %s entries %d kinds %s build_devices %s' % (
        arm, devs, sorted(set(e.get('dtype') for e in D[arm]['entries'])), len(D[arm]['entries']), sorted(set(e.get('kind') for e in D[arm]['entries'])),
        (D[arm]['build'] or {}).get('devices') if isinstance(D[arm]['build'], dict) else None))
holds = True
for item in ('I1_RECORD', 'I2_OBJECT', 'I3_CONSISTENT', 'I4_RNG', 'I5_BUILD', 'I6_REBUILD', 'I7_FORWARD', 'I8_ALLOC'):
    for arm in ARMS:
        ok = all(results.get((item, arm), [False]))
        holds &= ok
        print('SUMMARY %s %s %s' % (item, arm, 'PASS' if ok else 'FAIL'))
ok = all(results.get(('X1_ARMS', 'v3-my'), [False]))
holds &= ok
print('SUMMARY X1_ARMS v3-my %s' % ('PASS' if ok else 'FAIL'))
print('RECORD nvidia_smi_rc %s' % [ln for ln in lines if ln.startswith('R_NVSMI_RC=')])
for ln in errors:
    print('RECORD error %s' % ln[:600])
state = 'INCOMPLETE' if (not complete or errors) else ('ALL_HOLD' if holds else 'NOT_ALL_HOLD')
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
