"""CL v0.88.1 stage C launch: re-run the read-only check; only if everything still holds, call the bound runner exactly once.
This wrapper never repeats the call, whatever the runner returns, and refuses if evidence\\launch exists or its own log says
the runner was already called.  It needs CONFIRMATION.txt beside it (the user's words in the session, verbatim), written only
after the user confirmed.  Outputs stay in this scratchpad until the report step."""
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
WANT_STDIN = '3309611c1e3b65bfe7e2e5918cfe71727e016622c3a9530277dd8bf675d1b61b'
LINE = '批准 CL v0.88.1 阶段 C：launch'
EXPECTED_ADDED_NOTES = {'APPROVAL_NOTE_CL_v0_88_1_preflight.md', 'APPROVAL_NOTE_CL_v0_88_1_preflight_v2.md', 'APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md',
                        'APPROVAL_NOTE_CL_v0_88_1_stage_C_launch.md', 'STAGE_B_DEPLOY_REPORT.md', 'PREFLIGHT_REPORT.md'}
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LOG = HERE / 'LAUNCH_ONCE_LOG.json'


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def save(log):
    LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding='utf-8')


if LOG.exists() and json.loads(LOG.read_text(encoding='utf-8')).get('runner_called'):
    sys.exit('launch_once: the runner was already called; never again')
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
    bad += ['preflight evidence ' + k for k, v in r['preflight_evidence_files'].items() if not v['match']]
    bad += [k for k in ('provenance_problems', 'c2r_local_problems', 'history_problems') if r[k]]
    if r['server_bindings'] != 171 or r['payload']['bound_count'] != 171:
        bad.append('server bindings %r' % r['server_bindings'])
    if not r['launch_stdin']['match'] or r['launch_stdin']['sha256'] != WANT_STDIN:
        bad.append('launch stdin SHA')
    if r['payload']['mode'] != 'launch' or r['payload']['has_file_items']:
        bad.append('payload is not the launch payload')
    if (r['payload']['start'], r['payload']['through']) != ('train-s02-batch-0003', 'train-s02-batch-0001'):
        bad.append('payload arguments')
    if r['gate']['attempt'] != 1 or r['gate']['problems'] or r['gate']['evidence_launch_exists'] or r['gate']['evidence_polls_exists']:
        bad.append('gate')
    if r['gate']['approval_line_needed'] != LINE:
        bad.append('approval line')
    if r['preflight_launch_events'] or r['preflight_done']['launched'] is not False or r['preflight_attempt']['exit_code'] != 0:
        bad.append('preflight attempt_01 not as registered')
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
cp = subprocess.run([sys.executable, '-B', str(TOOLS / 'run_c2r_v4_1.py'), 'launch', LINE], capture_output=True, env=env, cwd=str(HERE))
log['runner_end_utc'] = now()
log['runner_exit'] = cp.returncode
(HERE / 'RUNNER_STDOUT.txt').write_bytes(cp.stdout)
(HERE / 'RUNNER_STDERR.txt').write_bytes(cp.stderr)
save(log)
print(json.dumps(log, indent=1, ensure_ascii=False))
sys.exit(cp.returncode)
