"""Local drill of s84_w2b_watch on fixture directories (note 02 r2 A.2 / A.3: no process is started on 241).

External commands that 241 provides differently (nvidia-smi, pgrep, ps, df) are shell functions here, so no stand-in
process exists anywhere; their real behaviour is confirmed afterwards by one read-only `watch_w2b.py --once` on 241.
Each case: expected event keys, written here before the run.  Fixtures stay in records/watch_w2b_drill_<time>/.
"""
import datetime
import hashlib
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
bash = shutil.which('bash')
if not bash or 'system32' in bash.lower() or 'windowsapps' in bash.lower():
    sys.exit('no Git bash on PATH: %r' % bash)
template = (HERE / 's84_w2b_watch.template.sh').read_bytes().replace(b'\r', b'').decode()
root = HERE.parent / 'records' / ('watch_w2b_drill_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
root.mkdir()
G0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
ZERO = '{"h5_open_refused": 0, "h5py_file_calls": 0}\n'
P0, P1 = 'pos_20261008_N1_0', 'pos_20261008_N1_1'
OLD = 100000

# name, changes, seen, expected keys
CASES = [
    ('normal', {}, '', set()),
    ('rc', {'rc': [(P0, '0')], 'tail': [(P0, 'end', 20), (P1, 'start', 10)]}, '', {'rc:%s:0' % P0}),
    ('rc_seen', {'rc': [(P0, '0')], 'tail': [(P0, 'end', 20), (P1, 'start', 10)]}, 'rc:%s:0' % P0, set()),
    ('rc_seen_then_halt', {'rc': [(P0, '0')], 'tail': [(P0, 'end', 20)], 'halt': True}, 'rc:%s:0' % P0, {'chain_halt:2'}),
    ('rc_nonzero', {'rc': [(P0, '4')]}, 'rc:%s:0' % P0, {'rc:%s:4' % P0}),
    ('stop', {'stop': 'x\n'}, '', {'file:STOP_cl417card:' + hashlib.sha256(b'x\n').hexdigest()[:12]}),
    ('stop_seen', {'stop': 'x\n'}, 'file:STOP_cl417card:' + hashlib.sha256(b'x\n').hexdigest()[:12], set()),
    ('stop_changed', {'stop': 'y\n'}, 'file:STOP_cl417card:' + hashlib.sha256(b'x\n').hexdigest()[:12],
     {'file:STOP_cl417card:' + hashlib.sha256(b'y\n').hexdigest()[:12]}),
    ('launcher_gone', {'pgrep': 1}, '', {'launcher_not_running'}),
    ('pgrep_failed', {'pgrep': 3}, '', {'probe_failed:pgrep'}),
    ('checks_stale', {'checks_age': 600}, '', {'check_log_stale'}),
    ('guard_unchecked', {'unchecked': 2}, '', {'guard_not_checked:2'}),
    ('guard_unchecked_more', {'unchecked': 3}, 'guard_not_checked:2', {'guard_not_checked:3'}),
    ('h5', {'h5': True}, '', {'h5_nonzero:1'}),
    ('h5_missing', {'no_h5': True}, '', {'probe_failed:h5guard'}),
    ('chain_out', {'out': 'Trace\n'}, '', {'chain_out:6'}),
    ('home_floor', {'home': '999999999999'}, '', {'home_below_floor'}),
    ('df_failed', {'home': ''}, '', {'probe_failed:df'}),
    ('cl417', {'apps': [(22, '/x/cl417_exposure/code/train_entry.py --mode train')]}, '', {'cl417_gpu0:22'}),
    ('other_training', {'apps': [(22, '/x/other/train_entry.py'), (11, '/h/cl308_womd_noise_w1/code/cl308_gpu.py')]}, '', set()),
    ('unreadable', {'apps': [(22, '')]}, '', {'gpu0_unreadable:22'}),
    ('smi_failed', {'smi': 9}, '', {'probe_failed:nvidia_smi'}),
    ('overdue_pos', {'tail': [(P0, 'start', 18100)]}, '', {'overdue:' + P0}),
    ('long_pos_ok', {'tail': [(P0, 'start', 17000)]}, '', set()),
    ('overdue_seal', {'tail': [('seal_20261008', 'start', 14500)]}, '', {'overdue:seal_20261008'}),
    ('overdue_accept', {'tail': [('accept_20261008', 'start', 7300)]}, '', {'overdue:accept_20261008'}),
    ('monitor_stale', {'mon_age': 900}, '', {'monitor_stale:' + P0}),
    ('monitor_fresh_stage', {'mon_age': 900, 'tail': [(P0, 'start', 100)]}, '', set()),
    ('no_next', {'tail': [(P0, 'end', 600)]}, '', {'no_next_stage:' + P0}),
    ('ended', {'ended': True, 'tail': [('accept_20261008', 'end', 900)], 'pgrep': 1}, '',
     {'chain_ended', 'launcher_not_running'}),
]


def write(p, s, age=0):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, 'xb') as f:
        f.write(s.encode())
    if age:
        t = datetime.datetime.now().timestamp() - age
        os.utime(p, (t, t))


def stamp(age):
    t = (datetime.datetime.now().astimezone() - datetime.timedelta(seconds=age)).isoformat()
    return t.replace('.', ',')


bad = 0
for name, c, seen, want in CASES:
    d = root / name
    s, a = d / 'work' / 'status', d / 'ctl' / 'w2_launcher' / 'armed'
    log = ['%s chain start /x/plan_W2B.txt abc' % stamp(OLD)]
    for st, kind, age in c.get('tail', [(P0, 'start', 1000)]):
        log.append('%s %s %s %s' % (stamp(age), st, kind, 'mode=gpu:x' if kind == 'start' else 'rc=0'))
    if c.get('halt'):
        log += ['%s %s admission rc=8 (8 defer, 9 stop)' % (stamp(5), P1), '%s chain halted at %s rc=8' % (stamp(5), P1)]
    write(s / 'stages.log', '\n'.join(log) + '\n')
    if not c.get('no_h5'):
        write(s / 'H5GUARD.jsonl', ZERO + ('{"h5_open_refused": 1, "h5py_file_calls": 0}\n' if c.get('h5') else ''))
    write(s / 'monitor.jsonl', '{}\n', c.get('mon_age', 0))
    write(s / 'chain_W2B.out', c.get('out', ''))
    for st, rc in c.get('rc', []):
        write(s / (st + '.rc'), rc + '\n')
    if 'stop' in c:
        write(s / 'STOP_cl417card', c['stop'])
    write(a / 'CHECKS.jsonl', '{"event": "guard"}\n' + '{"event": "guard_not_checked"}\n' * c.get('unchecked', 0),
          c.get('checks_age', 0))
    if c.get('ended'):
        write(a / 'CHAIN_ENDED.json', '{"rc": 0}\n')
    apps = c.get('apps', [(11, '/h/cl308_womd_noise_w1/code/cl308_gpu.py pos')])
    for pid, cmd in apps:
        write(d / 'proc' / str(pid) / 'cmdline', cmd.replace(' ', '\0'))
    shims = [
        'nvidia-smi() { case "$*" in *compute-apps*) %s;; *) echo "0, 9000 MiB";; esac; }'
        % ('return 9' if 'smi' in c else "printf '%s'" % ''.join('%s, %d, 4000\\n' % (G0, pid) for pid, _ in apps)),
        'pgrep() { case "$*" in *launcher*) %s;; *) return 1;; esac; }'
        % ('return %d' % c['pgrep'] if c.get('pgrep') else 'echo 445757'),
        'ps() { echo someone; }',
        "df() { echo Avail; echo '%s'; }" % c.get('home', '2000000000000'),
    ]
    body = template
    for k, v in (('@T@', "'%s'" % d.as_posix()), ('@PROC@', "'%s'" % (d / 'proc').as_posix()), ('@SEEN@', seen), ('@STEPS@', '1')):
        body = body.replace(k, v)
    p = subprocess.run([bash, '--noprofile', '--norc', '-s'], input=('\n'.join(shims) + '\n' + body).encode(),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    write(d / 'OUTPUT.txt', out)
    got = {k for line in out.split('\n') if line.startswith('EVENT') for k in line.split()[1:]}
    ok = got == want and p.returncode == 0 and '=== end' in out
    bad += not ok
    print('%s %s got %s want %s rc %d' % ('PASS' if ok else 'DIFFERENT', name, sorted(got), sorted(want), p.returncode))
    if not ok:
        print(out)
print('cases %d, different %d; template sha256 %s; fixtures %s'
      % (len(CASES), bad, hashlib.sha256((HERE / 's84_w2b_watch.template.sh').read_bytes()).hexdigest(), root.name))
print('not covered: several sampling steps, the local repeater, a hung command on 241, real external command output')
sys.exit(1 if bad else 0)
