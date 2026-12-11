"""CL v0.83.4 (derived from tests_v0833/rehearse_c2_tools_wsl.py, kept unchanged), tree /var/tmp/cl834_c2.  Changed only
where D-q / D-s / approval note item 4 change it:
  * the deployed state is made the way the server got it: S1 runs the v0.83.3 remote script (cl83_3_c2_tools a74baa8d,
    used read-only, its v0.83.3 deploy payload) in deploy mode on the fixture -- it writes the code dir and config and
    stops with exit 5; its bound_files `bad` is itemized and includes SERIAL_CONFIG_C2_DRAFT.json (the stage B finding);
  * W0 / W8: the v0.83.4 deploy mode, with a complete deploy-shaped payload (file items included), before and after
    S1: exit 2, the only row is `done` (deployed false), nothing written, no ledger contact (v0.83.3: W0 a pre-deploy
    refusal, W1 the deploy itself, W8 a pre-deploy refusal);
  * every v0.83.4 preflight / launch: bound_files_present_and_equal is NOT taken as a whole as "fixture inherent":
    each `bad` item is listed with its reason class -- `absent_in_fixture` (a real file the fixture does not have)
    or another class (present with other content, non-absolute, ...) -- and the case passes only if every item is
    absent_in_fixture, none is non-absolute, the provenance item is recorded (not looked up) and the 168 server
    bindings are the ones observed; the S1 list minus SERIAL_CONFIG_C2_DRAFT.json must equal it exactly;
  * W7: the launch-path waiver no longer waives that criterion whole: it waives it only if its `bad` list equals the
    itemized absent_in_fixture list exactly (plus the two statvfs gates, unchanged);
  * W10: the two history judges on the real fixture outputs: deployed_attempt_problems (v0.83.3 judge) on S1 -- the
    same event chain as the server's, exit 5, deployed and verified, refused only because its stop_reasons / bad are
    the fixture's, not the registered ones; deploy_attempt_problems (retry gate) on S1 refuses; on the v0.83.4 W0
    output both refuse (exit 2, no deploy rows).
CL v0.83.3 (derived from tests_v0832/rehearse_c2_tools_wsl.py, kept unchanged): the same W0-W10 on the v0.83.3
tools, tree /var/tmp/cl833_c2; W9 additionally records the parent's exe form and the stat of its running file (the
name-only user manager runs the root-owned python3, so parent_exe_target_root_owned holds there and W9 still stops on
the path / PPID / cgroup evidence).  The deleted-exe case on a real kernel is wsl_dk_real_kernel.py.
CL v0.83.2 (derived from tests_v0831/rehearse_c2_tools_wsl.py, kept unchanged; tree /var/tmp/cl832_c2): W0-W8 as
in v0.83.1, plus W9 -- a non-dumpable process whose cmdline is exactly `(sd-pam)` under a process that only CLAIMS to
be the user manager (argv[0] /lib/systemd/systemd, `--user`, but exe python3, not a child of pid 1, not in a
user@<uid>.service cgroup) must stop, and records whether /proc/<pid>/cgroup is readable for a non-dumpable process on
a real /proc -- and W10 -- the runner's deploy-retry gate applied to the real W0 output (pre-deploy refusal: retry
allowed) and the real W1 output (deployed: refused).  The (sd-pam) PASS path needs a real systemd --user parent (exe
the system systemd binary) and is covered by the fake-/proc unit tests only.
CL v0.83.1: WSL rehearsal of remote_c2_v4_1.py with the REAL v4.1 driver on a fixture server tree -- no server.

Ubuntu-22.04, python3.10, uid 1000, real /proc.  Tree /var/tmp/cl831_c2/P (removed afterwards):
  * v4 code dir: the 11 v4 files + inputs/ (4), 0444 (the real files); c_dir: the real cross_stage_ledger.py 81af7620
    and a fake ledger daemon production_entry.py started exactly as the payload's daemon argv (`/usr/bin/python3 -B
    <c_dir>/production_entry.py --config <P>/configs/.../production.json serve`), answering `status` only and
    logging every request; unitraj_root with the local upstream LF copies; the interpreter as a venv-style layout
    with the numpy stand-in of the stage-B3 rehearsal; fake nvidia-smi / loginctl / systemctl on PATH;
  * fixture products / receipts for batches 6, 7, 9-20 (COMMITTED), 8 (ACCEPTANCE record), the dev-v1 residual and
    its failure receipt (the real 49df3b1b receipt with the fixture residual values put in), commit-token sources for
    batches 2-5, two isolation SQLite ledgers, a supplement code dir and control-dir supplement/;
  * the remote script runs under a non-dumpable same-uid ancestor named `sshd: thsxw@notty` (prctl) -> `sh -c
    <python> -B -I -`, the server's chain shape, so rule 2 is exercised on a real /proc.
Fixture config / payload = the real ones with the server prefix replaced and only fixture values replaced
(key-diffed in the output).  Three criteria cannot hold on any local fixture and are expected as the ONLY stops of a
real run: bound_files_present_and_equal (~150 real data files absent), four_gates_A_driver / four_gates_B_including_next
(statvfs free of this disk << 4 TB).  The launch-path case W7 alone runs under a rehearsal wrapper that marks exactly
those three as waived (recorded) so the real launcher path is reached; every other run is the unmodified script."""
import base64
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
V4 = T5 / 'cl75_driver_v4'
V41 = T5 / 'cl83_driver_v4_1'
sys.path[:0] = [str(TOOLS), str(V41 / 'config'), str(V4 / 'stage_b3'), str(T5 / 'cl81_c2_resume')]
import run_c2_v4_1 as R  # noqa: E402
import build_v4_1_config as BC  # noqa: E402
import rehearse_stage_b3_wsl as RB3  # noqa: E402
from build_c2_config import key_diff  # noqa: E402

V833 = T5 / 'cl83_3_c2_tools'
assert hashlib.sha256((V833 / 'run_c2_v4_1.py').read_bytes()).hexdigest() == 'fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8'
assert hashlib.sha256((V833 / 'remote_c2_v4_1.py').read_bytes()).hexdigest() == 'a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda'
_spec = importlib.util.spec_from_file_location('run_c2_v4_1_v0833', str(V833 / 'run_c2_v4_1.py'))
R3 = importlib.util.module_from_spec(_spec)  # the v0.83.3 runner, used read-only to build its deploy payload (S1)
_spec.loader.exec_module(R3)
T = '/var/tmp/cl834_c2'
P = T + '/P'
KILL = '[/]var/tmp/cl834_c2/'      # pkill -f pattern that does not match the shell running pkill itself
LAST = {}                          # raw stdout and stdin SHA of the last run_case (W10)
FAKE_UM = r'''
import os, subprocess, sys, time
# argv[0] is set to /lib/systemd/systemd by `exec -a`, argv has --user: a user manager by name only (exe is python3)
here = os.path.dirname(os.path.abspath(__file__))
child = subprocess.Popen(['(sd-pam)'], executable='/usr/bin/python3', stdin=open(os.path.join(here, 'sdpam_child.py')))
open(os.path.join(here, 'sdpam.pid'), 'w').write(str(child.pid))
time.sleep(600)
'''
SDPAM_CHILD = r'''
import ctypes, signal, time
libc = ctypes.CDLL(None)
libc.prctl(1, signal.SIGTERM, 0, 0, 0)   # PR_SET_PDEATHSIG: goes when the fake user manager goes
libc.prctl(15, b'(sd-pam)', 0, 0, 0)     # PR_SET_NAME
libc.prctl(4, 0, 0, 0, 0)                # PR_SET_DUMPABLE 0
time.sleep(600)
'''
SERVER_P = R.P
FIXTURE_INHERENT = {'bound_files_present_and_equal', 'four_gates_A_driver', 'four_gates_B_including_next'}
SRC048 = T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets'
NS = R.remote_module()
NS3 = R3.remote_module()

FAKE_DAEMON = r'''
import json, os, socket, sys
cfg = json.load(open(sys.argv[sys.argv.index('--config') + 1]))
if os.path.exists(cfg['path']):
    os.unlink(cfg['path'])
s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.bind(cfg['path'])
s.listen(8)
while True:
    k, _ = s.accept()
    with k, k.makefile('rb') as r:
        req = json.loads(r.readline().decode())
        with open(cfg['log'], 'a') as h:
            h.write(json.dumps(req, sort_keys=True) + '\n')
        resp = ({'ok': True, 'result': cfg['status']} if req.get('op') == 'status'
                else {'ok': False, 'error': {'code': 'REHEARSAL_STATUS_ONLY', 'message': 'only status'}})
        k.sendall((json.dumps(resp) + '\n').encode())
'''
SSHD_LIKE = r'''
import ctypes, subprocess, sys
libc = ctypes.CDLL(None)
libc.prctl(15, b'sshd', 0, 0, 0)      # PR_SET_NAME
libc.prctl(4, 0, 0, 0, 0)             # PR_SET_DUMPABLE 0: same uid can no longer read fd / exe / cwd
sys.exit(subprocess.run(['sh', '-c', sys.argv[1]], stdin=sys.stdin).returncode)
'''
SLEEPER = r'''
import ctypes, os, sys, time
mode = sys.argv[1]
if mode == 'nondump':
    libc = ctypes.CDLL(None); libc.prctl(15, b'sshd', 0, 0, 0); libc.prctl(4, 0, 0, 0, 0)
if mode == 'holder':
    f = open(open(sys.argv[2]).read().strip(), 'rb')    # the path comes from a file: not on the command line
time.sleep(float(os.environ.get('SLEEP', '600')))
'''
BIN = {'nvidia-smi': '#!/bin/sh\necho "fixture nvidia-smi (WSL rehearsal stand-in)"\nexit 0\n',
       'loginctl': '#!/bin/sh\nprintf "UID=1000\\nName=thsxw\\nState=active\\nLinger=no\\nSessions=1\\n"\n',
       'systemctl': '#!/bin/sh\n[ "$1 $2" = "--user is-system-running" ] && echo running && exit 0\nexit 1\n'}
ISO = r'''
import sqlite3, sys
for path, with_table in ((sys.argv[1] + '/a/test.sqlite3', True), (sys.argv[1] + '/b/other.sqlite3', False)):
    con = sqlite3.connect(path)
    if with_table:
        con.execute('CREATE TABLE reservations (token TEXT, state TEXT, reserved_bytes INTEGER, actual_written_bytes INTEGER)')
        con.execute("INSERT INTO reservations VALUES ('t1', 'ACTIVE', 1000, 10), ('t2', 'COMMITTED', 5, 5)")
    else:
        con.execute('CREATE TABLE other (x INTEGER)')
    con.commit()
    con.close()
'''
GEN = r'''
import hashlib, json, os, pathlib, sys
spec = json.load(open(sys.argv[1]))
sys.path[:0] = [spec['v4_code_dir'], spec['c_dir']]
import cross_stage_ledger as C
import d_parent as D
out = {'committed': {}, 'rows': [], 'dispatch': {}}
def product(root, names):
    os.makedirs(root)
    for n in names:
        open(os.path.join(root, n), 'wb').write(('fixture ' + n + ' ' + root).encode() * 7)
for p in spec['prior_committed']:
    product(p['output_root'], ['0.h5', 'provenance.jsonl', 'gate_report.json'])
    tree = C._tree_state(pathlib.Path(p['output_root']))
    rx = {'status': 'COMMITTED', 'token': p['token'], 'batch_id': p['batch_id'], 'fixture': True, 'steps': [
        {'step': 'two_snapshots', 'first': tree, 'second': tree},
        {'step': 'commit', 'manifest_sha256': D.sha256_manifest(pathlib.Path(p['output_root'])), 'post_commit_tree_equal': True}]}
    os.makedirs(os.path.dirname(p['receipt']), exist_ok=True)
    raw = json.dumps(rx, sort_keys=True).encode()
    open(p['receipt'], 'xb').write(raw)
    out['committed'][p['batch_id']] = hashlib.sha256(raw).hexdigest()
    out['rows'].append({'token': p['token'], 'state': 'COMMITTED', 'stage': 'autobot_h5', 'reserved_bytes': 10 ** 9,
                        'actual_written_bytes': tree['actual_allocated_bytes'], 'task_id': p['task_id'], 'output_root': p['output_root'], 'component': 'c'})
a = spec['accepted']
product(a['output_root'], ['0.h5', 'provenance.jsonl', 'gate_report.json'])
ap = pathlib.Path(a['output_root'])
tree = C._tree_state(ap)
rec = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': a['token'], 'batch_id': a['batch_id'], 'output_root': a['output_root'],
       'rule_version': spec['rule_version'], 'approved_contract_sha256': spec['approved_contract_sha256'], 'task_id': a['task_id'],
       'tree_state_sha256': tree['tree_state_sha256'], 'h5_sha256': hashlib.sha256((ap / '0.h5').read_bytes()).hexdigest(),
       'provenance_sha256': hashlib.sha256((ap / 'provenance.jsonl').read_bytes()).hexdigest(),
       'close_held': {'committed_residual_bytes': tree['actual_allocated_bytes']}, 'fixture': True}
os.makedirs(os.path.dirname(a['acceptance_record']), exist_ok=True)
raw = json.dumps(rec, sort_keys=True).encode()
open(a['acceptance_record'], 'xb').write(raw)
out['acceptance_sha256'] = hashlib.sha256(raw).hexdigest()
out['rows'].append({'token': a['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 29266132992,
                    'actual_written_bytes': tree['actual_allocated_bytes'], 'task_id': a['task_id'], 'output_root': a['output_root'], 'component': 'c'})
d = spec['dev']
product(d['output_root'], ['0.h5', 'provenance.jsonl', 'native.log', 'checker.stdout.json', 'gate_report.json', 'file_list.pkl'])
dtree = C._tree_state(pathlib.Path(d['output_root']))
out['dev_tree'] = dtree
rx = json.load(open(d['real_receipt']))
for s in rx['steps']:
    if s['step'] == 'close_held':
        s['result']['residual'] = dtree
        s['result']['committed_residual_bytes'] = dtree['actual_allocated_bytes']
    if s['step'] == 'hold':
        s['result']['actual_written_bytes'] = dtree['actual_allocated_bytes']
rx['ledger_actual_written_bytes'] = dtree['actual_allocated_bytes']
os.makedirs(os.path.dirname(d['receipt']), exist_ok=True)
raw = json.dumps(rx, sort_keys=True, indent=1).encode()
open(d['receipt'], 'xb').write(raw)
out['dev_receipt_sha256'] = hashlib.sha256(raw).hexdigest()
for b in spec['dispatch']:
    os.makedirs(os.path.dirname(b['path']), exist_ok=True)
    raw = json.dumps({'recordings': [{'token': t} for t in b['recordings']], 'index_reservations': [{'token': t} for t in b['index']],
                      'fixture': True}, sort_keys=True).encode()
    open(b['path'], 'xb').write(raw)
    out['dispatch'][b['batch_id']] = hashlib.sha256(raw).hexdigest()
sup = spec['control'] + '/supplement/fixture'
os.makedirs(sup)
open(sup + '/SUPPLEMENT_fixture.json', 'x').write('{"fixture": true}')
open(spec['control'] + '/progress.jsonl', 'x').write('{"fixture": true}\n')
os.makedirs(spec['supplement_code_dir'])
open(spec['supplement_code_dir'] + '/supplement_committed.py', 'x').write('# fixture\n')
print(json.dumps(out))
'''
LISTING = r'''
import base64, json, sys
ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'x'}
exec(compile(open(sys.argv[1]).read(), 'remote_c2_v4_1.py', 'exec'), ns)
print(json.dumps(ns['listing'](sys.argv[2])))
'''
WAIVE = r'''
ns = {'PAYLOAD_B64': PB64, '__name__': 'remote_c2_v4_1'}
exec(compile(open(SRC).read(), 'remote_c2_v4_1.py', 'exec'), ns)
real = ns['decide_c2_v4_1']
ITEMS = ALLOWED_BAD
def waived(*a, **k):
    v = real(*a, **k)
    for name in WAIVED:
        c = v['checks'][name]
        if name == 'bound_files_present_and_equal' and not (sorted(c['bad']) == ITEMS and c['non_absolute'] == []
                                                          and c['provenance'].get('item') and not c['provenance'].get('problems')):
            v['checks'][name] = dict(c, rehearsal_not_waived='bad list is not exactly the itemized absent_in_fixture list')
            continue
        v['checks'][name] = {'ok': True, 'rehearsal_waived': True, 'real_ok': c['ok'],
                             'waived_items': c.get('bad') if name == 'bound_files_present_and_equal' else None}
    v['stop_reasons'] = [n for n, c in v['checks'].items() if not c['ok']]
    v['all_pass'] = not v['stop_reasons']
    v['rehearsal_waived'] = sorted(WAIVED)
    return v
ns['decide_c2_v4_1'] = waived
import sys
sys.exit(ns['main']())
'''


def sha(b): return hashlib.sha256(b).hexdigest()


def wsl_ok(cmd, stdin=None, timeout=900):
    cp = RB3.wsl(cmd, stdin=stdin, timeout=timeout)
    assert cp.returncode == 0, (cmd[:300], cp.stdout.decode()[-800:], cp.stderr.decode()[-1500:])
    return cp


def prefix(obj):
    return json.loads(json.dumps(obj).replace(SERVER_P, P))


def setup():
    cfg = prefix(json.loads(R.bound('config')))
    env = cfg['python'].rsplit('/bin/', 1)[0]
    ur = cfg['unitraj_root'] + '/unitraj'
    v4code, control = prefix(json.loads(R.bound('manifest_v4')))['code_dir'], cfg['control_dir']
    RB3.wsl('pkill -u $(id -u) -f "%s"' % KILL)  # alone: any other copy of the path in the same command line would match
    cmds = ['rm -rf %s' % T,
            'mkdir -p %s/bin %s/jobs %s/inputs %s %s/data/h5 %s/runtime/cross_stage_scheduler_v1 %s %s/datasets %s/utils %s/configs/task_C_cross_stage_ledger_v1_0 %s/isolation/a %s/isolation/b'
            % (T, T, v4code, control, P, P, cfg['c_dir'], ur, ur, P, P, P),
            'mkdir -p %s/bin %s/lib/python3.10/site-packages/numpy' % (env, env), 'ln -s /usr/bin/python3 %s' % cfg['python'],
            'printf "home = /usr/bin\\ninclude-system-site-packages = false\\nversion = 3.10.12\\n" > %s/pyvenv.cfg' % env]
    for name, src in RB3.SOURCES.items():  # the v4 dir: its own 11 files (serial_driver v4 567968a6)
        cmds.append('cp %s %s/%s' % (RB3.win2wsl(src / name), v4code, name))
    for name, src in RB3.INPUTS.items():
        cmds.append('cp %s %s/inputs/%s' % (RB3.win2wsl(src), v4code, name))
    cmds.append('cp %s %s/cross_stage_ledger.py' % (RB3.win2wsl(RB3.LEDGER_PY), cfg['c_dir']))
    for rel, src in (('datasets/base_dataset.py', SRC048 / 'base_dataset.py'), ('datasets/autobot_dataset.py', SRC048 / 'autobot_dataset.py')):
        cmds.append('cp %s %s/%s' % (RB3.win2wsl(src), ur, rel))
    cmds.append('chmod 0444 %s/*.py %s/inputs/*' % (v4code, v4code))
    wsl_ok(' && '.join(cmds))
    for rel in ('datasets/common_utils.py', 'datasets/types.py', 'utils/__init__.py', 'utils/visualization.py'):
        wsl_ok('cat > %s/%s' % (ur, rel), stdin=(R.VENDOR / 'unitraj' / rel).read_bytes().replace(b'\r\n', b'\n'))
    wsl_ok('cat > %s/lib/python3.10/site-packages/numpy/__init__.py' % env, stdin=RB3.NUMPY_STANDIN.encode())
    for name, text in BIN.items():
        wsl_ok('cat > %s/bin/%s && chmod +x %s/bin/%s' % (T, name, T, name), stdin=text.encode())
    for name, text in (('production_entry.py', FAKE_DAEMON),):
        wsl_ok('cat > %s/%s' % (cfg['c_dir'], name), stdin=text.encode())
    for name, text in (('sshd_like.py', SSHD_LIKE), ('jobs/sleeper.py', SLEEPER), ('iso.py', ISO), ('gen.py', GEN), ('listing.py', LISTING),
                       ('jobs/um.py', FAKE_UM), ('jobs/sdpam_child.py', SDPAM_CHILD)):
        wsl_ok('cat > %s/%s' % (T, name), stdin=text.encode())
    wsl_ok('cat > %s/jobs/serial_driver.py' % T, stdin=SLEEPER.encode())  # a sleeper named like the driver
    wsl_ok('python3 %s/iso.py %s/isolation' % (T, P))
    wsl_ok('cat > %s/remote_c2_v4_1.py' % T, stdin=(TOOLS / 'remote_c2_v4_1.py').read_bytes())
    wsl_ok('cat > %s/remote_c2_v4_1_v0833.py' % T, stdin=(V833 / 'remote_c2_v4_1.py').read_bytes())
    return cfg


def fixtures(cfg):
    seq = {e['batch_id']: e for e in cfg['sequence']}
    acc = cfg['resume']['accepted'][0]
    e = cfg['resume']['stopped_pending_ruling'][0]
    spec = {'v4_code_dir': prefix(json.loads(R.bound('manifest_v4')))['code_dir'], 'c_dir': cfg['c_dir'], 'control': cfg['control_dir'],
            'supplement_code_dir': P + '/code/task_CL76_supplement_v1',
            'prior_committed': [{'batch_id': p['batch_id'], 'token': p['token'], 'task_id': p['task_id'], 'output_root': p['output_root'],
                                 'receipt': p['receipt']['path']} for p in cfg['resume']['prior_committed']],
            'accepted': {**acc, 'task_id': seq[acc['batch_id']]['task_id']}, 'rule_version': cfg['rule_version'],
            'approved_contract_sha256': cfg['approved_contract_sha256'],
            'dev': {'output_root': e['output_root'], 'receipt': e['failure_receipt']['path'], 'real_receipt': T + '/real_dev_receipt.json'},
            'dispatch': [{'batch_id': b, 'path': seq[b]['commit_tokens']['source']['path'], 'recordings': seq[b]['commit_tokens']['recordings'],
                          'index': seq[b]['commit_tokens']['index']} for b in NS['PLAN'] if seq[b]['commit_tokens'].get('source')]}
    wsl_ok('cat > %s/real_dev_receipt.json' % T, stdin=R.bound('dev_receipt'))
    wsl_ok('cat > %s/spec.json' % T, stdin=json.dumps(spec).encode())
    cp = wsl_ok('python3 -B %s/gen.py %s/spec.json' % (T, T))
    return json.loads(cp.stdout.decode().strip().splitlines()[-1])


def fixture_config(cfg, fx):
    r = copy.deepcopy(cfg)
    for p in r['resume']['prior_committed']:
        p['receipt']['sha256'] = fx['committed'][p['batch_id']]
    for e in r['sequence']:
        if e['batch_id'] in fx['dispatch']:
            e['commit_tokens']['source']['sha256'] = fx['dispatch'][e['batch_id']]
    e = r['resume']['stopped_pending_ruling'][0]
    e['expected_tree_state_sha256'] = fx['dev_tree']['tree_state_sha256']
    e['committed_residual_bytes'] = fx['dev_tree']['actual_allocated_bytes']
    e['failure_receipt']['sha256'] = e['close_held_receipt']['sha256'] = fx['dev_receipt_sha256']
    srcs = [(BC.NOTE[0].name, BC.NOTE[1], BC.MUST_CONTAIN[BC.NOTE[0].name]), (BC.PROMPT[0].name, BC.PROMPT[1], BC.MUST_CONTAIN[BC.PROMPT[0].name])]
    rec_raw = json.dumps(BC.make_ruling_record(e, r['execution_list'], srcs), sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    e['ruling_record']['sha256'] = sha(rec_raw)
    raw = json.dumps(r, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    return r, raw, rec_raw, key_diff(cfg, r)


def status_for(cfg, fx):
    e = cfg['resume']['stopped_pending_ruling'][0]
    seq = {x['batch_id']: x for x in cfg['sequence']}
    rows = [{'token': R.OLD_HELD, 'state': 'HELD', 'stage': 'autobot_h5', 'reserved_bytes': 1073741824, 'actual_written_bytes': 0,
             'task_id': 'old', 'output_root': R.OLD_HELD_ROOT.replace(SERVER_P, P), 'component': 'c'}] + fx['rows']
    rows.append({'token': e['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 25968029696,
                 'actual_written_bytes': fx['dev_tree']['actual_allocated_bytes'], 'task_id': e['task_id'], 'output_root': e['output_root'],
                 'component': 'cl63_full_autobot_h5'})
    for b in NS['PLAN']:
        ct = seq[b]['commit_tokens']
        for t in list(ct['recordings']) + list(ct['index']):
            want = (ct.get('expected_ledger') or {}).get(t, {})
            rows.append({'token': t, 'state': 'COMMITTED', 'stage': want.get('stage', 'scenes'), 'reserved_bytes': 1, 'actual_written_bytes': 1,
                         'task_id': want.get('task_id', 'task-' + t), 'output_root': want.get('output_root', P + '/data/scenarionet/' + t), 'component': 'c'})
    return {'schema': 'cross-stage-ledger-status-v1', 'inflight_unwritten_bytes': 1073741824, 'reserve_free_bytes': 4000000000000,
            'stages': {'autobot_h5': {'cap_bytes': 1100000000000, 'committed_bytes': 439482978304, 'fixed_overhead_bytes': 4294967296, 'reserved_bytes': 1073741824},
                       'scenes': {'cap_bytes': 900000000000, 'committed_bytes': 1, 'fixed_overhead_bytes': 1, 'reserved_bytes': 0},
                       'wayformer_h5': {'cap_bytes': 2250000000000, 'committed_bytes': 1, 'fixed_overhead_bytes': 1, 'reserved_bytes': 0}},
            'reservations': rows}


def fixture_payload(mode, rcfg, rraw, rec_raw, fx, control_expected, runner=None):
    """v0.83.4: runner R3 builds the v0.83.3 deploy payload (S1); the v0.83.4 deploy-shaped payload is the preflight
    one with the file items and mode deploy (the v0.83.4 runner builds no deploy payload)."""
    runner = runner or R
    if runner is R and mode == 'deploy':
        real = dict(prefix(R.build_payload('preflight', with_files=True)), mode='deploy')
    else:
        real = prefix(runner.build_payload(mode))
    p = copy.deepcopy(real)
    p['config_sha256'] = sha(rraw)
    p['ruling_files']['ruling/RESUME_EXCEPTION_RULING_dev-v1.json'] = sha(rec_raw)
    if 'file_items' in p:
        p['file_items']['ruling/RESUME_EXCEPTION_RULING_dev-v1.json'] = R.item(rec_raw)
        p['config_item'] = R.item(rraw)
    p['control_expected'] = control_expected
    e = rcfg['resume']['stopped_pending_ruling'][0]
    p['dev'].update(failure_receipt_sha256=e['failure_receipt']['sha256'], expected_tree_state_sha256=e['expected_tree_state_sha256'],
                    committed_residual_bytes=e['committed_residual_bytes'])
    p['committed_billed'] = {r_['batch_id']: [r_['token'], next(x for x in fx['rows'] if x['token'] == r_['token'])['actual_written_bytes']]
                             for r_ in rcfg['resume']['prior_committed']}
    p['acceptance_sha256'] = fx['acceptance_sha256']
    p['bound_count'] = len(NS['provenance_split'](rcfg)[0]) if runner is R else len(NS3['bindings'](rcfg))
    changed = sorted(k for k in set(p) | set(real) if p.get(k) != real.get(k))
    return p, changed


def tree(path):
    return RB3.wsl('cd %s 2>/dev/null && find . -path ./runtime/cross_stage_scheduler_v1 -prune -o -printf "%%y %%p %%s %%m %%T@\\n" | sort | sha256sum' % path).stdout.decode().strip()


def write_daemon_config(cfg, status):
    """Once, before the first case (rewriting it per case would change the P tree between before / after)."""
    daemon_cfg = {'path': cfg['endpoint']['path'], 'log': T + '/ledger_ops.jsonl', 'status': status}
    wsl_ok('cat > %s/configs/task_C_cross_stage_ledger_v1_0/production.json' % P, stdin=json.dumps(daemon_cfg).encode())


def run_case(cfg, payload, extras=(), waive=False, wait_driver=False, remote=None, allowed_bad=None):
    """One remote call under the sshd-like chain, with the fake daemon (and optional extra processes) running.
    remote: the remote script (default this version's); allowed_bad: the itemized list the W7 waiver may accept."""
    body = {k: v for k, v in payload.items() if k != '__status__'}
    pb64 = base64.b64encode(json.dumps(body, sort_keys=True).encode('utf-8')).decode('ascii')
    if waive:
        script = WAIVE.replace('PB64', repr(pb64)).replace('SRC', repr(T + '/remote_c2_v4_1.py')).replace('WAIVED', repr(sorted(FIXTURE_INHERENT))) \
            .replace('ALLOWED_BAD', repr(sorted(allowed_bad or [])))
    else:
        script = 'PAYLOAD_B64 = %r\n' % pb64 + (remote or TOOLS / 'remote_c2_v4_1.py').read_text(encoding='utf-8')
    wsl_ok('cat > %s/script.py' % T, stdin=script.encode('utf-8'))
    starts = ''.join('%s &\n' % x for x in extras)
    wait = ('for i in $(seq 1 180); do grep -qsE \'"driver_stop"|"driver_end"|"start_refused"\' %s/driver-run-*.stdout.log && break; sleep 1; done\n'
            % cfg['control_dir']) if wait_driver else ''
    sh = ('#!/bin/bash\ncd /\nexport PATH=%s/bin:$PATH\nrm -f %s/ledger_ops.jsonl\n'
          '/usr/bin/python3 -B %s/production_entry.py --config %s/configs/task_C_cross_stage_ledger_v1_0/production.json serve &\nL=$!\n%s'
          'sleep 1.5\nbash -c \'exec -a "sshd: thsxw@notty" python3 %s/sshd_like.py "%s -B -I -"\' < %s/script.py > %s/out.jsonl 2> %s/err.txt\nrc=$?\n'
          '%ssleep 1\nkill $L\n[ -f %s/jobs/sdpam.pid ] && kill $(cat %s/jobs/sdpam.pid) 2>/dev/null; rm -f %s/jobs/sdpam.pid\n'
          'pkill -u $(id -u) -f "%sjobs/" || true\nexit $rc\n'
          % (T, T, cfg['c_dir'], P, starts, T, cfg['python'], T, T, T, wait, T, T, T, KILL))
    wsl_ok('cat > %s/case.sh' % T, stdin=sh.encode())
    cp = RB3.wsl('bash %s/case.sh' % T, timeout=1800)
    raw = RB3.wsl('cat %s/out.jsonl' % T).stdout
    rows = [json.loads(l) for l in raw.decode().splitlines() if l.startswith('{')]
    err = RB3.wsl('tail -c 3000 %s/err.txt' % T).stdout.decode()
    ops = [json.loads(l) for l in RB3.wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
    LAST.update(raw=raw, stdin_sha256=sha(script.encode('utf-8')), returncode=cp.returncode)
    return cp.returncode, rows, err, ops


def judge_on(judge, case_raw, rc, stdin_sha):
    """A runner judge on a real remote output, laid out as an attempt dir (the 6 files, as run_mode writes them)."""
    import tempfile
    d = Path(tempfile.mkdtemp(prefix='cl834_gate_'))
    try:
        rec = json.dumps({'mode': 'deploy', 'attempt': 1, 'exit_code': rc, 'note': None, 'stdin_sha256': stdin_sha})
        for n in ('attempt.json', 'SSH_EXIT.json'):
            (d / n).write_text(rec, encoding='utf-8')
        (d / 'stdin.sha256').write_text(stdin_sha + '\n', encoding='utf-8')
        (d / 'PAYLOAD.json').write_text('{}', encoding='utf-8')
        (d / 'stderr.raw').write_bytes(b'')
        (d / 'stdout.jsonl').write_bytes(case_raw)
        return judge(d, stdin_sha)
    finally:
        __import__('shutil').rmtree(d, ignore_errors=True)


def itemize(rows):
    """D-q / approval note item 4: every `bad` item of bound_files_present_and_equal with its reason class, from the
    bound_files observation of the same run."""
    v = row(rows, 'preflight_verdict')
    c = (v.get('checks') or {}).get('bound_files_present_and_equal') or {}
    obs = {b['path']: b for b in row(rows, 'bound_files').get('files', [])}
    items = []
    for path in c.get('bad', []):
        b = obs.get(path, {})
        if b.get('non_absolute') or not path.startswith('/'):
            cls, why = 'non_absolute', 'relative path: not a server file (v0.83.4 does not look it up)'
        elif b.get('exists') is False:
            cls, why = 'absent_in_fixture', 'real file not present in the local fixture (the fixture has no copy of it)'
        elif b.get('is_file') and b.get('sha256') not in b.get('expected_sha256', []):
            cls, why = 'present_other_content', 'present in the fixture with SHA %s, bound %s' % (b.get('sha256'), b.get('expected_sha256'))
        else:
            cls, why = 'other', json.dumps({k: b.get(k) for k in ('exists', 'is_file', 'is_symlink', 'stable', 'error')})
        rel = path[len(P) + 1:] if path.startswith(P + '/') else path
        items.append({'path': path, 'area': '/'.join(rel.split('/')[:2]), 'class': cls, 'reason': why})
    return {'ok': c.get('ok'), 'count': c.get('count'), 'bad_count': len(items), 'non_absolute': c.get('non_absolute'),
            'provenance': c.get('provenance'), 'classes': sorted({i['class'] for i in items}), 'items': items}


def row(rows, kind):
    return next((r for r in rows if r['kind'] == kind), {})


def scans_summary(rows):
    out = {}
    for r in rows:
        if r['kind'] == 'process_scan':
            out[r['label']] = {'ok': r['ok'], 'stop_reasons': r['stop_reasons'], 'confirmation': r['own_session_confirmation'],
                               'own_session': [(p['comm'], (p.get('cmdline') or [''])[0][:40], sorted(p['unreadable'])) for p in r['own_session']],
                               'blind_spots_other_users': len(r['blind_spots_other_users']), 'unreadable_same_account': [p['pid'] for p in r['unreadable_same_account']],
                               'project_processes': [(p.get('cmdline') or [''])[:3] for p in r['project_processes']],
                               'references': [h['source'] for p in r['references'] for h in p['hits']],
                               'ledger_daemons': len(r['ledger_daemons']), 'exited': len(r['exited_during_scan'])}
    return out


def chain_ok(rows):
    """Rule 2 on a real /proc: every scan confirmed the chain, the non-dumpable `sshd` ancestor is in it with its fds
    unreadable, and the daemon was classified as the ledger daemon."""
    scans = [r for r in rows if r['kind'] == 'process_scan']
    return bool(scans) and all(s['own_session_confirmation'].startswith('CONFIRMED')
                               and any(p['comm'] == 'sshd' and 'fd' in p['unreadable'] for p in s['own_session'])
                               and len(s['ledger_daemons']) == 1 and s['blind_spots_other_users'] for s in scans)


def main():
    out = {}
    cfg = setup()
    fx = fixtures(cfg)
    rcfg, rraw, rec_raw, cdiff = fixture_config(cfg, fx)
    out['fixture_config_diff_keys'] = sorted({r['key'] for r in cdiff})
    control_expected = json.loads(wsl_ok('python3 -B %s/listing.py %s/remote_c2_v4_1.py %s' % (T, T, cfg['control_dir'])).stdout.decode())
    status = status_for(rcfg, fx)
    write_daemon_config(cfg, status)
    pay = {}
    for mode in ('deploy', 'preflight', 'launch'):
        pay[mode], changed = fixture_payload(mode, rcfg, rraw, rec_raw, fx, control_expected)
        pay[mode]['__status__'] = status
        out['fixture_payload_changed_keys_' + mode] = changed
    pay3, changed = fixture_payload('deploy', rcfg, rraw, rec_raw, fx, control_expected, runner=R3)
    out['fixture_payload_changed_keys_v0833_deploy'] = changed
    out['fixture_config_c2_derived_from'] = rcfg['c2']['derived_from']
    code = cfg['code_dir']
    job_driver = 'python3 %s/jobs/serial_driver.py run %s/train-s02-batch-0002' % (T, cfg['control_dir'])
    job_nondump = 'bash -c \'exec -a "sshd: thsxw@pts/1" python3 %s/jobs/sleeper.py nondump\'' % T
    wsl_ok('printf "%s/0.h5" > %s/jobs/holder.path' % (rcfg['resume']['stopped_pending_ruling'][0]['output_root'], T))
    job_holder = 'python3 %s/jobs/sleeper.py holder %s/jobs/holder.path' % (T, T)

    def deploy_refused_case(name, extras):
        """v0.83.4 deploy at the remote entry: exit 2, only `done`, nothing written, no ledger contact."""
        before = tree(P)
        rc, rows, err, ops = run_case(cfg, pay['deploy'], extras=extras)
        kinds = [r['kind'] for r in rows]
        c = {'exit_2': rc == 2, 'only_done_row': kinds == ['done'], 'done_deployed_false': (rows or [{}])[-1].get('deployed') is False
             and (rows or [{}])[-1].get('launched') is False and 'D-s' in ((rows or [{}])[-1].get('reason') or ''),
             'tree_unchanged': tree(P) == before, 'no_ledger_contact': ops == []}
        out[name] = {'ok': all(c.values()), 'checks': c, 'rows': rows, 'stderr': err if not all(c.values()) else ''}
        return dict(LAST)

    # W0: the v0.83.4 deploy while another project job runs and before anything is deployed -> refused at the entry
    w0 = deploy_refused_case('W0_v0834_deploy_refused_at_entry', [job_driver])
    out['W0_v0834_deploy_refused_at_entry']['checks']['code_dir_absent'] = RB3.wsl('test -e %s && echo y || echo n' % code).stdout.decode().strip() == 'n'
    out['W0_v0834_deploy_refused_at_entry']['ok'] &= out['W0_v0834_deploy_refused_at_entry']['checks']['code_dir_absent']

    # S1: the deployed state made as on the server: the v0.83.3 remote script deploys (fixture setup, not a v0.83.4 run)
    before_other = tree(P + '/data')
    rc, rows, err, ops = run_case(cfg, pay3, remote=V833 / 'remote_c2_v4_1.py')
    v = row(rows, 'preflight_verdict')
    kinds = [r['kind'] for r in rows]
    listing = json.loads(wsl_ok('python3 -B %s/listing.py %s/remote_c2_v4_1.py %s' % (T, T, code)).stdout.decode())
    s1_items = itemize(rows)
    c = {'pre_deploy_pass': row(rows, 'pre_deploy_verdict').get('all_pass') is True, 'deploy_verified': row(rows, 'deploy_verified').get('ok') is True,
         'exact_files': sorted(k for k, x in listing.items() if x['kind'] == 'f') == sorted({**pay3['code_files'], **pay3['ruling_files']})
         and all(x['mode'] == '0o100444' for x in listing.values() if x['kind'] == 'f'),
         'stops_fixture_inherent_three': set(v.get('stop_reasons') or []) == FIXTURE_INHERENT, 'exit_5_not_launched': rc == 5 and 'launch_command' not in kinds,
         'event_chain_as_server': tuple(kinds) == R.V833_EVENTS, 'v0833_bound_bad_has_provenance_record': R.V833_BAD[0] in [i['path'] for i in s1_items['items']]
         and next(i for i in s1_items['items'] if i['path'] == R.V833_BAD[0])['class'] == 'non_absolute' and s1_items['count'] == len(NS3['bindings'](rcfg)),
         'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops), 'products_untouched': tree(P + '/data') == before_other,
         'chain_confirmed': chain_ok(rows)}
    out['S1_v0833_deploy_fixture_setup'] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'bound_itemized': s1_items,
                                            'start_problems': row(rows, 'start_problems').get('problems'), 'stderr': err if not all(c.values()) else ''}
    s1 = dict(LAST)
    allowed = {}

    def preflight_case(name, extras, extra_stops, mode='preflight'):
        before = tree(P)
        rc, rows, err, ops = run_case(cfg, pay[mode], extras=extras)
        v = row(rows, 'preflight_verdict')
        items = itemize(rows)
        absent = sorted(i['path'] for i in items['items'] if i['class'] == 'absent_in_fixture')
        s1_less = sorted(set(i['path'] for i in s1_items['items']) - {R.V833_BAD[0]})
        allowed.setdefault('list', absent)
        c = {'stops_as_expected': set(v.get('stop_reasons') or []) == FIXTURE_INHERENT | extra_stops, 'exit_3': rc == 3,
             'not_launched': 'launch_command' not in [r['kind'] for r in rows], 'tree_unchanged': tree(P) == before,
             'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops), 'chain_confirmed': chain_ok(rows),
             'start_problems_empty': row(rows, 'start_problems').get('problems') == [],
             'bound_bad_each_absent_in_fixture': items['classes'] == ['absent_in_fixture'] and items['non_absolute'] == [],
             'bound_bad_equals_s1_minus_provenance_record': absent == s1_less and absent == allowed['list'],
             'bound_count_168_server_bindings': items['count'] == pay[mode]['bound_count'] == len(NS['provenance_split'](rcfg)[0]),
             'provenance_item_recorded_not_looked_up': ((items['provenance'] or {}).get('item') or {}).get('path') == R.V833_BAD[0]
             and items['provenance'].get('looked_up_on_server') is False and items['provenance'].get('problems') == []
             and row(rows, 'provenance_item').get('item') == items['provenance']['item'],
             'provenance_record_not_in_bound_files': R.V833_BAD[0] not in [b['path'] for b in row(rows, 'bound_files').get('files', [])]}
        out[name] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'scans': scans_summary(rows),
                     'bound_itemized': {k: items[k] for k in ('count', 'bad_count', 'classes', 'non_absolute', 'provenance')},
                     'stderr': err if not all(c.values()) else ''}
        if name == 'W2_preflight':
            out[name]['bound_itemized']['items'] = items['items']
    # the extra process is seen by all three scans; with the isolation-time scan not clean the isolation ledgers are
    # not opened at all, so that criterion fails too (by design)
    proc = {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference', 'isolation_no_reference_all_opened_unchanged'}
    preflight_case('W2_preflight', [], set())
    preflight_case('W3_preflight_other_project_job', [job_driver], proc)
    preflight_case('W4_preflight_other_session_unreadable_same_uid', [job_nondump], proc)
    preflight_case('W5_preflight_fd_on_dev_residual_cmdline_without_path', [job_holder], proc)

    # W9: `(sd-pam)` (exact cmdline, non-dumpable, same uid) under a user manager by name only -> stops
    job_um = 'bash -c \'exec -a /lib/systemd/systemd python3 %s/jobs/um.py --user\'' % T
    preflight_case('W9_preflight_sd_pam_under_name_only_user_manager', [job_um], proc)
    rows9 = [json.loads(l) for l in RB3.wsl('cat %s/out.jsonl' % T).stdout.decode().splitlines() if l.startswith('{')]
    final = next(r for r in rows9 if r['kind'] == 'process_scan' and r['label'] == 'final')
    comp = final['user_manager_companion']
    um_fail = {'parent_exe_is_system_systemd', 'parent_ppid_is_1', 'parent_cgroup_in_user_manager_service'}
    c = {'one_candidate_not_exempt': len(comp) == 1 and comp[0]['exempt'] is False,
         'failed_on_real_user_manager_evidence': bool(comp) and um_fail <= set(comp[0]['failed']),
         'name_and_user_flag_were_present': bool(comp) and comp[0]['parent']['cmdline'][:1] == ['/lib/systemd/systemd']
         and '--user' in comp[0]['parent']['cmdline'] and 'parent_cmdline_has_--user' not in comp[0]['failed'],
         'stopped_as_unreadable_same_account': bool(comp) and comp[0]['pid'] in [p['pid'] for p in final['unreadable_same_account']],
         'child_unreadable_recorded': bool(comp) and {'cwd', 'exe', 'fd'} <= set(comp[0]['unreadable']),
         'parent_exe_stat_recorded': bool(comp) and set((comp[0]['parent'].get('exe_stat') or {})) == {'st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode'}
         and comp[0]['parent']['exe_form'] is None}
    out['W9_preflight_sd_pam_under_name_only_user_manager'].update(
        sd_pam_checks=c, sd_pam_ok=all(c.values()), sd_pam=comp and {k: comp[0][k] for k in ('pid', 'exempt', 'failed', 'parent', 'child_cgroup',
                                                                                              'cgroup_errors', 'unreadable', 'history_comparison')})
    out['W9_preflight_sd_pam_under_name_only_user_manager']['ok'] &= all(c.values())
    preflight_case('W6_launch_real_criteria_refuses', [], set(), mode='launch')

    # W7: launch under the rehearsal waiver: the two statvfs gates, and bound_files only for exactly the itemized list
    rc, rows, err, ops = run_case(cfg, pay['launch'], waive=True, wait_driver=True, allowed_bad=allowed['list'])
    v = row(rows, 'preflight_verdict')
    lc = row(rows, 'launch_command')
    started = row(rows, 'driver_started')
    logs = RB3.wsl('cat %s/driver-run-train-s02-batch-0002-*.stdout.log' % cfg['control_dir']).stdout.decode().splitlines()
    ev = [json.loads(l) for l in logs if l.startswith('{')]
    bend = next((e for e in ev if e.get('event') == 'batch_end'), {})
    bw = (v.get('checks') or {}).get('bound_files_present_and_equal') or {}
    c = {'waived_exactly_three': v.get('rehearsal_waived') == sorted(FIXTURE_INHERENT) and v.get('all_pass') is True,
         'bound_waived_only_itemized_list': bw.get('rehearsal_waived') is True and sorted(bw.get('waived_items') or []) == allowed['list'],
         'launch_called_once': [r['kind'] for r in rows].count('launch_command') == 1,
         'argv_exact': (lc.get('cmd') or [])[4:] == ['launch', cfg['control_dir'] + '/' + R.CONFIG_NAME, pay['launch']['config_sha256'],
                                                    'train-s02-batch-0002', 'train-s02-batch-0001'],
         'own_session': started.get('own_session') is True or (started.get('first_stat') or {}).get('sid') == started.get('pid'),
         'driver_passed_own_checks': any(e.get('event') == 'resume_exception_checked' for e in ev) and not any(e.get('event') == 'start_refused' for e in ev),
         'entered_batch2': [e.get('batch_id') for e in ev if e.get('event') == 'batch_start'] == ['train-s02-batch-0002'],
         'stopped_before_reserve': bend.get('status') == 'STOPPED_BEFORE_RESERVE',
         'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops), 'chain_confirmed': chain_ok(rows)}
    out['W7_launch_waived_fixture_inherent'] = {'ok': all(c.values()), 'checks': c, 'launch_argv_tail': (lc.get('cmd') or [])[4:],
                                                'driver_batch_end': {k: bend.get(k) for k in ('status', 'failure')},
                                                'real_values_of_waived': {n: v['checks'][n].get('real_ok') for n in FIXTURE_INHERENT} if v.get('checks') else None,
                                                'stderr': err if not all(c.values()) else ''}

    # W8: the v0.83.4 deploy on the deployed fixture -> refused at the entry, nothing written
    deploy_refused_case('W8_v0834_deploy_refused_on_deployed_state', [])

    # W10: the two history judges on the real fixture outputs (S1 by the v0.83.3 tool, W0 by this one)
    j3_s1 = judge_on(R.deployed_attempt_problems, s1['raw'], s1['returncode'], s1['stdin_sha256'])
    g_s1 = judge_on(R.deploy_attempt_problems, s1['raw'], s1['returncode'], s1['stdin_sha256'])
    j3_w0 = judge_on(R.deployed_attempt_problems, w0['raw'], w0['returncode'], w0['stdin_sha256'])
    g_w0 = judge_on(R.deploy_attempt_problems, w0['raw'], w0['returncode'], w0['stdin_sha256'])
    c = {'s1_v0833_judge_refuses_only_on_fixture_stops': len(j3_s1) == 2 and any('preflight_verdict stop_reasons' in p for p in j3_s1)
         and any('bound_files_present_and_equal bad' in p for p in j3_s1),
         's1_retry_gate_refuses': any('remote exit code 5, not 3' in p for p in g_s1) and any('write-branch events' in p for p in g_s1),
         'w0_both_refuse': any('remote exit code 2, not 5' in p for p in j3_w0) and any('remote exit code 2, not 3' in p for p in g_w0)}
    out['W10_history_judges_on_real_fixture_outputs'] = {'ok': all(c.values()), 'checks': c, 's1_v0833_judge': j3_s1, 's1_retry_gate': g_s1,
                                                         'w0_v0833_judge': j3_w0, 'w0_retry_gate': g_w0}

    RB3.wsl('pkill -u $(id -u) -f "%s"' % KILL)
    RB3.wsl('rm -rf %s' % T)
    out['wsl_tree_removed'] = RB3.wsl('test -e %s && echo present || echo absent' % T).stdout.decode().strip()
    out['remote_sha256'] = sha((TOOLS / 'remote_c2_v4_1.py').read_bytes())
    ok = all(v['ok'] for k, v in out.items() if k[:1] in 'WS' and isinstance(v, dict) and 'ok' in v) and out['wsl_tree_removed'] == 'absent'
    out['status'] = 'PASS (夹具测试 / 快照演练通过)' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
