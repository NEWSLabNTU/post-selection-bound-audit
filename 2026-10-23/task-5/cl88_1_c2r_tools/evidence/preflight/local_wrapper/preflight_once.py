"""CL v0.88.1 preflight: re-run the read-only check; only if everything still holds, call the bound runner exactly once.
This wrapper never repeats the call, whatever the runner returns, and refuses if any evidence\\preflight exists.
It needs CONFIRMATION.txt beside it (the user's words in the session, verbatim), written only after the user confirmed.
Outputs stay in this scratchpad until the report step."""
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
WANT_STDIN = '19fb7173f0a07e44d62fa74621acb3397a35d5c30c3e630a7d9543ccbd2e78c1'
LINE = '批准 CL v0.88.1 只读预检：preflight'
EXPECTED_ADDED_NOTES = {'APPROVAL_NOTE_CL_v0_88_1_preflight.md', 'APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md',
                        'APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md', 'STAGE_B_DEPLOY_REPORT.md'}
env = dict(os.environ, PYTHONIOENCODING='utf-8')


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def save(log):
    (HERE / 'PREFLIGHT_ONCE_LOG.json').write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')


log = {'ssh_resolved': shutil.which('ssh'), 'python': sys.executable, 'precheck_start_utc': now()}
conf = HERE / 'CONFIRMATION.txt'
log['user_confirmation_verbatim'] = conf.read_text(encoding='utf-8').strip() if conf.is_file() else None
cp = subprocess.run([sys.executable, '-B', str(HERE / 'pre_ssh_check.py')], capture_output=True, env=env)
(HERE / 'LOCAL_PRE_SSH_CHECK.json').write_bytes(cp.stdout)
(HERE / 'LOCAL_PRE_SSH_CHECK.stderr.txt').write_bytes(cp.stderr)
log['precheck_exit'] = cp.returncode
vpn = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command',
                      "(Get-VpnConnection -Name NEWSLAB442).ConnectionStatus; (Find-NetRoute -RemoteIPAddress 10.4.42.243 | Select-Object -First 1 -ExpandProperty InterfaceAlias)"],
                     capture_output=True)
log['vpn_observed'] = {'rc': vpn.returncode, 'stdout': vpn.stdout.decode('utf-8', 'replace').split(), 'stderr': vpn.stderr.decode('utf-8', 'replace')[-400:]}
r = json.loads(cp.stdout.decode('utf-8')) if cp.returncode == 0 else {}
bad = []
if not log['user_confirmation_verbatim']:
    bad.append('no user confirmation recorded')
if cp.returncode != 0:
    bad.append('precheck exit %r' % cp.returncode)
else:
    bad += ['note ' + k for k, v in r['notes'].items() if not v['match']]
    bad += ['tool ' + k for k, v in r['tools'].items() if not v['match']]
    bad += ['file ' + k for k, v in r['deployed_files_local'].items() if not v['match']]
    bad += ['deploy evidence ' + k for k, v in r['deploy_evidence_files'].items() if not v['match']]
    bad += [k for k in ('provenance_problems', 'c2r_local_problems', 'history_problems') if r[k]]
    if r['server_bindings'] != 171 or r['payload']['bound_count'] != 171:
        bad.append('server bindings %r' % r['server_bindings'])
    if not r['preflight_stdin']['match'] or r['preflight_stdin']['sha256'] != WANT_STDIN:
        bad.append('preflight stdin SHA')
    if r['payload']['mode'] != 'preflight' or r['payload']['has_file_items']:
        bad.append('payload is not the read-only preflight payload')
    if r['gate']['attempt'] != 1 or r['gate']['problems'] or r['gate']['evidence_preflight_exists']:
        bad.append('gate')
    m = r['manifest']
    if m['added_outside_expected'] or m['missing'] or m['changed'] or not EXPECTED_ADDED_NOTES <= set(m['added']):
        bad.append('manifest')
    if not (log['ssh_resolved'] or '').lower().endswith(r'windows\system32\openssh\ssh.exe'):
        bad.append('ssh resolves to %r' % log['ssh_resolved'])
if log['vpn_observed']['stdout'][:2] != ['Connected', 'NEWSLAB442']:
    bad.append('VPN NEWSLAB442 not observed connected and routing the server: %r' % log['vpn_observed']['stdout'])
log['guard_problems'] = bad
if bad:
    log['runner_called'] = False
    save(log)
    print(json.dumps(log, indent=1, ensure_ascii=False))
    sys.exit(90)
log['runner_called'] = True
log['runner_start_utc'] = now()
save(log)
cp = subprocess.run([sys.executable, '-B', str(TOOLS / 'run_c2r_v4_1.py'), 'preflight', LINE], capture_output=True, env=env, cwd=str(HERE))
log['runner_end_utc'] = now()
log['runner_exit'] = cp.returncode
(HERE / 'RUNNER_STDOUT.txt').write_bytes(cp.stdout)
(HERE / 'RUNNER_STDERR.txt').write_bytes(cp.stderr)
save(log)
print(json.dumps(log, indent=1, ensure_ascii=False))
sys.exit(cp.returncode)
