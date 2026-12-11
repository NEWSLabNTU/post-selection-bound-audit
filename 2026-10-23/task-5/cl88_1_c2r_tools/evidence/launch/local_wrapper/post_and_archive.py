"""After the launch SSH, local only: re-run the read-only check into POST_SSH_CHECK.json (no SSH, runner not called), copy the
wrapper files as they are to evidence\\launch\\local_wrapper, print SHAs and the facts the start report states."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
OUT = TOOLS / 'evidence/launch/local_wrapper'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
cp = subprocess.run([sys.executable, '-B', str(HERE / 'pre_ssh_check.py')], capture_output=True, env=env)
(HERE / 'POST_SSH_CHECK.json').write_bytes(cp.stdout)
print('post check exit', cp.returncode, 'stderr bytes', len(cp.stderr))
r = json.loads(cp.stdout.decode('utf-8'))
print('provenance', r['provenance_problems'], 'local', r['c2r_local_problems'], 'history', r['history_problems'], 'bindings', r['server_bindings'])
print('launch stdin', r['launch_stdin'])
print('other stdin', r['other_stdin_unchanged'])
print('gate', r['gate'])
print('notes bad', [k for k, v in r['notes'].items() if not v['match']], 'tools bad', [k for k, v in r['tools'].items() if not v['match']])
print('deploy ev bad', [k for k, v in r['deploy_evidence_files'].items() if not v['match']], 'preflight ev bad', [k for k, v in r['preflight_evidence_files'].items() if not v['match']])
m = r['manifest']
print('manifest missing', m['missing'], 'changed', m['changed'], 'added outside expected', m['added_outside_expected'])
print('pycache', r['pycache_created'])
OUT.mkdir(parents=True, exist_ok=False)
for n in ('CONFIRMATION.txt', 'pre_ssh_check.py', 'launch_once.py', 'LOCAL_PRE_SSH_CHECK.json', 'LOCAL_PRE_SSH_CHECK.stderr.txt', 'LAUNCH_ONCE_LOG.json',
          'RUNNER_STDOUT.txt', 'RUNNER_STDERR.txt', 'POST_SSH_CHECK.json', 'extract.py', 'compare.py', 'post_and_archive.py'):
    shutil.copyfile(HERE / n, OUT / n)
for p in sorted(OUT.iterdir()):
    print('%8d %s %s' % (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest(), p.name))
print('attempt dirs', sorted(p.name for p in (TOOLS / 'evidence/launch').iterdir()))
