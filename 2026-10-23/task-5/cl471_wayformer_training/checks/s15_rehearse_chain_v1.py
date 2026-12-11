"""CL528 package: the chain from the switch over the release to the first step of training, end to end, in the stand-in world.

usage (through checks/s14_ns_run_v2.sh): s15_rehearse_chain_v1.py MODE      MODE: launch | checker_refuses | freeze_fails
Real and unchanged: migrate / stop / start / release / compare scripts, repack_daemon.sh writing the sums, formal_daemon_v3_2.py in real
time (no clock or sleep substituted), make_frozen.py, make_config_v2.py, the checker, entry_launcher.py and train_entry.py, watcher v5.1's
probe and loop, alarm v2.1.  /home is full, and read-only from just after the start of v3.2.
Substituted: the world (s14_world_lib_v3.py);  the watcher's ssh, replaced by running the probe here.
Where it stops: the entry's first heavy import (this Linux has no torch), i.e. after the launcher, the start-up check, config resolution, the
flow check and the budget backend.  The data-side checks that follow in the entry are then run on the generated config with the entry's own
functions (layout, path map, manifest, membership, read binding with real hashes of the stand-in files, application, controlled stop).
Not covered: torch, Lightning, CUDA, real data bytes, the first step itself.
Expectations are fixed here before the first run; each item prints what it saw."""
import json
import os
import re
import subprocess
import sys
import time

import s14_world_lib_v3 as w

MODE = sys.argv[1]
assert MODE in ('launch', 'checker_refuses', 'freeze_fails')
sys.path.insert(0, '/pkg/remote')
import watch_v5_1  # noqa: E402

watch_v5_1.COMMAND = ['/usr/bin/python3', '-I', '-S', '-']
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
    rc = watch_v5_1.main(['--log', '/out/watch.log', '--pid-file', '/out/watcher_%d.pid' % n, '--once'])
    rounds.append(rc)
    item('watcher round %d was read' % n, rc == 0, rc)


def alarm(after):
    p = subprocess.run(['/usr/bin/python3', '-B', '/pkg/checks/s13_watch_alarm_v2_1.py', '--log', '/out/watch.log',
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


def names(path):
    return sorted(os.listdir(path)) if os.path.isdir(path) else []


# ---- the switch and the release
w.fresh(prods=P, full=(MODE != 'freeze_fails'))
home = w.snapshot(W)
step('remote/migrate_v3_2_r2.sh', 0, 'MIGRATED')
step('remote/stop_v3_1_r2.sh', 0, 'STOPPED_V31')
step('remote/start_v3_2_r2.sh', 0, 'STARTED_V32')
w.sh('mount -o remount,ro tmpfs /home')
item('/home is read-only from here on', bool(os.statvfs('/home').f_flag & os.ST_RDONLY), os.statvfs('/home').f_flag)
round_()
step('checks/s11_acceptance_compare_142_v3.sh', 2, 'NOT_FROZEN_YET')
step('remote/release_hold_r2.sh', 0, 'RELEASED')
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
    expect_last = {'alert', 'frozen', 'run_started', 'second_run_version', 'interruption'}

step('checks/s11_acceptance_compare_142_v3.sh', 3, 'DIFFERENT')  # expected: the stand-in's 0001 cannot have the real file's bytes
item('/home task directory is as before the switch', w.snapshot(W) == home, 'snapshot')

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
