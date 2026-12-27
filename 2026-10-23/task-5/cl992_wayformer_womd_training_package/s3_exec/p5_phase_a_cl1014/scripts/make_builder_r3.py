"""CL1014-03 Q2: build_eval_wf_r3.py = build_eval_wf_r2.py plus a scan pass over every window before anything is written.
A window that raises in the native transform, or does not give its one ego centre with the bound capacities, is listed
(key, kind, exception type, message, code location); if any is listed the builder writes nothing and exits 4.
Also writes the V8 violation copy (scan stop removed)."""
import hashlib, pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here / 'p5code_r2' / 'build_eval_wf_r2.py').read_text(encoding='utf-8')
assert hashlib.sha256(src.encode()).hexdigest() == 'bb6a9298407d5aa7bc316c8983468cb234036bfefaf22837c10277604d76d49b'
def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)
src = rep(src, 'import time\nimport types\n', 'import time\nimport traceback\nimport types\n')
src = rep(src, '"""CL1014 Wayformer WOMD P5 builder (phase A form, r2: converted root resolved once; see PLAN_AMENDMENT_01)',
          '"""CL1014 Wayformer WOMD P5 builder (r3: scan pass over every window first, CL1014-03 Q2; r2: converted root resolved once)')
src = rep(src, 'usage: python -B -s build_eval_wf_r2.py', 'usage: python -B -s build_eval_wf_r3.py')
SCAN = '''def location(exc):
    frames = traceback.extract_tb(exc.__traceback__)
    last = frames[-1]
    native = [f for f in frames if '/unitraj_copy/' in f.filename]
    deep = native[-1] if native else last
    return {'last': '%s:%d %s' % (last.filename, last.lineno, last.name),
            'native': '%s:%d %s' % (deep.filename, deep.lineno, deep.name)}


def scan(keys, sources, dataset, read_scenario, quiet):
    """CL1014-03 Q2: every window through clearing and the native transform; nothing stored. Returns the listed windows."""
    listed, count = [], 0
    for key in keys:
        path, sdc = sources[key]
        scene = read_scenario(str(path.parent), {path.name: ''}, path.name)
        count += 1
        clear_future(scene)
        assert_cleared(scene, key)
        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
            try:
                outputs, exc = dataset.process(dataset.preprocess(scene)), None
            except Exception as caught:  # noqa: BLE001 - listed, not swallowed
                outputs, exc = None, caught
        if exc is not None:
            listed.append(dict(key=key, kind='raised', type=type(exc).__name__, message=str(exc)[:300], **location(exc)))
            continue
        if outputs is None or len(outputs) != 1:
            listed.append(dict(key=key, kind='not_one_centre', type='', message='outputs=%s' % (None if outputs is None else len(outputs)), last='', native=''))
            continue
        sample, = outputs
        if str(sample['scenario_id']) != key or str(sample['center_objects_id']) != sdc \\
                or sample['obj_trajs'].shape[:2] != OBJ_SHAPE or sample['map_polylines'].shape[:2] != MAP_SHAPE:
            listed.append(dict(key=key, kind='wrong_centre_or_capacity', type='', message='%s %s %s %s' % (
                sample['scenario_id'], sample['center_objects_id'], sample['obj_trajs'].shape, sample['map_polylines'].shape), last='', native=''))
    return listed, count


def build('''
src = rep(src, '\ndef build(', '\n' + SCAN)
MAIN_OLD = '    target.mkdir(mode=0o700)\n'
MAIN_NEW = '''    t0 = time.monotonic()
    with open('scan_native_output.txt', 'x') as quiet:  # native prints of the scan pass, kept in the working folder
        listed, scanned = scan(keys, sources, dataset, read_scenario, quiet)
    print('SCAN scenes=%d listed=%d seconds=%.1f' % (scanned, len(listed), time.monotonic() - t0), flush=True)
    for row in listed:
        print('LISTED ' + json.dumps(row, sort_keys=True), flush=True)
    if listed:
        print('STOPPED %d listed windows; no cache written; target not created: %s' % (len(listed), target), flush=True)
        raise SystemExit(4)
    target.mkdir(mode=0o700)
'''
src = rep(src, MAIN_OLD, MAIN_NEW)
out = here / 'p5code_r3' / 'build_eval_wf_r3.py'
with open(out, 'w', encoding='utf-8', newline='\n') as h: h.write(src)
v8 = rep(src, '    if listed:\n        print(', '    if False:  # V8: scan stop removed in this copy\n        print(')
with open(here / 'p5code_r3' / 'build_eval_wf_r3_V8_no_scan_stop.py', 'w', encoding='utf-8', newline='\n') as h: h.write(v8)
for f in ('build_eval_wf_r3.py', 'build_eval_wf_r3_V8_no_scan_stop.py'):
    print(f, hashlib.sha256((here / 'p5code_r3' / f).read_bytes()).hexdigest())
