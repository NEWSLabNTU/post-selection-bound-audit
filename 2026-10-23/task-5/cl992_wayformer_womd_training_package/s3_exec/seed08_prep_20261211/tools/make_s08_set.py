# Seed-08 preparation (2026-12-11, message from 科研（6）): build the seed 20261008 set from the seed-07 set,
# changing only seed, device (07 MIG -> GPU1 non-MIG, values as in the seed-06 set) and run identity.
# Inputs (digests asserted): the 07 read-check config, 07 application, 07 formal config (all three as embedded in the
# executed 07 scripts) and the four 07 scripts.  Outputs (new files, 'x') in ../set/.  Prints every changed config path.
# usage: python -I -B make_s08_set.py
import base64, copy, hashlib, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
D7 = HERE.parents[1] / 'dot_cl992_t1_20261208'
OUT = HERE.parent / 'set'
sha = lambda b: hashlib.sha256(b).hexdigest()
dump = lambda x: (json.dumps(x, indent=2, ensure_ascii=False, sort_keys=True) + '\n').encode()

IN = {
    'rc7': (D7 / 'womd-s20261007-v1-readcheck.DRAFT.json', '361b116bbbf8c2390b1a27dbb56e78c3ea6c3b4590e32dc0da77d7432e4b7b15'),
    'app7': (D7 / 'DRAFT_application_womd-s20261007-v1.json', '7ee38a976007877a1e93434e7adb601ea9a9b4f41017785300f461e2ace65d16'),
    'cfg7': (D7 / 'DRAFT_womd-s20261007-v1_with_womd_application.json', '6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460'),
    'x_rc': (D7 / 'execute_s07_readcheck_142_20261210.sh', None),
    'x_launch': (D7 / 'launch_s07_formal_142_20261210.sh', None),
    'x_status': (D7 / 'read_s07_formal_status_142.sh', None),
    'x_data': (D7 / 'read_s07_data_check_142_20261210.sh', None),
}
raw = {}
for k, (p, want) in IN.items():
    raw[k] = p.read_bytes()
    print('INPUT', sha(raw[k]), p.name)
    if want:
        assert sha(raw[k]) == want, (k, sha(raw[k]))
        assert dump(json.loads(raw[k])) == raw[k], 'round trip differs: ' + k

W = '/tmp3/thsxw_wf/womd_v1'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
GPU1 = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
BUS0, BUS1 = '00000000:01:00.0', '00000001:01:00.0'
M7 = '53c1903bcff8a4e7bd429662af619e64e5ef9a168c2ce36f885bbb2d4d2f5f54'   # 07 read-check run_start manifest
M8 = '42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a'   # P10 (seed 20261008) ordered manifest


def flat(x, p=''):
    if isinstance(x, dict):
        r = {}
        for k in x:
            r.update(flat(x[k], p + '.' + k if p else k))
        return r or {p: {}}
    return {p: x}


def changed(a, b):
    fa, fb = flat(a), flat(b)
    return sorted(k for k in set(fa) | set(fb) if fa.get(k, '<absent>') != fb.get(k, '<absent>'))


def set_common(f, rid):
    f['seed']['value'] = 20261008
    f['data_order_seed']['value'] = 20261008
    f['required_process_env']['value']['PYTHONHASHSEED'] = '20261008'
    f['required_process_env']['value']['CUDA_VISIBLE_DEVICES'] = GPU1
    f['gpu_bus_id']['value'] = BUS1
    f['run_identity']['value'] = rid
    f['exp_name']['value'] = rid
    f['output_dir']['value'] = W + '/train/' + rid


# read-check config
rc7 = json.loads(raw['rc7']); rc8 = copy.deepcopy(rc7)
set_common(rc8['fields'], 'womd-s20261008-v1-readcheck')
# application
app7 = json.loads(raw['app7']); app8 = copy.deepcopy(app7)
r = app8['runs'][0]
r['seed'] = 20261008; r['run_identity'] = 'womd-s20261008-v1'; r['output_dir'] = W + '/train/womd-s20261008-v1'
r['controlled_stop']['control_path'] = '/tmp3/thsxw_wf/formal_v3_2/control/formal-s20261008-v1.stop_request.json'
assert r['devices'] == [0]
app8_b = dump(app8)
# formal config
cfg7 = json.loads(raw['cfg7']); cfg8 = copy.deepcopy(cfg7); f = cfg8['fields']
set_common(f, 'womd-s20261008-v1')
f['controlled_stop']['value']['control_path'] = r['controlled_stop']['control_path']
f['formal_run_application']['value'] = {'path': W + '/configs/application_womd-s20261008-v1.json', 'sha256': sha(app8_b)}

ALLOWED = {
    'rc': ['fields.data_order_seed.value', 'fields.exp_name.value', 'fields.gpu_bus_id.value', 'fields.output_dir.value',
           'fields.required_process_env.value.CUDA_VISIBLE_DEVICES', 'fields.required_process_env.value.PYTHONHASHSEED',
           'fields.run_identity.value', 'fields.seed.value'],
    'app': ['runs', ],
}
d_rc = changed(rc7, rc8); d_cfg = changed(cfg7, cfg8)
assert d_rc == ALLOWED['rc'], d_rc
assert d_cfg == sorted(ALLOWED['rc'] + ['fields.controlled_stop.value.control_path', 'fields.formal_run_application.value.path',
                                         'fields.formal_run_application.value.sha256']), d_cfg
# the application holds a list; compare its single run field by field
d_app = sorted(k for k in set(app7['runs'][0]) | set(app8['runs'][0]) if app7['runs'][0].get(k) != app8['runs'][0].get(k))
assert d_app == ['controlled_stop', 'output_dir', 'run_identity', 'seed'], d_app
assert {k: v for k, v in app7.items() if k != 'runs'} == {k: v for k, v in app8.items() if k != 'runs'}
rc8_b, cfg8_b = dump(rc8), dump(cfg8)
for n, d in (('readcheck', d_rc), ('formal', d_cfg), ('application runs[0]', d_app)):
    print('CHANGED', n, len(d), d)


def edit(text, subs, name):
    for old, new, n in subs:
        c = text.count(old)
        assert c == n, (name, old, c, n)
        text = text.replace(old, new)
    for bad in ('20261007', 's07', 'S07', 'WOMD07', MIG, M7, 'Enabled', 'cl807'):
        assert bad not in text, (name, bad)
    return text


def payload(text, tag, data):
    lines = text.split('\n')
    i = [j for j, l in enumerate(lines) if l.endswith("<<'%s'" % tag)]
    assert len(i) == 1 and lines[i[0] + 2] == tag, (tag, i)
    lines[i[0] + 1] = base64.b64encode(data).decode('ascii')
    return '\n'.join(lines)


t = raw['x_rc'].decode('utf-8')
t = payload(t, 'CONFIG', rc8_b)
x_rc = edit(t, [
    ('rid=womd-s20261007-v1-readcheck', 'rid=womd-s20261008-v1-readcheck', 1),
    ('expect=361b116bbbf8c2390b1a27dbb56e78c3ea6c3b4590e32dc0da77d7432e4b7b15', 'expect=' + sha(rc8_b), 1),
    ('want_gpu=' + MIG, 'want_gpu=' + GPU1, 1),
    ('test "$(nvidia-smi -i 0 --query-gpu=pci.bus_id,mig.mode.current --format=csv,noheader)" = "%s, Enabled"' % BUS0,
     'test "$(nvidia-smi -i 1 --query-gpu=pci.bus_id,mig.mode.current --format=csv,noheader)" = "%s, Disabled"' % BUS1, 1),
    ('test -z "$(nvidia-smi -i 0 --query-compute-apps', 'test -z "$(nvidia-smi -i 1 --query-compute-apps', 1),
    ('test "$(cat /tmp3/thsxw_wf/cl807/s08_production_prep_r1/production_exec_01/exit.txt)" = 0\n'
     'test -s /tmp3/thsxw_wf/cl807/production_s20261008_r1/records/PRODUCTION_PREDICTION_MANIFEST.json\n',
     'compgen -G "/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/*/run_end_record.json"\n', 1),
    ("('womd-s20261007-v1-readcheck','segment')", "('womd-s20261008-v1-readcheck','segment')", 1),
], 'readcheck')

t = raw['x_launch'].decode('utf-8')
t = payload(t, 'APPLICATION', app8_b)
t = payload(t, 'CONFIG', cfg8_b)
x_launch = edit(t, [
    ('root="$w/train/womd-s20261007-v1"', 'root="$w/train/womd-s20261008-v1"', 1),
    ('work="$w/launch/formal-s07-v1"', 'work="$w/launch/formal-s08-v1"', 1),
    ('app="$w/configs/application_womd-s20261007-v1.json"', 'app="$w/configs/application_womd-s20261008-v1.json"', 1),
    ('cfg="$w/configs/womd-s20261007-v1-application-corrected.json"', 'cfg="$w/configs/womd-s20261008-v1-application-corrected.json"', 1),
    ('cs=6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460', 'cs=' + sha(cfg8_b), 1),
    ('as=7ee38a976007877a1e93434e7adb601ea9a9b4f41017785300f461e2ace65d16', 'as=' + sha(app8_b), 1),
    ('formal-s20261007-v1.stop_request.json', 'formal-s20261008-v1.stop_request.json', 1),
    ("grep -F '%s'" % MIG, "grep -F '%s'" % GPU1, 1),
    ("[[ \"$(nvidia-smi -i 0 --query-gpu=pci.bus_id,mig.mode.current --format=csv,noheader)\" = '%s, Enabled' ]]" % BUS0,
     "[[ \"$(nvidia-smi -i 1 --query-gpu=pci.bus_id,mig.mode.current --format=csv,noheader)\" = '%s, Disabled' ]]" % BUS1, 1),
    ('[[ -z "$(nvidia-smi -i 0 --query-compute-apps', '[[ -z "$(nvidia-smi -i 1 --query-compute-apps', 1),
    ("values['data_order_seed']==20261007", "values['data_order_seed']==20261008", 1),
    ("values['run_identity']=='womd-s20261007-v1'", "values['run_identity']=='womd-s20261008-v1'", 1),
    ("read='/tmp3/thsxw_wf/womd_v1/configs/womd-s20261007-v1-readcheck.json'",
     "read='/tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-readcheck.json'", 1),
    ("start['manifest_sha256']=='%s'" % M7, "start['manifest_sha256']=='%s'" % M8, 1),
    ('WOMD07_FORMAL_SUBMITTED_PID', 'WOMD08_FORMAL_SUBMITTED_PID', 1),
], 'launch')

x_status = edit(raw['x_status'].decode('utf-8'), [
    ('work="$w/launch/formal-s07-v1"', 'work="$w/launch/formal-s08-v1"', 1),
    ('root="$w/train/womd-s20261007-v1"', 'root="$w/train/womd-s20261008-v1"', 1),
    ('nvidia-smi -i 0 --query-compute-apps', 'nvidia-smi -i 1 --query-compute-apps', 1),
    ("start['root_id']=='womd-s20261007-v1'", "start['root_id']=='womd-s20261008-v1'", 1),
    ("start['manifest_sha256']=='%s'" % M7, "start['manifest_sha256']=='%s'" % M8, 1),
    ('WOMD07_', 'WOMD08_', 7),
], 'status')

x_data = edit(raw['x_data'].decode('utf-8'), [
    ("womd_v1/train/womd-s20261007-v1-readcheck')", "womd_v1/train/womd-s20261008-v1-readcheck')", 1),
    ("name='womd-s20261007-v1-readcheck'", "name='womd-s20261008-v1-readcheck'", 1),
], 'datacheck')

OUT.mkdir(exist_ok=True)
for name, b in (('womd-s20261008-v1-readcheck.json', rc8_b), ('application_womd-s20261008-v1.json', app8_b),
                ('womd-s20261008-v1-application-corrected.json', cfg8_b),
                ('execute_s08_readcheck_142.sh', x_rc.encode()), ('launch_s08_formal_142.sh', x_launch.encode()),
                ('read_s08_formal_status_142.sh', x_status.encode()), ('read_s08_data_check_142.sh', x_data.encode())):
    with open(OUT / name, 'xb') as fh:
        fh.write(b)
    print('OUTPUT', sha(b), name, len(b))
