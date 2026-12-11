"""CL v0.88.1 stage B: re-run the read-only check; only if everything still holds, call the bound runner exactly once.
This wrapper never repeats the call, whatever the runner returns.  Outputs stay in this scratchpad until the report step."""
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
WANT_STDIN = 'e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a'
LINE = '批准 CL v0.88.1 阶段 B：deploy'
env = dict(os.environ, PYTHONIOENCODING='utf-8')


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


log = {'ssh_resolved': shutil.which('ssh'), 'python': sys.executable, 'precheck_start_utc': now()}
cp = subprocess.run([sys.executable, '-B', str(HERE / 'pre_ssh_check.py')], capture_output=True, env=env)
(HERE / 'LOCAL_PRE_SSH_CHECK.json').write_bytes(cp.stdout)
(HERE / 'LOCAL_PRE_SSH_CHECK.stderr.txt').write_bytes(cp.stderr)
log['precheck_exit'] = cp.returncode
r = json.loads(cp.stdout.decode('utf-8')) if cp.returncode == 0 else {}
bad = []
if cp.returncode != 0:
    bad.append('precheck exit %r' % cp.returncode)
else:
    bad += ['tool ' + k for k, v in r['tools'].items() if not v['match']]
    bad += ['file ' + k for k, v in r['deploy_files'].items() if not v['match']]
    bad += [k for k in ('provenance_problems', 'c2r_local_problems', 'history_problems') if r[k]]
    if not r['deploy_stdin']['match'] or r['deploy_stdin']['sha256'] != WANT_STDIN:
        bad.append('deploy stdin SHA')
    if r['gate']['attempt'] != 1 or r['gate']['problems'] or r['gate']['evidence_deploy_exists']:
        bad.append('gate')
    if r['manifest']['added'] != ['APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md'] or r['manifest']['missing'] or r['manifest']['changed']:
        bad.append('manifest')
    if not (log['ssh_resolved'] or '').lower().endswith(r'windows\system32\openssh\ssh.exe'):
        bad.append('ssh resolves to %r' % log['ssh_resolved'])
log['guard_problems'] = bad
if bad:
    log['runner_called'] = False
    (HERE / 'DEPLOY_ONCE_LOG.json').write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(log, indent=1, ensure_ascii=False))
    sys.exit(90)
log['runner_called'] = True
log['runner_start_utc'] = now()
(HERE / 'DEPLOY_ONCE_LOG.json').write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')
cp = subprocess.run([sys.executable, '-B', str(TOOLS / 'run_c2r_v4_1.py'), 'deploy', LINE], capture_output=True, env=env, cwd=str(HERE))
log['runner_end_utc'] = now()
log['runner_exit'] = cp.returncode
(HERE / 'RUNNER_STDOUT.txt').write_bytes(cp.stdout)
(HERE / 'RUNNER_STDERR.txt').write_bytes(cp.stderr)
(HERE / 'DEPLOY_ONCE_LOG.json').write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')
print(json.dumps(log, indent=1, ensure_ascii=False))
sys.exit(cp.returncode)
