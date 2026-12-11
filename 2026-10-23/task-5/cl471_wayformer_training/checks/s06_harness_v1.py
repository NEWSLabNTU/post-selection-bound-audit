"""CL471 supplement 05 rehearsal: run a daemon's unchanged main() inside one stand-in world.

usage: s05_harness_v1.py WORLD MODE MAX_SLEEPS     MODE: stub | real | real_v2
Substituted module attributes (nothing else):
  W LZF OUT STATUS STATE RM XM   the paths, into WORLD (v2 has no RM: its products() is replaced)
  time.sleep                     short, counted; ends the harness after MAX_SLEEPS
  stub:  smi                     both cards idle
         subprocess.Popen        a child that prints one result line (WORLD/children.json: rid -> status)
  real / real_v2: Popen          the same argv and cwd, with entry_launcher.py replaced by s05_stop_launcher_v1.py
                                 (the real launcher and entry, stopped right after the budget reservation); nvidia-smi is the real one
"""
import importlib.util
import json
import os
import subprocess
import sys
import time
import types

world, mode, max_sleeps = sys.argv[1], sys.argv[2], int(sys.argv[3])
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(world, 'w')
name = 'formal_daemon_v2' if mode == 'real_v2' else 'formal_daemon_v3_1'
spec = importlib.util.spec_from_file_location(name, os.path.join(W, 'tools', name + '.py'))
fd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fd)

fd.W = W
fd.LZF = os.path.join(world, 'repack', 'lzf')
fd.OUT = os.path.join(world, 'train')
fd.STATUS = fd.OUT + '/STATUS_CL471.md'
fd.STATE = W + '/daemon_state.json'
RM = os.path.join(world, 'repack', 'markers')
if mode == 'real_v2':
    fd.products = lambda: sorted((n[:-3] for n in os.listdir(RM) if n.endswith('.ok')), key=lambda p: p.split('-batch-')[1][:4])
else:
    fd.RM = RM
    fd.XM = os.path.join(world, 'xfer', 'markers')
    fd.LOGS = os.path.join(world, 'formal_logs')

plan_path = os.path.join(world, 'children.json')
plan = json.load(open(plan_path)) if os.path.exists(plan_path) else {}
children = []


def popen(argv, **kw):
    rid = os.path.basename(argv[argv.index('--config') + 1])[:-5]
    with open(os.path.join(world, 'spawned.jsonl'), 'a') as f:
        f.write(json.dumps({'rid': rid, 'argv': argv, 'cwd': kw.get('cwd'), 'session': kw.get('start_new_session')}) + '\n')
    print('SPAWN', rid, flush=True)
    if mode == 'stub':
        result = json.dumps({'status': plan.get(rid, 'finished'), 'exit_code': 0})
        child = [sys.executable, '-c', 'import time;time.sleep(3);print(%r)' % result]
    else:
        child = [os.path.join(HERE, 's05_stop_launcher_v1.py') if a == 'entry_launcher.py' else a for a in argv]
    p = subprocess.Popen(child, **kw)
    children.append(p)
    return p


sleeps = [0, 0]  # calls, consecutive calls with nothing running


def finish(why):
    for p in children:
        try:
            p.wait(timeout=1500)
        except subprocess.TimeoutExpired:
            print('CHILD_STILL_RUNNING', p.pid, '(not signalled)', flush=True)
    print('HARNESS_END', why, flush=True)


def sleep(seconds):
    sleeps[0] += 1
    print('SLEEP %d asked %s' % (sleeps[0], seconds), flush=True)
    if mode != 'stub':
        s = json.load(open(fd.STATE)) if os.path.exists(fd.STATE) else {}
        runs = list(s.get('runs', {}).values())
        quiet = runs and all(r['state'] != 'running' and not r.get('restart_pending') for r in runs)
        sleeps[1] = sleeps[1] + 1 if quiet else 0
        if sleeps[1] >= 2:
            finish('nothing running or pending')
            raise SystemExit(0)
    if sleeps[0] >= max_sleeps:
        finish('sleep limit')
        raise SystemExit(0)
    time.sleep(5 if mode == 'stub' else 15)


fd.time = types.SimpleNamespace(time=time.time, strftime=time.strftime, sleep=sleep)
fd.subprocess = types.SimpleNamespace(run=subprocess.run, Popen=popen, DEVNULL=subprocess.DEVNULL)
if mode == 'stub':
    fd.smi = lambda args: '0, 1\n1, 1\n' if args[0].startswith('--query-gpu') else ''
fd.main()
finish('main returned')
