"""CL555 ruling 1 addition 3: rehearsal of the read-only query checks/s18_env_tmpdir_142_v1.sh and its judge, in the isolated world.
usage (through checks/s14_ns_run_v2.sh): s19_rehearse_env_query_v2.py (v2: start r4)
Real: the switch scripts (migrate r2, stop r2, start r3; start r2 for one negative case), daemon v3.2, the query, the judge.
Stand-ins: training processes (python3 -c with the argument train_entry.py, each forking one child of the same command line), with or
without TMPDIR as each case says.  Expectations fixed here before the first run.  Signals only inside this namespace (w.end_all)."""
import os
import subprocess
import time

import s14_world_lib_v3 as w

T = w.T
TMPD = T + '/formal_tmp'
P = w.products(20)
CODE = 'import os, time\nos.fork()\ntime.sleep(120)\n'
bad, n = [], [0]


def item(name, ok, seen=''):
    n[0] += 1
    print('%s %-66s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:300]), flush=True)
    if not ok:
        bad.append(name)


def must(rel):
    rc, lines = w.send(rel)
    item('%s -> rc 0' % rel, rc == 0, lines[-1:] if lines else lines)


def query(tag, mode):
    rc, lines = w.send('checks/s18_env_tmpdir_142_v1.sh')
    path = '/out/query_%s.txt' % tag
    w.put(path, '\n'.join(lines) + '\n')
    j = subprocess.run(['/usr/bin/python3', '-B', '/pkg/checks/s18_env_tmpdir_judge_v1.py', path, mode], stdout=subprocess.PIPE)
    out = j.stdout.decode()
    w.put('/out/judge_%s.txt' % tag, out)
    return j.returncode, out


def trainer(with_tmpdir):
    env = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8'}
    if with_tmpdir:
        env['TMPDIR'] = TMPD
    p = subprocess.Popen(['/usr/bin/python3', '-c', CODE, 'train_entry.py'], env=env, start_new_session=True)
    time.sleep(0.5)
    return p.pid


w.fresh(prods=P)
for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'):
    must(rel)
rc, out = query('daemon', 'daemon')
item('after start r4, mode daemon: judge passes', rc == 0, out.strip().splitlines()[-1:])
a, b = trainer(True), trainer(True)
rc, out = query('training', 'training')
item('two trainers with TMPDIR, mode training: judge passes', rc == 0, out.strip().splitlines()[-1:])
c = trainer(False)
rc, out = query('one_without', 'training')
item('a third trainer without TMPDIR: judge fails on that process', rc == 1 and ("'%d'" % c) in out and 'every training process' in out,
     out.strip().splitlines()[-1:])

w.fresh(prods=P)
for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh'):
    must(rel)
rc, out = query('r2_daemon', 'daemon')
item('daemon started by r2 (no TMPDIR, no directory): judge fails on both', rc == 1 and 'DIFF one daemon' in out and 'DIFF the directory' in out,
     out.strip().splitlines()[-1:])
w.end_all()
print('ENV_QUERY_REHEARSAL items=%d differences=%d %s' % (n[0], len(bad), bad), flush=True)
raise SystemExit(1 if bad else 0)
