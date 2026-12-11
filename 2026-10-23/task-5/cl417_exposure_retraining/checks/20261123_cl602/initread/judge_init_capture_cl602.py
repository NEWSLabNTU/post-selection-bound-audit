"""CL602 section 1 step 4, second and third comparison: judge the saved standard output of read_init_capture_cl602_241.sh.
Written before the local test and before any send.  The expected digests are read from the 11-22 rebuild's verdict file
(checks/20261122_cl526/records/rebuild_01/verdict_AB.txt, 8d8b53b2..., lines 'RECORD mx_v2 cpu_capability=...' and 'RECORD my cpu_capability=...'),
which is checked by SHA first; nothing is typed in from memory.

Every check prints one CHECK line, observed beside expected; then one SUMMARY line per item and arm:
  D1_HOOK     the user base holds only usercustomize.py; it, and the hook SHA the capture recorded, are the frozen hook; the stop writer is frozen
  D2_FILES    exactly the three capture files; schema; the state file's SHA equals the recorded one; param_bytes_sha256 recomputed from
              param_sha.json equals the recorded one; entry counts agree
  D3_RNG      the random-state digests just before and just after the recording are equal and complete (rng_unchanged true)
  D4_ARGV     the capture was made in the replay's own entry: argv names <arm>_rp1/code/train_entry.py
  D5_REBUILD  recorded param_bytes_sha256 and initial_model_state_sha256 equal the 11-22 rebuild's for that arm (mx: mx_v2, my: my)
  D6_CROSS    M_X replay vs M_Y replay: both digests equal, and the per-entry SHAs equal
  D7_STOP     the replay ended by the registered controlled stop after epoch 1: terminal completed_controlled_stopped / controlled_stopped,
              one run_start row, one complete checkpoint at epoch 1, and the stop writer's log shows the request placed whole
Exit 0: every item holds; 10: not; 40: incomplete (no R_BEGIN or R_END, an X_ERROR, or the verdict file is not the bound one).

usage: python -I -B judge_init_capture_cl602.py STDOUT_FILE VERDICT_FILE VERDICT_SHA256"""
import hashlib, json, re, sys

H = '/home/thsxw/cl417_exposure'
ARMS = ('mx', 'my')
REBUILD_TAG = {'mx': 'mx_v2', 'my': 'my'}
HOOK_SHA = 'fe9d1bd84be899124fff1b731889e4f78f5928ea5e4aa7a87f8f65b7cbb326f9'
STOPW_SHA = '8c23445af8a6ba51ae7b041430a9c9c60971ef8f2e40e94e1fac659369d01df6'
USERBASE_FILES = ['lib/python3.10/site-packages/usercustomize.py']
CAPTURE_FILES = ['init_capture.json', 'initial_model_state.pt', 'param_sha.json']
RNG_KEYS = ['loader_generator_state_sha256', 'numpy_state_sha256', 'python_state_sha256', 'torch_state_sha256']
HEX64 = re.compile(r'^[0-9a-f]{64}$')
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
out_path, verdict_path, verdict_sha = sys.argv[1:4]

with open(verdict_path, 'rb') as f:
    vraw = f.read()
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
    print('RECORD rebuild %s lines %s' % (REBUILD_TAG[arm], json.dumps(rebuild.get(REBUILD_TAG[arm]))))

with open(out_path, 'rb') as f:
    lines = f.read().decode('utf-8', 'replace').split('\n')
complete = any(ln.startswith('R_BEGIN ') for ln in lines) and any(ln.startswith('R_END|') for ln in lines)
errors = [ln for ln in lines if ln.startswith('X_ERROR|')]


def observed(ln, n):
    """The observed= field of a reader line whose first n fields are labels; the expected= field is the last one."""
    rest = ln.split('|', n)[n]
    if not rest.startswith('observed='):
        return None
    return rest[len('observed='):].rsplit('|expected=', 1)[0]


def as_json(text):
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return '<unparsable>'


D = {}
for arm in ARMS:
    d = D[arm] = {'base': None, 'userbase': None, 'hook': None, 'stopw': None, 'capture': None, 'files': {}, 'record': {}, 'recompute': None,
                  'params': {}, 'terminal': None, 'lineage': None, 'stoplog': []}
    for ln in lines:
        if not ln.startswith('C_') or ln.split('|')[1:2] != [arm]:
            continue
        tag = ln.split('|', 1)[0]
        if tag == 'C_BASE':
            d['base'] = observed(ln, 3)
        elif tag == 'C_USERBASE':
            d['userbase'] = as_json(observed(ln, 2))
        elif tag == 'C_HOOK_FILE':
            d['hook'] = observed(ln, 2)
        elif tag == 'C_STOPW_FILE':
            d['stopw'] = observed(ln, 2)
        elif tag == 'C_CAPTURE_FILES':
            d['capture'] = as_json(observed(ln, 2))
        elif tag == 'C_FILE':
            name = ln.split('|')[2]
            m = re.match(r'^bytes (\d+) sha256 ([0-9a-f]{64})$', observed(ln, 3) or '')
            d['files'][name] = (int(m.group(1)), m.group(2)) if m else None
        elif tag == 'C_RECORD':
            d['record'][ln.split('|')[2]] = as_json(observed(ln, 3))
        elif tag == 'C_RECOMPUTE':
            m = re.match(r'^param_bytes_sha256 ([0-9a-f]{64}) entries (\d+)$', observed(ln, 2) or '')
            d['recompute'] = (m.group(1), int(m.group(2))) if m else None
        elif tag == 'C_PARAM':
            d['params'][ln.split('|')[2]] = observed(ln, 3)
        elif tag == 'C_TERMINAL':
            d['terminal'] = observed(ln, 2)
        elif tag == 'C_LINEAGE':
            d['lineage'] = observed(ln, 2)
        elif tag == 'C_STOP_LOG':
            d['stoplog'].append(observed(ln, 2))

results = {}


def check(item, who, name, obs, exp, ok):
    print('CHECK %s %s %s | observed=%s | expected=%s | %s' % (item, who, name, obs, exp, 'ok' if ok else 'MISMATCH'))
    results.setdefault((item, who), []).append(bool(ok))


for arm in ARMS:
    d, rec = D[arm], D[arm]['record']
    check('D1_HOOK', arm, 'userbase_files', json.dumps(d['userbase']), json.dumps(USERBASE_FILES), d['userbase'] == USERBASE_FILES)
    check('D1_HOOK', arm, 'installed_hook_sha256', d['hook'], HOOK_SHA, d['hook'] == HOOK_SHA)
    check('D1_HOOK', arm, 'recorded_hook_sha256', rec.get('hook_sha256'), HOOK_SHA, rec.get('hook_sha256') == HOOK_SHA)
    check('D1_HOOK', arm, 'stop_writer_sha256', d['stopw'], STOPW_SHA, d['stopw'] == STOPW_SHA)

    check('D2_FILES', arm, 'capture_files', json.dumps(d['capture']), json.dumps(CAPTURE_FILES), d['capture'] == CAPTURE_FILES)
    check('D2_FILES', arm, 'schema', rec.get('schema'), 'cl602-init-capture-v1', rec.get('schema') == 'cl602-init-capture-v1')
    state_file = (d['files'].get('initial_model_state.pt') or (None, None))[1]
    check('D2_FILES', arm, 'state_file_sha256_vs_recorded', state_file, rec.get('initial_model_state_sha256'),
          state_file is not None and state_file == rec.get('initial_model_state_sha256'))
    recomputed = (d['recompute'] or (None, None))[0]
    check('D2_FILES', arm, 'param_bytes_recomputed_vs_recorded', recomputed, rec.get('param_bytes_sha256'),
          recomputed is not None and recomputed == rec.get('param_bytes_sha256'))
    counts = [(d['recompute'] or (None, None))[1], rec.get('entries'), len(d['params'])]
    check('D2_FILES', arm, 'entries_param_file_record_lines', json.dumps(counts), 'three equal counts above 0',
          counts[0] is not None and counts[0] > 0 and counts[0] == counts[1] == counts[2])

    before, after = rec.get('rng_before'), rec.get('rng_after')
    whole = isinstance(before, dict) and sorted(before) == RNG_KEYS and all(isinstance(v, str) and HEX64.match(v) for v in before.values())
    check('D3_RNG', arm, 'rng_before_complete', json.dumps(before, sort_keys=True), 'the four digests %s, each 64 hex' % RNG_KEYS, whole)
    check('D3_RNG', arm, 'rng_after_vs_before', json.dumps(after, sort_keys=True), json.dumps(before, sort_keys=True), whole and after == before)
    check('D3_RNG', arm, 'rng_unchanged', json.dumps(rec.get('rng_unchanged')), 'true', rec.get('rng_unchanged') is True)

    argv = rec.get('argv')
    entries = [a for a in argv if isinstance(a, str) and a.rsplit('/', 1)[-1] == 'train_entry.py'] if isinstance(argv, list) else None
    want = '%s/%s_rp1/code/train_entry.py' % (H, arm)
    check('D4_ARGV', arm, 'entry_script_in_argv', json.dumps(entries), json.dumps([want]), entries == [want])

    for i, key in enumerate(('param_bytes_sha256', 'initial_model_state_sha256')):
        rows = rebuild.get(REBUILD_TAG[arm]) or []
        want = rows[0][i] if len(rows) == 1 else 'one RECORD %s line in the verdict file, found %d' % (REBUILD_TAG[arm], len(rows))
        check('D5_REBUILD', arm, '%s_vs_rebuild_%s' % (key, REBUILD_TAG[arm]), rec.get(key), want, len(rows) == 1 and rec.get(key) == want)

    term = d['terminal']
    want = 'state completed_controlled_stopped terminal_state controlled_stopped'
    check('D7_STOP', arm, 'terminal', term, want, term == want)
    m = re.match(r'^run_start (\d+) checkpoint_complete (\[.*\])$', d['lineage'] or '')
    cks = as_json(m.group(2)) if m else None
    lin_ok = bool(m) and m.group(1) == '1' and isinstance(cks, list) and [c[0] for c in cks if isinstance(c, list)] == [1] and len(cks) == 1
    check('D7_STOP', arm, 'lineage', d['lineage'], 'run_start 1 checkpoint_complete [[1, <global_step>]]', lin_ok)
    placed = [x for x in d['stoplog'] if x and ' placed ' in x and ' nlink=1 same=True ' in x]
    check('D7_STOP', arm, 'stop_request_placed', json.dumps(len(placed)), '1 placed line with nlink=1 same=True', len(placed) == 1)

a, b = D['mx']['record'], D['my']['record']
for key in ('param_bytes_sha256', 'initial_model_state_sha256'):
    check('D6_CROSS', 'mx-my', key, a.get(key), b.get(key), a.get(key) is not None and a.get(key) == b.get(key))
pa, pb = D['mx']['params'], D['my']['params']
differ = sorted(k for k in set(pa) | set(pb) if pa.get(k) != pb.get(k))
check('D6_CROSS', 'mx-my', 'per_entry_sha256', 'entries mx %d my %d differing %s' % (len(pa), len(pb), json.dumps(differ[:20])),
      'equal and non-empty', pa and pa == pb)
for arm in ARMS:
    print('RECORD %s devices %s dtypes %s entries %s model_class %s pid %s' % (
        arm, json.dumps(D[arm]['record'].get('devices')), json.dumps(D[arm]['record'].get('dtypes')), D[arm]['record'].get('entries'),
        D[arm]['record'].get('model_class'), D[arm]['record'].get('pid')))
    print('RECORD %s rng_before %s' % (arm, json.dumps(D[arm]['record'].get('rng_before'), sort_keys=True)))

holds = True
for item in ('D1_HOOK', 'D2_FILES', 'D3_RNG', 'D4_ARGV', 'D5_REBUILD', 'D7_STOP'):
    for arm in ARMS:
        ok = all(results.get((item, arm), [False]))
        holds &= ok
        print('SUMMARY %s %s %s' % (item, arm, 'PASS' if ok else 'FAIL'))
ok = all(results.get(('D6_CROSS', 'mx-my'), [False]))
holds &= ok
print('SUMMARY D6_CROSS mx-my %s' % ('PASS' if ok else 'FAIL'))
nv = [ln for ln in lines if ln.startswith('R_NVSMI_RC=')]
print('RECORD nvidia_smi_rc %s' % nv)
for ln in errors:
    print('RECORD error %s' % ln[:600])
state = 'INCOMPLETE' if (not complete or errors) else ('ALL_HOLD' if holds else 'NOT_ALL_HOLD')
print('JUDGE %s' % state)
sys.exit({'ALL_HOLD': 0, 'NOT_ALL_HOLD': 10, 'INCOMPLETE': 40}[state])
