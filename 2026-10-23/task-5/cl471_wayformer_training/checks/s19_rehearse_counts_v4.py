"""CL565 (counts v4, built by checks/s19_make_rehearse_v5b.py: probe v5.3 via watcher v5.4, start r4; expectations unchanged).
CL536 section 2 item 4: what every by-command-line count gives while a batch is repacked, while one is transferred, and during training.
In the stand-in world; beside it stand the same readings from 142 (records/s13_census_142_{1,2}.txt, records/s12_hold_look.txt).

Real: the census script that ran on 142, repack_daemon.sh and its job, the switch check, watcher v5.1's probe.
Substituted: repack_h5.py (sleeps), zstd (cat) in the transfer's remote command, manifest142.py (sleeps), and a fake train_entry.py that forks
8 children (a main and its data loader workers).  Expectations fixed before the first run:
  formal daemon 1 root in all five phases;  workers of freeze and launch 0 until training;  repack 1 root in all phases, more than one
  process while a job runs;  switch check group 1 READY in the first four phases, NOT_MET with training;  probe: repack 1, daemon 1,
  trainers 1 of 9 processes."""
import re
import subprocess
import sys
import time

import s14_world_lib_v3 as w

sys.path.insert(0, '/pkg/remote')
import watch_v5_4  # noqa: E402

watch_v5_4.COMMAND = ['/usr/bin/python3', '-I', '-S', '-']
PROBE = (w.PKG / 'remote/watch_probe_v5_3.py').read_bytes()
ZERO = ('make_frozen', 'make_config', 'preconditions', 'entry_launcher', 'pilot_wf2')
T, bad, count = w.T, [], [0]


def item(name, ok, seen):
    count[0] += 1
    print('%s %-62s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:300]), flush=True)
    if not ok:
        bad.append(name)


def probe(phase, job, training):
    d = watch_v5_4.reading(PROBE).get('data') or {}
    item(phase + ': probe', len(d.get('daemon', [])) == 1 and not d.get('other_daemons') and d.get('repack') == 1
         and (d.get('repack_processes', 0) >= 2 if job else True) and d.get('trainers') == (1 if training else 0)
         and d.get('trainer_processes') == (9 if training else 0), {k: d.get(k) for k in ('daemon', 'repack', 'repack_processes', 'trainers', 'trainer_processes')})


def switch():
    for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'):
        rc, lines = w.send(rel)
        assert rc == 0, (rel, rc, lines[-2:])


def measure(phase, job, training, switched=False):
    if switched:
        return probe(phase, job, training)
    rc, lines = w.send('checks/s13_count_census_142_v1.sh')
    seen = {}
    for tag, a, r in re.findall(r'^COUNT (\S+) all=(\d+) roots=(\d+)', '\n'.join(lines), re.M):
        seen.setdefault(tag, set()).add((int(a), int(r)))
    print('COUNTS %s %s' % (phase, {t: sorted(v) for t, v in sorted(seen.items())}), flush=True)
    item(phase + ': formal daemon counts as one', {r for _, r in seen['formal_daemon']} == {1}, sorted(seen['formal_daemon']))
    item(phase + ': no freeze or launch process', all(seen[t] == {(0, 0)} for t in ZERO), [sorted(seen[t]) for t in ZERO])
    item(phase + ': repack daemon counts as one', {r for _, r in seen['repack_daemon']} == {1}, sorted(seen['repack_daemon']))
    if job:
        item(phase + ': the job is a second process of the same command line', min(a for a, _ in seen['repack_daemon']) >= 2, sorted(seen['repack_daemon']))
    item(phase + ': train_entry', seen['train_entry'] == ({(9, 1)} if training else {(0, 0)}), sorted(seen['train_entry']))
    rc, lines = w.send('remote/switch_check_v3_2_r2.sh')
    g = [x for x in lines if x.startswith('GROUP1')]
    item(phase + ': switch check group 1', g and g[0].split()[1] == ('NOT_MET' if training else 'READY'), g)


def transfer():
    p = w.products(17)[16]
    x, d = '%s/xfer/%s' % (T, p), '%s/data/%s' % (T, p)
    w.put(x + '/chunks/.keep', '')
    w.put(d + '/.keep', '')
    w.put(T + '/tools/manifest142.py', 'import time\ntime.sleep(400)\n')
    inner = ('tee >(wc -c > %s/chunks/0.cbytes) | cat | tee >(sha256sum | cut -c1-64 > %s/chunks/0.dst_sha) | '
             'dd of=%s/0.h5 bs=4194304 seek=0 conv=notrunc status=none') % (x, x, d)
    procs = [subprocess.Popen(['sh', '-c', "bash -c '%s'" % inner], stdin=subprocess.PIPE),
             subprocess.Popen([w.PY, '-B', T + '/tools/manifest142.py', d], start_new_session=True)]
    time.sleep(1.5)
    return procs


def with_job(switched=False):
    w.fresh(prods=w.products(15), repack=False)
    if switched:
        switch()
    p = w.products(16)[15]
    w.put('%s/data/%s/file_list.pkl' % (T, p), b'stand-in')
    w.put('%s/data/%s/0.h5' % (T, p), b'stand-in')
    w.put('%s/%s.verified' % (w.XM, p), '0' * 64 + '\n')
    w.put(T + '/tools/repack_h5.py', 'import time\ntime.sleep(400)\n')
    w.sh_stdin('cd %s\nnohup setsid bash %s >> %s/cl471/repack_daemon.log 2>&1 < /dev/null &' % (T, w.REPACK, T))
    assert w.wait_for(lambda: len(w.repackers()) >= 2, 20)
    time.sleep(1)


for switched in (False, True):
    def plain():
        w.fresh(prods=w.products(15))
        if switched:
            switch()

    plain()
    measure('idle', False, False, switched)
    keep = transfer()
    measure('transfer', False, False, switched)
    with_job(switched)
    measure('repack', True, False, switched)
    keep = transfer()
    measure('repack and transfer', True, False, switched)
    plain()
    w.put('/tmp/fake_entry/train_entry.py', 'import os, time\nfor _ in range(8):\n    if os.fork() == 0:\n        break\ntime.sleep(400)\n')
    keep = subprocess.Popen([w.PY, '-B', '/tmp/fake_entry/train_entry.py'], start_new_session=True)
    time.sleep(1.5)
    measure('training', False, True, switched)
w.end_all()
print('COUNT_REHEARSAL items=%d differences=%d %s' % (count[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
