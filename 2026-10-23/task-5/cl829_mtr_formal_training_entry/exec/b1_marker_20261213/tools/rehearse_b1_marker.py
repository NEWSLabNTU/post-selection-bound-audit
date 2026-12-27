"""Local stand-ins for b1_marker.py: one directory per case, every rejection has a partner that passes.  usage: python -B rehearse_b1_marker.py WORKDIR"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
work = os.path.abspath(sys.argv[1])
W = '77 /usr/bin/python3 -I -S -B /x/waiter_mig_b1_r3/waiter_mig_b1_r3.py --mode real'
OTHER = '5 /usr/bin/python3 /x/chain_mtr.py --seed 8 --mode real\n6 /usr/bin/python3 /x/waiter_mig_b1_r2/waiter_mig_b1_r2.py --mode real'
DEAD = {'event': 'FINAL', 'outcome': 'ABANDON_DEADLINE', 'launch_rc': None, 't': 'T'}
BAD = {'event': 'FINAL', 'outcome': 'CALLED', 'launch_rc': 1, 't': 'T'}
GOOD = {'event': 'FINAL', 'outcome': 'CALLED', 'launch_rc': 0, 't': 'T'}
base = dict(epochs=150, state='finished', wfdir='womd-s20261007-v1', final=BAD, procs='', gpu='', launch=False, start=False, done=False, called=False)
CASES = [  # name, changes, decision, written
    ('A_launch_rc1', {}, 'A', True),
    ('A_abandoned', dict(final=DEAD), 'A', True),
    ('A_launch_dir_there', dict(launch=True), 'A', True),
    ('B_waiter_gone', dict(final=None), 'B', True),
    ('C_died_after_launch', dict(final=GOOD, launch=True, start=True, called=True), 'C', True),
    ('C_waiter_gone_too', dict(final=None, launch=True, start=True, called=True), 'C', True),
    ('R_gpu_busy', dict(gpu='1798374'), 'REFUSE', False),
    ('R_gpu_query_fails', dict(gpu='QUERY_FAILS'), 'REFUSE', False),
    ('R_done_exists', dict(launch=True, done=True), 'D', False),
    ('R_wf_149', dict(epochs=149), 'REFUSE', False),
    ('R_wf_not_finished', dict(state='stopped'), 'REFUSE', False),
    ('R_wf_readcheck_only', dict(wfdir='womd-s20261007-v1-readcheck'), 'REFUSE', False),
    ('R_b1_running', dict(final=GOOD, launch=True, start=True, called=True, procs='9 bash /x/launch_b1/chain.sh'), 'D', False),
    ('R_compare_running', dict(final=GOOD, launch=True, start=True, called=True, procs='9 python compare_mig_r3.py'), 'D', False),
    ('R_waiter_waiting', dict(final=None, procs=W), 'D', False),
    ('R_called_no_launch', dict(final=None, called=True), 'REFUSE', False),
]
bad = 0
for name, ch, want, written in CASES:
    c = dict(base, **ch)
    b = os.path.join(work, name)
    os.makedirs(os.path.join(b, 'wf', c['wfdir'], 'runs', 'r'))
    os.makedirs(os.path.join(b, 'wait'))
    json.dump({'terminal_state': c['state'], 'target_epochs': 150, 'completed_epochs': c['epochs']}, open(os.path.join(b, 'wf', c['wfdir'], 'runs', 'r', 'run_end_record.json'), 'w'))
    with open(os.path.join(b, 'wait', 'waiter.log'), 'w') as f:
        f.write(json.dumps({'event': 'START'}) + '\n' + (json.dumps(c['final']) + '\n' if c['final'] else ''))
    if c['called']:
        open(os.path.join(b, 'wait', 'called'), 'w').close()
    open(os.path.join(b, 'procs'), 'w').write(OTHER + ('\n' + c['procs'] if c['procs'] else ''))
    open(os.path.join(b, 'gpu_apps'), 'w').write(c['gpu'])
    L = os.path.join(b, 'launch_b1')
    if c['launch']:
        os.makedirs(L)
    if c['start']:
        open(os.path.join(L, 't_start_unix'), 'w').write('1')
    done = os.path.join(L, 'CHAIN_DONE.json')
    if c['done']:
        open(done, 'w').write('ORIGINAL')
    run = lambda *x: subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'b1_marker.py'), '--mode', 'rehearsal', '--base', b.replace('\\', '/')] + list(x), capture_output=True, text=True)
    r0 = run()
    untouched = os.path.exists(done) == c['done']
    r1 = run('--write')
    got = json.loads(r1.stdout.split('DECISION ', 1)[1].splitlines()[0])['case'] if 'DECISION ' in r1.stdout else r1.stderr[-200:]
    text = open(done).read() if os.path.exists(done) else None
    ok = got == want and r0.returncode == 0 and untouched and r1.returncode == (0 if written else 3)
    if written:
        m = json.loads(text) if text else {}
        ok = ok and m.get('manual') is True and m.get('supplement') == 'CL1069' and m.get('case') == want and m.get('started') is c['start'] and not os.path.exists(done + '.cl1069_part')
        r2 = run('--write')  # a second call must not touch the file
        ok = ok and r2.returncode == 3 and open(done).read() == text
    else:
        ok = ok and text == ('ORIGINAL' if c['done'] else None)
    bad += not ok
    print('%s %s decision %s written %s' % ('PASS' if ok else 'FAIL', name, got, 'MARKER_WRITTEN' in r1.stdout))
print('REHEARSAL %s cases %d failed %d' % ('PASS' if not bad else 'FAIL', len(CASES), bad))
sys.exit(1 if bad else 0)
