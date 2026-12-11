# the original wrapper, its ssh process replaced by stored bytes: nothing is connected
import importlib.util, json, os, subprocess, sys, types
B = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(B, 'substitute_query.json')))
open(os.path.join(B, 'substitute_query.called'), 'x').close()
spec = importlib.util.spec_from_file_location('w', os.path.join(B, '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py'))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
done = types.SimpleNamespace(returncode=Q['rc'], stdout=Q['stdout'].encode('utf-8'), stderr=b'')
W.subprocess = types.SimpleNamespace(run=lambda *a, **k: done, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
if Q.get('host'):
    sys.argv[sys.argv.index('10.4.42.243')] = Q['host']
if Q.get('script'):
    sys.argv[sys.argv.index('--script') + 1] = os.path.join(B, Q['script'])
code = W.main()
if Q.get('extra'):
    print(Q['extra'])
sys.exit(code)
