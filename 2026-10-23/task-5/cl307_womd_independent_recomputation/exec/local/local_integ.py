"""Local integration debugging (Windows, threads + pipes, workers=1): reference -> adjudicator <- observed port.
Not evidence (no bwrap, no fork, no cgroup; the 'historical control' is a synthetic control run).

  python local_integ.py WORKDIR      (WORKDIR/synth from local_check.py must exist)
"""
import hashlib
import json
import os
import shutil
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import local_check as LC  # noqa: E402

LC.setup()
import numpy as np  # noqa: E402
from pathlib import Path  # noqa: E402

work = sys.argv[1]
root = os.path.join(work, 'synth')
man = json.load(open(os.path.join(root, 'SYNTH_MANIFEST.json')))
import adapters as AD  # noqa: E402
import stand_in as SI  # noqa: E402
import cl298_c as D  # noqa: E402
import cl298_core as X8  # noqa: E402
AD.WOMD_ROOT = Path(root)
AD.WOMD_CACHE_SHA = man['cache_index_sha256']
AD.WOMD_INDEX = {int(s): v['index_sha256'] for s, v in man['seeds'].items()}
AD.WOMD_N = man['n']
fdir = os.path.join(root, 'cl279_port')
pcfg = {'womd_feature_dir': fdir, 'womd_seeds': [20261006, 20261007], 'workers': 1, 'chunk': 64,
        'womd_files': {f: [os.path.join(fdir, f), h] for f, h in man['csv'].items()}}
I = os.path.join(work, 'integ')
if os.path.exists(I):
    shutil.rmtree(I)
os.makedirs(I)
ctrl = os.path.join(I, 'control')
print('control rc', D.main_run(pcfg, ctrl))
csha = hashlib.sha256(open(os.path.join(ctrl, 'STAND-IN_CHECKS.json'), 'rb').read()).hexdigest()

import cl307_ref as REF  # noqa: E402
import cl307_adj as A  # noqa: E402
import cl307_adjmain as AM  # noqa: E402
import cl307_hooks as H  # noqa: E402
import cl307_portrun as PR  # noqa: E402
import cl307_guard as G  # noqa: E402
G.HOME_FLOOR = 0

P = {k: os.pipe() for k in ('ref', 'ci', 'co', 'fix')}
for ph in ('triplet', 'fault1', 'fault2', 'fault3', 'fault4'):
    for k in ('obs', 'gate', 'wrk'):
        P[ph + k] = os.pipe()
art = os.path.join(I, 'artifacts')
os.makedirs(art)
outs = {'triplet': os.path.join(I, 'trip'), 'fault1': os.path.join(I, 'f1')}
acfg = {'out_dir': art, 'reserve_bytes': 0, 'fd': {'ref': P['ref'][0], 'ctl_in': P['ci'][0], 'ctl_out': P['co'][1]},
        'csv': {f: [os.path.join(fdir, f), h] for f, h in man['csv'].items()},
        'control_checks': os.path.join(ctrl, 'STAND-IN_CHECKS.json'), 'control_checks_sha256': csha,
        'port_out': outs, 'bound_sha256': {}, 'home_path': work, 'expect_workers': 1, 'expect_numpy': np.__version__, 'expect_threads': None}
cp = os.path.join(I, 'adj.json')
json.dump(acfg, open(cp, 'w'))
ta = threading.Thread(target=lambda: print('adj rc', AM.main(['x', cp])))
ta.start()
rcfg = LC.ref_cfg(root, man)
json.dump(rcfg, open(os.path.join(I, 'ref.json'), 'w'))
tr = threading.Thread(target=lambda: print('ref rc', REF.main(['x', os.path.join(I, 'ref.json'), str(P['ref'][1])])))
tr.start()
tr.join()


def rj():
    return A.read_json_msg(P['co'][0])


def sj(o):
    A.send_json(P['ci'][1], o)


ev = rj()
print('sealed', {k: ev.get(k) for k in ('ok', 'first_failure', 'fault_meta')})
fx = json.dumps({'items': [{'id': 'LOCAL', 'ok': True, 'scope': 'local'}], 'branches': {}}).encode()
os.write(P['fix'][1], len(fx).to_bytes(8, 'little') + fx)
os.close(P['fix'][1])
sj({'cmd': 'fixtures', 'fd': P['fix'][0]})
print('fixtures', rj())
sk = ev['sample_k']


class Stop(BaseException):
    pass


def serve(name):
    while True:
        m = rj()
        if m is None:
            return
        if m.get('req') == 'admit':
            sj({'admit': True, 'reason': 'ok'})
        elif m.get('event') == 'phase_done':
            print('phase_done', m)
            return


real_exit = os._exit
for name, mode in (('triplet', 'run'), ('fault1', 'fault1'), ('fault2', 'fault2'), ('fault3', 'fault3'), ('fault4', 'fault4')):
    fm = dict(ev['fault_meta'].get(name, {}))
    if name == 'fault4':
        fm['run1_dir'] = os.path.join(outs['triplet'], 'STAND-IN_RUN_1')
    sj({'cmd': 'phase', 'name': name, 'mode': 'clean' if name == 'triplet' else 'fault', 'obs': P[name + 'obs'][0],
        'gate': P[name + 'gate'][1], 'wrk': P[name + 'wrk'][0], 'fault_meta': fm})

    def fake_exit(code):
        raise Stop()
    os._exit = fake_exit
    st = threading.Thread(target=serve, args=(name,))
    st.start()

    def runp():
        mut = PR.build_mutation(mode, fm, np)
        obs = H.Observer(P[name + 'obs'][1], P[name + 'gate'][0] if name != 'fault4' else None, P[name + 'wrk'][1], sk,
                         mode='fault' if mut else 'clean', mutation=mut, full_all=bool(mut))
        H.install(obs, D, X8, AD, SI)
        try:
            if mode in ('run', 'fault1'):
                D.main_run(pcfg, outs.get(name, os.path.join(I, name)))
            elif mode in ('fault2', 'fault3'):
                D.main_timing(pcfg, os.path.join(I, name), 20261006, fm['outer_fold'])
            elif mode == 'fault4':
                PR.summarize_replay(D, SI, np, {'fault': fm})
        except Stop:
            print(name, 'boundary stop')
        finally:
            sys.settrace(None)
            os.close(P[name + 'obs'][1])
            os.close(P[name + 'wrk'][1])
    tp = threading.Thread(target=runp)
    tp.start()
    tp.join()
    st.join()
    os._exit = real_exit
    sj({'cmd': 'port_exit', 'name': name, 'rc': 0 if name == 'triplet' else 70})
    print('ack', rj())
sj({'cmd': 'finalize', 'resources': {'local': True}, 'resource_stop': False})
print('verdict', json.dumps(rj())[:3000])
ta.join()
