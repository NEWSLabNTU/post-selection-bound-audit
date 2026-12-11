"""r2 (supersedes judge_init_records_cl612.py, which stays with its record init_local_01; review records/review_01, judges F5-F8, F12-F15;
revision r3).  Written before any run of it.  It judges the output of read_init_records_cl612_r3_241.sh (marker 'R_BEGIN
cl612-initrecords-r3'; another reader's output is INCOMPLETE).  Changes from r1:
  - the verdict file and its SHA-256 are bound here (VERDICT_PATH, VERDICT_SHA), not passed in; its RECORD lines are matched with a space
    before param_bytes_sha256, and exactly one line per tag is required;
  - an arm whose root is absent, or whose run folder has no step log and no record yet, is NOT STARTED: its items are INCOMPLETE, not
    failures; an absent record next to a step log is a failure; an arm with an X_ERROR is INCOMPLETE; failures of an arm that was read in
    full are reported as NOT_ALL_HOLD even when the other arm is incomplete or errored (they are printed with the errors);
  - more fields are checked: the revision r3 'enforced' text; the event rows' record_sha256 against the record files' own SHA-256, their
    position and flags; the first-forward schema, at_first_step, differing_entries and differing_non_persistent empty, its event's module
    and flags; state_file name, writer and bytes <= limit_bytes; the budget rows in the real guard's shape (before_save, then after_save
    passed with the state SHA and path initial_model_state.pt); the build point on the CPU; a new item I9_DEVICE (every entry and
    non-persistent buffer on one CUDA device); X1 also compares devices and the non-persistent buffers;
  - r3 (CL613 answer 8 and answer 02b): I6 is decided by param_bytes_sha256 against the rebuild alone; the state file's SHA against the
    rebuild is a RECORD line in no verdict (equal values can be stored with another layout); the zip member names stay recorded.

CL612 section 3.4 (third item), SUPPLEMENT_01 item 4.  Every check prints one CHECK line, observed beside expected; then SUMMARY lines:
  per arm (v3, my):
    I1_RECORD     present; schema cl612-initial-state-v1; position epoch 1, batch_idx 0, global_step 0, lightning_current_epoch 0; enforced
    I2_OBJECT     pl_module is the built model, is trainer.lightning_module and strategy.model; training mode
    I3_CONSISTENT param_bytes_sha256 recomputed from the entries; entry_count; the state file's bytes and SHA as recorded, its name, writer
                  and limit; one event row with the same digests, position, flags and the record file's SHA; the budget's two rows
    I4_RNG        rng_unchanged and before == after, with python, numpy, torch, cuda and loader-generator digests
    I5_BUILD      the model as built (read just before fit, on the CPU) equals the first-pass record
    I6_REBUILD    param_bytes_sha256 equals the 11-22 rebuild's for that arm (mx: mx_v2, my: my); the state file SHA is recorded only (r3)
    I7_FORWARD    the first-forward record: present, its schema, at the first step, equal to the batch-start record with no differing entry or
                  non-persistent buffer, the same digests, position, rng equal to the record's after-digests, a module named; one event row
                  with the same digest, module, flag and the file's SHA
    I8_ALLOC      the caching allocator made no allocation during either CPU copy (equal non-negative counts)
    I9_DEVICE     every entry and non-persistent buffer on one CUDA device
  pair (v3-my):
    X1_ARMS       S4: param_bytes_sha256, every entry (name, kind, shape, dtype, device, sha256), the non-persistent buffers and the state
                  file SHA are equal
States: ALL_HOLD 0; NOT_ALL_HOLD 10; INCOMPLETE 40.

usage: python -I -B judge_init_records_cl612_r2.py STDOUT_FILE"""
import hashlib, json, re, sys

VERDICT_PATH = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl612/compare/localtest/standin_verdict_init_r2.txt'  # LOCAL TEST COPY
VERDICT_SHA = 'cd049e8b4a08a3d8d8a41ebe7da94a586d6c2142e2e622d2dfb4754029f70f0b'  # LOCAL TEST COPY
MARK = 'R_BEGIN cl612-initrecords-r3 '
ARMS = ('v3', 'my')
REBUILD_TAG = {'v3': 'mx_v2', 'my': 'my'}
RNG_KEYS = ['cuda_state_sha256', 'loader_generator_state_sha256', 'numpy_state_sha256', 'python_state_sha256', 'torch_state_sha256']
POSITION = {'batch_idx': 0, 'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0}
FPOSITION = {'epoch': 1, 'global_step': 0, 'lightning_current_epoch': 0}
ITEMS = ('I1_RECORD', 'I2_OBJECT', 'I3_CONSISTENT', 'I4_RNG', 'I5_BUILD', 'I6_REBUILD', 'I7_FORWARD', 'I8_ALLOC', 'I9_DEVICE')
HEX64 = re.compile(r'^[0-9a-f]{64}$')
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
out_path = sys.argv[1]
vraw = open(VERDICT_PATH, 'rb').read()
if hashlib.sha256(vraw).hexdigest() != VERDICT_SHA:
    print('RECORD verdict file %s sha256 %s, bound %s' % (VERDICT_PATH, hashlib.sha256(vraw).hexdigest(), VERDICT_SHA))
    print('JUDGE INCOMPLETE')
    sys.exit(40)
rebuild = {}
for ln in vraw.decode('utf-8').split('\n'):
    m = re.match(r'^RECORD (\S+) cpu_capability=\S+ .* param_bytes_sha256=([0-9a-f]{64}) initial_model_state_sha256=([0-9a-f]{64})', ln)
    if m:
        rebuild.setdefault(m.group(1), []).append((m.group(2), m.group(3)))
for arm in ARMS:
    print('RECORD rebuild %s %s' % (REBUILD_TAG[arm], json.dumps(rebuild.get(REBUILD_TAG[arm]))))
lines = open(out_path, 'rb').read().decode('utf-8', 'replace').split('\n')
marked = any(ln.startswith(MARK) for ln in lines)
complete = marked and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]
print('CHECK reader | observed=%s | expected=%s... and R_END' % ([ln[:40] for ln in lines if ln.startswith('R_BEGIN')], MARK))


def observed(ln, n):
    parts = ln.split('|', n)
    if len(parts) <= n:
        return None
    rest = parts[n]
    return rest[len('observed='):].rsplit('|expected=', 1)[0] if rest.startswith('observed=') else None


def as_json(text):
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return '<unparsable>'


D = {}
for arm in ARMS:
    d = D[arm] = {'fields': {}, 'entries': [], 'record': None, 'recompute': None, 'build': None, 'build_recompute': None, 'state': None,
                  'events': None, 'budget': None, 'forward': None, 'forward_file': None, 'forward_events': None, 'zip': None,
                  'root': None, 'run_starts': None, 'run_dir': None}
    for ln in lines:
        if not ln.startswith('I_') or ln.split('|')[1:2] != [arm]:
            continue
        tag = ln.split('|', 1)[0]
        if tag == 'I_ROOT':
            d['root'] = ln.split('|')[3] if len(ln.split('|')) > 3 else None
        elif tag == 'I_RUN_START':
            m = re.match(r'^(\d+) ', (observed(ln, 2) or '') + ' ')
            d['run_starts'] = int(m.group(1)) if m else None
        elif tag == 'I_RUN_DIR':
            d['run_dir'] = as_json(observed(ln, 3))
        elif tag == 'I_RECORD':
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
        elif tag == 'I_STATE_ZIP':
            d['zip'] = observed(ln, 2)
        elif tag == 'I_EVENT':
            m = re.match(r'^(\d+) (.*)$', observed(ln, 2) or '')
            d['events'] = (int(m.group(1)), as_json(m.group(2))) if m else None
        elif tag == 'I_BUDGET':
            d['budget'] = as_json(observed(ln, 2))
        elif tag == 'I_FORWARD_FILE':
            m = re.match(r'^bytes (\d+) sha256 ([0-9a-f]{64})$', observed(ln, 2) or '')
            d['forward_file'] = (int(m.group(1)), m.group(2)) if m else None
        elif tag == 'I_FORWARD':
            d['forward'] = as_json(observed(ln, 2))
        elif tag == 'I_FORWARD_EVENT':
            m = re.match(r'^(\d+) (.*)$', observed(ln, 2) or '')
            d['forward_events'] = (int(m.group(1)), as_json(m.group(2))) if m else None
    listing = d['run_dir'] if isinstance(d['run_dir'], list) else []
    if any(e.startswith('X_ERROR|I %s|' % arm) for e in errors):
        d['state_of_arm'] = 'error'
    elif d['root'] != 'observed=exists' or d['run_starts'] == 0 or (d['record'] in (None, 'absent') and 'step_log_rank0.jsonl' not in listing):
        d['state_of_arm'] = 'not_started'
    else:
        d['state_of_arm'] = 'read'
    print('RECORD arm %s %s (root %s, run_start rows %s, run folder %s)' % (arm, d['state_of_arm'], d['root'], d['run_starts'], json.dumps(listing)[:300]))
results = {}


def check(item, who, name, obs, exp, ok):
    print('CHECK %s %s %s | observed=%s | expected=%s | %s' % (item, who, name, obs, exp, 'ok' if ok else 'MISMATCH'))
    results.setdefault((item, who), []).append(bool(ok))


rec_sha = lambda d: (re.match(r'^bytes \d+ sha256 ([0-9a-f]{64})$', d['record'] or '') or [None, None])[1]
for arm in ARMS:
    d, f = D[arm], D[arm]['fields']
    sf = f.get('state_file') if isinstance(f.get('state_file'), dict) else {}
    check('I1_RECORD', arm, 'present', d['record'], 'bytes N sha256 S', bool(d['record']) and d['record'].startswith('bytes '))
    check('I1_RECORD', arm, 'schema', f.get('schema'), 'cl612-initial-state-v1', f.get('schema') == 'cl612-initial-state-v1')
    check('I1_RECORD', arm, 'position', json.dumps(f.get('position'), sort_keys=True), json.dumps(POSITION, sort_keys=True), f.get('position') == POSITION)
    check('I1_RECORD', arm, 'enforced', json.dumps(f.get('enforced'))[:80], 'the revision r3 text', isinstance(f.get('enforced'), str) and f.get('enforced').startswith('r3:'))
    obj = f.get('objects') if isinstance(f.get('objects'), dict) else {}
    for k in ('pl_module_is_built_model', 'lightning_module_is_pl_module', 'strategy_model_is_pl_module', 'training_mode'):
        check('I2_OBJECT', arm, k, json.dumps(obj.get(k)), 'true', obj.get(k) is True)
    rec_pb = f.get('param_bytes_sha256')
    check('I3_CONSISTENT', arm, 'param_bytes_recomputed', (d['recompute'] or (None,))[0], rec_pb, d['recompute'] is not None and d['recompute'][0] == rec_pb)
    check('I3_CONSISTENT', arm, 'entry_count', json.dumps([f.get('entry_count'), len(d['entries'])]), 'equal, above 0',
          isinstance(f.get('entry_count'), int) and f.get('entry_count') == len(d['entries']) > 0)
    check('I3_CONSISTENT', arm, 'state_file', json.dumps(d['state']), json.dumps([sf.get('bytes'), sf.get('sha256')]),
          d['state'] is not None and d['state'] == (sf.get('bytes'), sf.get('sha256')))
    check('I3_CONSISTENT', arm, 'state_file_fields', json.dumps([sf.get('name'), sf.get('writer'), sf.get('bytes'), sf.get('limit_bytes')]),
          'initial_model_state.pt, entry_budget.save_state_bounded, bytes <= limit_bytes',
          sf.get('name') == 'initial_model_state.pt' and sf.get('writer') == 'entry_budget.save_state_bounded' and isinstance(sf.get('bytes'), int)
          and isinstance(sf.get('limit_bytes'), int) and 0 < sf['bytes'] <= sf['limit_bytes'])
    ev = d['events'] or (0, [])
    e0 = ev[1][0] if isinstance(ev[1], list) and len(ev[1]) == 1 and isinstance(ev[1][0], dict) else {}
    b = d['build'] if isinstance(d['build'], dict) else {}
    ev_ok = (ev[0] == 1 and e0.get('param_bytes_sha256') == rec_pb is not None and e0.get('state_file_sha256') == sf.get('sha256')
             and e0.get('record_sha256') == rec_sha(d) is not None and e0.get('position') == f.get('position')
             and e0.get('rng_unchanged') == f.get('rng_unchanged') and e0.get('build_point_equal') == b.get('equal_to_first_pass'))
    check('I3_CONSISTENT', arm, 'event_row', '%d %s' % (ev[0], json.dumps(e0, sort_keys=True)[:300]),
          '1 row with the recorded digests, the record file SHA %s, position and flags' % rec_sha(d), ev_ok)
    bud = d['budget'] if isinstance(d['budget'], list) else []
    bud_ok = (len(bud) == 2 and [r.get('event') for r in bud] == ['before_save', 'after_save'] and bud[1].get('passed') is True
              and bud[1].get('checkpoint_sha256') == sf.get('sha256') is not None and bud[1].get('path') == 'initial_model_state.pt')
    check('I3_CONSISTENT', arm, 'budget_rows', json.dumps([{k: r.get(k) for k in ('event', 'passed', 'checkpoint_sha256', 'path')} for r in bud]),
          'before_save, after_save passed with the state SHA and path initial_model_state.pt', bud_ok)
    rb, ra = f.get('rng_before'), f.get('rng_after')
    whole = isinstance(rb, dict) and sorted(rb) == RNG_KEYS and all(isinstance(v, str) and HEX64.match(v) for v in rb.values())
    check('I4_RNG', arm, 'rng_before_complete', json.dumps(rb, sort_keys=True), 'the five digests %s' % RNG_KEYS, whole)
    check('I4_RNG', arm, 'rng_after_equals_before', json.dumps(ra, sort_keys=True), json.dumps(rb, sort_keys=True), whole and ra == rb)
    check('I4_RNG', arm, 'rng_unchanged', json.dumps(f.get('rng_unchanged')), 'true', f.get('rng_unchanged') is True)
    check('I5_BUILD', arm, 'equal_to_first_pass', json.dumps(b.get('equal_to_first_pass')), 'true', b.get('equal_to_first_pass') is True)
    check('I5_BUILD', arm, 'build_param_bytes', b.get('param_bytes_sha256'), rec_pb, b.get('param_bytes_sha256') == rec_pb is not None)
    check('I5_BUILD', arm, 'build_recomputed', (d['build_recompute'] or (None,))[0], b.get('param_bytes_sha256'),
          d['build_recompute'] is not None and d['build_recompute'][0] == b.get('param_bytes_sha256'))
    check('I5_BUILD', arm, 'build_devices', json.dumps(b.get('devices')), '["cpu"] (built on the CPU, train_entry.py:699)', b.get('devices') == ['cpu'])
    fw = d['forward'] if isinstance(d['forward'], dict) else {}
    pos = fw.get('position') if isinstance(fw.get('position'), dict) else {}
    check('I7_FORWARD', arm, 'present', 'yes' if fw else json.dumps(d['forward']), 'present', bool(fw))
    check('I7_FORWARD', arm, 'schema', fw.get('schema'), 'cl612-first-forward-v1', fw.get('schema') == 'cl612-first-forward-v1')
    check('I7_FORWARD', arm, 'at_first_step', json.dumps(fw.get('at_first_step')), 'true', fw.get('at_first_step') is True)
    check('I7_FORWARD', arm, 'equal_to_batch_start', json.dumps(fw.get('equal_to_batch_start')), 'true', fw.get('equal_to_batch_start') is True)
    check('I7_FORWARD', arm, 'differing', json.dumps([fw.get('differing_entries'), fw.get('differing_non_persistent')]), '[[], []]',
          fw.get('differing_entries') == [] and fw.get('differing_non_persistent') == [])
    check('I7_FORWARD', arm, 'digests', json.dumps([fw.get('param_bytes_sha256'), fw.get('batch_start_param_bytes_sha256')]), json.dumps([rec_pb, rec_pb]),
          rec_pb is not None and fw.get('param_bytes_sha256') == rec_pb and fw.get('batch_start_param_bytes_sha256') == rec_pb)
    check('I7_FORWARD', arm, 'position', json.dumps(pos, sort_keys=True), json.dumps(FPOSITION, sort_keys=True), pos == FPOSITION)
    check('I7_FORWARD', arm, 'rng_equal_to_batch_start_after', json.dumps(fw.get('rng_equal_to_batch_start_after')), 'true',
          fw.get('rng_equal_to_batch_start_after') is True and fw.get('rng') == ra)
    check('I7_FORWARD', arm, 'module', json.dumps(fw.get('module')), 'a submodule name', isinstance(fw.get('module'), str) and bool(fw.get('module')))
    fe = d['forward_events'] or (0, [])
    f0 = fe[1][0] if isinstance(fe[1], list) and len(fe[1]) == 1 and isinstance(fe[1][0], dict) else {}
    fsha = (d['forward_file'] or (None, None))[1]
    check('I7_FORWARD', arm, 'event_row', '%d %s' % (fe[0], json.dumps(f0, sort_keys=True)[:300]), '1 row: digest, module, flag, the file SHA %s' % fsha,
          fe[0] == 1 and f0.get('param_bytes_sha256') == fw.get('param_bytes_sha256') is not None and f0.get('module') == fw.get('module')
          and f0.get('equal_to_batch_start') is True and f0.get('record_sha256') == fsha is not None)
    alloc = f.get('cuda_allocations') if isinstance(f.get('cuda_allocations'), dict) else {}
    counts = [alloc.get('before'), alloc.get('after_copy'), alloc.get('after_save')]
    check('I8_ALLOC', arm, 'batch_start_copy', json.dumps(counts), 'three equal non-negative integers (no allocation)',
          all(isinstance(c, int) and c >= 0 for c in counts) and len(set(counts)) == 1)
    fa = fw.get('cuda_allocations') if isinstance(fw.get('cuda_allocations'), dict) else {}
    fcounts = [fa.get('before'), fa.get('after_copy')]
    check('I8_ALLOC', arm, 'first_forward_copy', json.dumps(fcounts), 'two equal non-negative integers (no allocation)',
          all(isinstance(c, int) and c >= 0 for c in fcounts) and len(set(fcounts)) == 1)
    nps = f.get('non_persistent_buffers') if isinstance(f.get('non_persistent_buffers'), list) else None
    devs = sorted(set([e.get('device') for e in d['entries']] + [e.get('device') for e in (nps or []) if isinstance(e, dict)]))
    check('I9_DEVICE', arm, 'devices', json.dumps(devs), 'one CUDA device (cuda:N)', len(devs) == 1 and isinstance(devs[0], str) and re.match(r'^cuda:\d+$', devs[0]) is not None)
    check('I9_DEVICE', arm, 'non_persistent_buffers_recorded', json.dumps(None if nps is None else len(nps)), 'a list (empty when there is none)', nps is not None)
    rows = rebuild.get(REBUILD_TAG[arm]) or []
    want = rows[0][0] if len(rows) == 1 else 'one RECORD %s line, found %d' % (REBUILD_TAG[arm], len(rows))  # r3: I6 = the parameter digest alone
    check('I6_REBUILD', arm, 'param_bytes_sha256_vs_rebuild_%s' % REBUILD_TAG[arm], rec_pb, want, len(rows) == 1 and rec_pb == want)
    swant = rows[0][1] if len(rows) == 1 else 'one RECORD %s line, found %d' % (REBUILD_TAG[arm], len(rows))  # r3: recorded, in no verdict
    print('RECORD I6 %s state_file_sha256_vs_rebuild_%s | observed=%s | rebuild=%s | %s (recorded only, CL613 answer 8)' % (
        arm, REBUILD_TAG[arm], sf.get('sha256'), swant, 'equal' if len(rows) == 1 and sf.get('sha256') == swant else 'DIFFERENT'))
    print('RECORD %s state file zip members %s' % (arm, (d['zip'] or 'none')[:600]))
a, b = D['v3'], D['my']
check('X1_ARMS', 'v3-my', 'param_bytes_sha256', a['fields'].get('param_bytes_sha256'), b['fields'].get('param_bytes_sha256'),
      a['fields'].get('param_bytes_sha256') is not None and a['fields'].get('param_bytes_sha256') == b['fields'].get('param_bytes_sha256'))
key = lambda e: (e.get('name'), e.get('kind'), json.dumps(e.get('shape')), e.get('dtype'), e.get('device'), e.get('sha256'))
ea, eb = [key(e) for e in a['entries']], [key(e) for e in b['entries']]
differ = [x[0] for x, y in zip(ea, eb) if x != y] + (['<counts %d/%d>' % (len(ea), len(eb))] if len(ea) != len(eb) else [])
check('X1_ARMS', 'v3-my', 'entries', 'differing %s' % json.dumps(differ[:20]), 'none, non-empty', bool(ea) and ea == eb)
npa, npb = a['fields'].get('non_persistent_buffers'), b['fields'].get('non_persistent_buffers')
check('X1_ARMS', 'v3-my', 'non_persistent_buffers', json.dumps([npa, npb])[:300], 'equal lists', isinstance(npa, list) and npa == npb)
sa = a['fields'].get('state_file', {}).get('sha256') if isinstance(a['fields'].get('state_file'), dict) else None
sb = b['fields'].get('state_file', {}).get('sha256') if isinstance(b['fields'].get('state_file'), dict) else None
check('X1_ARMS', 'v3-my', 'state_file_sha256', sa, sb, sa is not None and sa == sb)
found, incomplete = [], []
for item in ITEMS:
    for arm in ARMS:
        ok = all(results.get((item, arm), [False]))
        st = D[arm]['state_of_arm']
        print('SUMMARY %s %s %s' % (item, arm, ('PASS' if ok else 'FAIL') if st == 'read' else 'INCOMPLETE'))
        if st == 'read' and not ok:
            found.append('%s %s' % (item, arm))
        elif st != 'read':
            incomplete.append('%s %s %s' % (item, arm, st))
both = all(D[arm]['state_of_arm'] == 'read' for arm in ARMS)
ok = all(results.get(('X1_ARMS', 'v3-my'), [False]))
print('SUMMARY X1_ARMS v3-my %s' % (('PASS' if ok else 'FAIL') if both else 'INCOMPLETE'))
if both and not ok:
    found.append('X1_ARMS')
elif not both:
    incomplete.append('X1_ARMS: an arm not read in full')
print('RECORD nvidia_smi_rc %s' % [ln for ln in lines if ln.startswith('R_NVSMI_RC=')])
for ln in errors:
    print('RECORD error %s' % ln[:600])
if found and marked:
    state = 'NOT_ALL_HOLD'
elif not complete or errors or incomplete:
    state = 'INCOMPLETE'
else:
    state = 'ALL_HOLD'
print('RECORD found %s incomplete %s' % (found, incomplete[:12]))
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
