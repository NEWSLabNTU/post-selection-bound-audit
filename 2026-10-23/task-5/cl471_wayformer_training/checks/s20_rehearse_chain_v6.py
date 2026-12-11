"""CL580: release r5 (chain v6, built by checks/s20_make_rehearse_r5.py from v5).  CL565 r4 with watcher v5.4 / probe v5.3 / alarm v3.1 (chain v5, built by checks/s19_make_rehearse_v5b.py from chain v4): the chain from the switch over the release to the first step of training, end to end, in the stand-in world.

usage (through checks/s14_ns_run_v2.sh): s19_rehearse_chain_v5.py MODE      MODE: launch | checker_refuses | freeze_fails | third
Real and unchanged: migrate / stop / start / release / compare scripts, repack_daemon.sh writing the sums, formal_daemon_v3_2.py in real
time (no clock or sleep substituted), make_frozen.py, make_config_v2.py, the checker, entry_launcher.py and train_entry.py, watcher v5.1's
probe and loop, alarm v2.1.  /home is full, and read-only from just after the start of v3.2.
Substituted: the world (s14_world_lib_v3.py);  the watcher's ssh, replaced by running the probe here.
Where it stops: the entry's first heavy import (this Linux has no torch), i.e. after the launcher, the start-up check, config resolution, the
flow check and the budget backend.  The data-side checks that follow in the entry are then run on the generated config with the entry's own
functions (layout, path map, manifest, membership, read binding with real hashes of the stand-in files, application, controlled stop).
Not covered: torch, Lightning, CUDA, real data bytes, the first step itself.
Expectations are fixed here before the first run; each item prints what it saw."""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time

import s14_world_lib_v3 as w

MODE = sys.argv[1]
assert MODE in ('launch', 'checker_refuses', 'freeze_fails', 'third')
sys.path.insert(0, '/pkg/remote')
import watch_v5_4  # noqa: E402

watch_v5_4.COMMAND = ['/usr/bin/python3', '-I', '-S', '-']
W, T, R, OUT = w.W, w.T, w.R, w.T + '/train'
P = w.products(20)
FIRST = ('formal-s20261006', 'formal-s20261007')
BASE = 'ok19_while_home_low,twenty_batches_repacked,home_zero'
bad, count = [], [0]
t0 = time.time()
rounds = []


def item(name, ok, seen=''):
    count[0] += 1
    print('%s [%7.1f s] %-58s | observed %s' % ('OK  ' if ok else 'DIFF', time.time() - t0, name, str(seen)[:420]), flush=True)
    if not ok:
        bad.append(name)


def step(script, rc, word):
    got, lines = w.send(script)
    last = lines[-1] if lines else ''
    item('%s -> %d %s' % (script.rsplit('/', 1)[1], rc, word), got == rc and last.split()[:1] == [word], (got, last))


def round_():
    n = len(rounds) + 1
    rc = watch_v5_4.main(['--log', '/out/watch.log', '--pid-file', '/out/watcher_%d.pid' % n, '--once', '--probe-sha256', PROBE_SHA])
    rounds.append(rc)
    item('watcher round %d was read' % n, rc == 0, rc)


def alarm(after):
    p = subprocess.run(['/usr/bin/python3', '-B', '/pkg/checks/s19_watch_alarm_v3_1.py', '--log', '/out/watch.log',
                        '--pid-file', '/out/alarm_%d.pid' % after, '--after', str(after), '--until-idle'], stdout=subprocess.PIPE)
    m = re.search(r'EVENT seq=(\d+) (\S+)', p.stdout.decode())
    return p.returncode, (int(m.group(1)), set(m.group(2).split(','))) if m else None


def wait(name, fn, seconds):
    ok = w.wait_for(fn, seconds, 1.0)
    item('within %d s: %s' % (seconds, name), ok, 'waited')
    return ok


def state():
    try:
        return json.loads(w.read(R + '/daemon_state.json'))
    except ValueError:
        return {}


PROBE_SHA = hashlib.sha256((w.PKG / 'remote/watch_probe_v5_3.py').read_bytes()).hexdigest()


def line_age():
    lines = [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]
    try:
        return time.time() - datetime.datetime.strptime(lines[-1].split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()
    except (IndexError, ValueError):
        return -1.0


def names(path):
    return sorted(os.listdir(path)) if os.path.isdir(path) else []


# ---- the switch and the release
w.fresh(prods=P, full=(MODE != 'freeze_fails'))
TMPD = T + '/formal_tmp'
STANDIN = '"""Rehearsal stand-in for numpy (CL555 ruling 1 addition 3).  Records the environment of the entry and of one forked data process, then\nfails as the real missing numpy does, or, for a seed listed in FINISH, prints a finish line of the entry\'s real shape and exits 0."""\nimport json\nimport os\nimport sys\nimport tempfile\n\n\ndef _rid():\n    a = sys.argv\n    cfg = a[a.index(\'--config\') + 1] if \'--config\' in a else \'\'\n    return os.path.basename(cfg)[:-5] if cfg.endswith(\'.json\') else \'unknown\'\n\n\ndef _record(role):\n    if role == \'data\':\n        tempfile.tempdir = None  # computed afresh from this process\'s own environment\n    where = tempfile.gettempdir()\n    made = tempfile.mkdtemp(prefix=\'pymp-\') if role == \'data\' else None\n    rec = {\'role\': role, \'pid\': os.getpid(), \'ppid\': os.getppid(), \'rid\': _rid(), \'TMPDIR\': os.environ.get(\'TMPDIR\'),\n           \'gettempdir\': where, \'mkdtemp\': made}\n    with open(\'/out/standin_%s_%s_%d.jsonl\' % (rec[\'rid\'], role, os.getpid()), \'a\') as f:\n        f.write(json.dumps(rec, sort_keys=True) + \'\\n\')\n\n\n_record(\'entry\')\n_child = os.fork()\nif _child == 0:\n    try:\n        _record(\'data\')\n    finally:\n        os._exit(0)\nos.waitpid(_child, 0)\nwith open(os.path.join(os.path.dirname(os.path.abspath(__file__)), \'FINISH\')) as _f:\n    _finish = _f.read().split()\nif any(_rid().startswith(\'formal-s%s-\' % s) for s in _finish):\n    _payload = {\'status\': \'finished\', \'run_id\': \'stand-in\', \'branch_id\': \'stand-in\', \'root_id\': \'stand-in\', \'run_dir\': \'stand-in\',\n                \'lineage\': \'stand-in\', \'completed_epochs\': 150, \'settlement\': \'stand-in\',\n                \'notice\': \'finishing a run is not a verified environment\'}\n    sys.stdout.write(json.dumps(dict(_payload, exit_code=0), ensure_ascii=False, sort_keys=True) + \'\\n\')\n    sys.stdout.flush()\n    os._exit(0)\nraise ModuleNotFoundError("No module named \'numpy\'", name=\'numpy\')\n'
_gate = json.loads(w.text('records/s11_fixtures/home/thsxw/wf_train/configs/gate2b_s1_pin.json'))['fields']
STANDIN_DIR = _gate['required_process_env']['value']['PYTHONPATH'].split(':')[0]
if MODE in ('launch', 'third'):
    w.room_on_home()
    w.put(STANDIN_DIR + '/numpy/__init__.py', STANDIN)
    w.put(STANDIN_DIR + '/numpy/FINISH', '20261006\n' if MODE == 'third' else '')
    w.fill_home()
home = w.snapshot(W)
step('remote/migrate_v3_2_r2.sh', 0, 'MIGRATED')
step('remote/stop_v3_1_r2.sh', 0, 'STOPPED_V31')
step('remote/start_v3_2_r4.sh', 0, 'STARTED_V32')
_d = w.daemons(2)
_env = [e for e in open('/proc/%d/environ' % _d[0], 'rb').read().split(b'\0') if e.startswith(b'TMPDIR=')] if len(_d) == 1 else None
item('r3: the daemon has TMPDIR=%s, once' % TMPD, _env == [b'TMPDIR=' + TMPD.encode()], _env)
item('r3: %s is a directory of mode 700' % TMPD, os.path.isdir(TMPD) and not os.path.islink(TMPD) and os.stat(TMPD).st_mode & 0o777 == 0o700,
     oct(os.stat(TMPD).st_mode) if os.path.exists(TMPD) else 'absent')
w.sh('mount -o remount,ro tmpfs /home')
item('/home is read-only from here on', bool(os.statvfs('/home').f_flag & os.ST_RDONLY), os.statvfs('/home').f_flag)
round_()
step('checks/s11_acceptance_compare_142_v3.sh', 2, 'NOT_FROZEN_YET')
end_age = time.time() + 420
while time.time() < end_age and line_age() < 155:
    time.sleep(1)
item('r4: the daemon\'s own waiting line is 155 s old before the release', line_age() >= 155, round(line_age(), 1))
step('remote/release_hold_r5.sh', 0, 'RELEASED')
ok5, ver5 = '%s/%s.ok' % (w.MK, P[4]), '%s/%s.verified' % (w.XM, P[4])
if MODE == 'checker_refuses':
    s = w.read(ok5)
    assert '"groups_compared": 34287' in s
    w.put(ok5, s.replace('"groups_compared": 34287', '"groups_compared": 34288'))
if MODE == 'freeze_fails':
    os.rename(ver5, ver5 + '.aside')
round_()
sums = w.L + '/SHA256SUMS_LZF.txt'
wait('the repack daemon wrote the sums and ended', lambda: os.path.isfile(sums) and not w.repackers(), 200)
rows = re.findall(r'^([0-9a-f]{64})  (\S+)$', w.read(sums), re.M)
wrong = [p for h, p in rows if w.digest(open('%s/%s' % (w.L, p), 'rb').read()) != h]
item('sums: 40 lines, all true, no part left', len(rows) == 40 and not wrong and not os.path.exists(sums + '.part'), (len(rows), wrong[:2]))
round_()

# ---- what the daemon does by itself
if MODE == 'launch':
    wait('both seeds were interrupted twice', lambda: all(os.path.isfile('%s/ALERT_%s.txt' % (OUT, s)) for s in ('20261006', '20261007')), 1800)
elif MODE == 'third':
    wait('seed 20261007 and the third seed were interrupted twice', lambda: all(os.path.isfile('%s/ALERT_%s.txt' % (OUT, s))
                                                                            for s in ('20261007', '20261008')), 2400)
else:
    where = {'checker_refuses': 'first', 'freeze_fails': 'prepare'}[MODE]
    wait('the daemon latched and said why', lambda: os.path.isfile('%s/ALERT_PRECONDITION_%s.txt' % (OUT, where))
         and (state().get('blocked') or {}).get('where') == where, 1500)
time.sleep(3)
round_()
s, log = state(), w.read(w.NEWLOG)
item('exactly one daemon, still v3.2', len(w.daemons(2)) == 1 and not w.daemons(1), (w.daemons(1), w.daemons(2)))
item('daemon log has no loop error and no read-only error', 'loop error' not in log and 'Read-only file system' not in log, log[-200:])
frozen = names(R + '/frozen')
configs = [n for n in names(R + '/configs') if 'formal-s' in n]
pre = names(R + '/logs')

if MODE == 'freeze_fails':
    want = sorted('acceptance_%s.json' % p for p in P[:4])
    item('left: the four acceptance files written before the failure', frozen == want, frozen)
    item('left: not prepared, no config, no run', not s.get('prepared') and not configs and not pre and not s.get('runs'), (configs, pre))
    item('alert names the prepare step', 'nothing will be launched' in w.read(OUT + '/ALERT_PRECONDITION_prepare.txt'), w.read(OUT + '/ALERT_PRECONDITION_prepare.txt')[:200])
    expect_last = {'alert', 'blocked'}
else:
    want = sorted(['acceptance_%s.json' % p for p in P] + ['frozen_h_manifest_f20.jsonl', 'frozen_roots_f20.json', 'train_roots_f20.json', 'FREEZE_RECORD_f20.json'])
    item('frozen: 24 files, all in the new root', frozen == want, len(frozen))
    data = open(R + '/frozen/frozen_h_manifest_f20.jsonl', 'rb').read()
    rec = json.loads(w.read(R + '/frozen/FREEZE_RECORD_f20.json'))['files']
    item('manifest: 705832 rows, the recorded bytes', data.count(b'\n') == 705832 and w.digest(data) == rec['manifest']['sha256'], (data.count(b'\n'), len(data)))
    item('freeze record: every frozen path is in the new root', all(rec[k]['path'].startswith(R + '/frozen/') for k in ('manifest', 'roots_record', 'train_roots')), rec['manifest']['path'])
    roots = json.loads(w.read(R + '/frozen/frozen_roots_f20.json'))['roots']
    item('roots record: every acceptance path is in the new root', len(roots) == 20 and all(r['acceptance']['basis']['path'].startswith(R + '/frozen/') for r in roots), len(roots))
    del data

if MODE == 'checker_refuses':
    rid = FIRST[0] + '-v1'
    item('left: one application, one config, one refusal', configs == sorted(['application_%s.json' % rid, rid + '.json']) and pre == [rid + '.preconditions.txt'], (configs, pre))
    refusal = [x for x in w.read('%s/logs/%s.preconditions.txt' % (R, rid)).splitlines() if x.startswith('REFUSE ')]
    item('the refusal is the damaged marker, only', len(refusal) == 1 and 'ACCEPT' in refusal[0] and P[4] in refusal[0], refusal)
    item('no training process was started', not s.get('runs') and 'launched' not in log and not [n for n in names(w.LOGS) if n.endswith('.out')], s.get('runs'))
    expect_last = {'alert', 'blocked', 'frozen'}

if MODE == 'launch':
    rids = ['%s-v%d' % (f, v) for f in FIRST for v in (1, 2)]
    item('four runs: two seeds, two versions', sorted(s.get('runs', {})) == sorted(rids), sorted(s.get('runs', {})))
    item('all four interrupted, none restarted a third time', all(i['state'] == 'interrupted_unused' for i in s['runs'].values()) and not s.get('blocked') and not s.get('third_started'), {r: i['state'] for r, i in s['runs'].items()})
    item('cards as ruled', all(i['card'] == {20261006: 'gpu1', 20261007: 'mig0'}[i['seed']] for i in s['runs'].values()), [(i['seed'], i['card']) for i in s['runs'].values()])
    item('configs and applications in the new root', configs == sorted([r + '.json' for r in rids] + ['application_%s.json' % r for r in rids]), len(configs))
    passed = [r for r in rids if w.read('%s/logs/%s.preconditions.txt' % (R, r)).strip().splitlines()[-1].startswith('PRECONDITIONS_OK ')]
    item('the real checker passed all four', passed == rids, passed)
    for r in rids:
        out, err = w.read('%s/%s.out' % (w.LOGS, r)), w.read('%s/%s.err' % (w.LOGS, r))
        item('entry %s reached its first heavy import' % r, 'refused' not in out and re.search(r"ModuleNotFoundError: No module named '(numpy|torch)'", err) is not None,
             (out[:120], err.strip().splitlines()[-1:]))
    sys.path.insert(0, W + '/entry')
    import pickle

    import entry_checkpoint
    import entry_config
    import entry_ledger
    import entry_samples
    import entry_stop
    import train_entry

    bindings = {}
    for r in rids:
        doc = json.loads(w.read('%s/configs/%s.json' % (R, r)))
        try:
            v = entry_config.resolve(doc, 'train')
            entry_config.check_flow(v, 'train', 'train')
            entry_ledger.load_formal_application(v)
            stop = entry_stop.check_at_start(v['controlled_stop'], v['output_dir'])
            train_entry.check_read_layout(v)
            bindings[r] = entry_checkpoint.binding_config_sha256(v)
            item('entry functions accept %s' % r, stop['control_path'] == '%s/control/%s.stop_request.json' % (R, r), bindings[r][:16])
        except Exception as exc:
            item('entry functions accept %s' % r, False, repr(exc))
        old = [x for x in ('/wf_train/frozen', '/wf_train/configs', '/wf_train/control', '/wf_train/logs') if x in json.dumps(doc)]
        item('%s names none of the old write paths' % r, not old, old)
    values = entry_config.resolve(json.loads(w.read('%s/configs/%s.json' % (R, rids[0]))), 'train')

    class Built:
        data_loaded, data_loaded_keys = {}, []

    for root in values['train_roots']:
        with open(root['h5_dir'] + '/file_list.pkl', 'rb') as f:
            for key, info in pickle.load(f).items():
                Built.data_loaded_keys.append(key)
                Built.data_loaded[key] = dict(info)
    problems = entry_samples.map_h5_paths(Built, values['train_roots'], values['h5_path_map'])['problems']
    item('entry map_h5_paths', not problems, problems[:2])
    rows = entry_samples.build_manifest(Built, values['train_roots'])
    with open(values['frozen_h_manifest']['path'], 'rb') as f:
        problems = entry_samples.check_membership(rows, entry_samples.parse_manifest(f.read()), values['train_roots'])
    item('entry check_membership against the frozen manifest', not problems, problems[:2])
    problems = entry_samples.check_read_binding(Built, values['train_roots'], roots, train_entry.sha256_file)
    item('entry check_read_binding', not problems, problems[:2])
    del rows
    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'no_run_left'}  # v5: alarm v3.1 :248-250

if MODE == 'third':
    rids = ['formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261007-v2', 'formal-s20261008-v1', 'formal-s20261008-v2']
    runs = s.get('runs', {})
    item('five runs: 20261006 once, 20261007 and 20261008 twice', sorted(runs) == rids, sorted(runs))
    item('20261006 finished, the other four interrupted', [runs.get(r, {}).get('state') for r in rids]
         == ['finished'] + ['interrupted_unused'] * 4, {r: i.get('state') for r, i in runs.items()})
    item('the third seed started, on the card 20261006 freed', s.get('third_started') is True
         and [runs.get(r, {}).get('card') for r in rids] == ['gpu1', 'mig0', 'mig0', 'gpu1', 'gpu1'], [(r, i.get('card')) for r, i in runs.items()])
    fin = log.find('finished formal-s20261006-v1')
    third = re.search(r'launched formal-s20261008-v1 pid \d+ card gpu1', log)
    item('daemon log: the finish of 20261006, then the third seed launched on gpu1', fin >= 0 and third is not None and third.start() > fin,
         (fin, third and third.group(0)))
    item('alerts for 20261007 and 20261008 only', sorted(n for n in names(OUT) if n.startswith('ALERT_')) == ['ALERT_20261007.txt', 'ALERT_20261008.txt'],
         [n for n in names(OUT) if n.startswith('ALERT_')])
    item('configs and applications in the new root', configs == sorted([r + '.json' for r in rids] + ['application_%s.json' % r for r in rids]), len(configs))
    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption', 'seed_finished', 'no_run_left'}  # v5: alarm v3.1
if MODE in ('launch', 'third'):
    recs = {}
    for name in names('/out'):
        if name.startswith('standin_') and name.endswith('.jsonl'):
            for x in open('/out/' + name):
                r = json.loads(x)
                recs.setdefault((r['rid'], r['role']), []).append(r)
    for r in rids:
        doc = json.loads(w.read('%s/configs/%s.json' % (R, r)))['fields']
        first = doc['required_process_env']['value']['PYTHONPATH'].split(':')[0]
        e, dp = recs.get((r, 'entry'), []), recs.get((r, 'data'), [])
        ok = (first == STANDIN_DIR and len(e) == 1 and len(dp) == 1 and e[0]['TMPDIR'] == TMPD and e[0]['gettempdir'] == TMPD
              and dp[0]['TMPDIR'] == TMPD and dp[0]['gettempdir'] == TMPD and dp[0]['ppid'] == e[0]['pid']
              and str(dp[0]['mkdtemp']).startswith(TMPD + '/pymp-') and os.path.isdir(dp[0]['mkdtemp']))
        item('stand-ins of %s: entry and one forked data process saw TMPDIR, gettempdir and pymp- in %s' % (r, TMPD), ok,
             (first, [(x['role'], x['TMPDIR'], x['gettempdir'], x['mkdtemp']) for x in e + dp]))

step('checks/s11_acceptance_compare_142_v3.sh', 3, 'DIFFERENT')  # expected: the stand-in's 0001 cannot have the real file's bytes
item('/home task directory is as before the switch', w.snapshot(W) == home, 'snapshot')

# ---- v4: the new probe fields, in every round the watcher wrote
rows = [json.loads(x[6:]) for x in w.read('/out/watch.log').splitlines() if x.startswith('ROUND ')]
datas = [r.get('data') or {} for r in rows]
keys = ('server_epoch', 'gpu_list', 'ecc_gpu0', 'state_mtime', 'timing', 'log_last_epoch', 'finished')
item('probe v5.2: the seven new fields in all four rounds', len(datas) == 4 and all(all(k in d for k in keys) for d in datas),
     [sorted(k for k in keys if k not in d) for d in datas])
ep = [d.get('server_epoch') for d in datas]
item('probe v5.2: server_epoch rises round by round', all(isinstance(e, float) for e in ep) and ep == sorted(ep) and len(set(ep)) == 4, ep)
last = datas[-1] if datas else {}
item('probe v5.2: gpu_list is the stand-in nvidia-smi -L, ecc_gpu0 recorded (the stand-in answer is not the real form)',
     last.get('gpu_list') == ['GPU 0: stand-in', 'GPU 1: stand-in'] and isinstance(last.get('ecc_gpu0'), str), (last.get('gpu_list'), str(last.get('ecc_gpu0'))[:120]))
item('probe v5.2: state_mtime and log_last_epoch are times near server_epoch', all(isinstance(last.get(k), float) and 0 <= last['server_epoch'] - last[k] < 3600
     for k in ('state_mtime', 'log_last_epoch')), {k: last.get(k) for k in ('server_epoch', 'state_mtime', 'log_last_epoch')})
item('probe v5.2: a timing entry for every run of the state, none with a run directory (the stand-in entry stops before it)',
     sorted(last.get('timing', {})) == sorted(s.get('runs', {})) and all(isinstance(v, dict) and v['dirs'] == 0 and v['mtime'] is None
     for v in last.get('timing', {}).values()), last.get('timing'))
item('probe v5.2: finished as the state says', last.get('finished') == sorted(r for r, i in s.get('runs', {}).items() if i.get('state') == 'finished'),
     last.get('finished'))

keys5 = ('ecc_gpu1', 'restart_pending', 'third_started', 'alerted')
item('probe v5.3: the four new fields in all four rounds', len(datas) == 4 and all(all(k in d for k in keys5) for d in datas),
     [sorted(k for k in keys5 if k not in d) for d in datas])
item('watcher v5.4: every round row carries the first 16 hex of the probe digest it sent', len(rows) == 4
     and all(r.get('probe_sha256_16') == PROBE_SHA[:16] for r in rows), [r.get('probe_sha256_16') for r in rows])

# ---- the alarm over the four real rounds, re-armed after each
first = alarm(0)
item('alarm round 1', first == (10, (1, set(BASE.split(',')))), first)
second = alarm(1)
item('alarm round 2', second in ((10, (2, {'hold_absent'})), (10, (2, {'sums_written'}))), second)
if second[1] and second[1][1] == {'hold_absent'}:
    third = alarm(2)
    item('alarm round 3', third == (10, (3, {'sums_written'})), third)
last = alarm(3)
item('alarm round 4', last == (10, (4, expect_last)), last)
idle = alarm(4)
item('alarm re-armed after the last round: nothing', idle == (0, None), idle)

w.end_all()
print('CHAIN_REHEARSAL mode=%s items=%d differences=%d %s' % (MODE, count[0], len(bad), bad), flush=True)
raise SystemExit(1 if bad else 0)
