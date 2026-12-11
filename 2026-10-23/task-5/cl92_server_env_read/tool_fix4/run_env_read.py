#!/usr/bin/env python3
"""CL v0.92 local runner for the one read-only server environment read.  PREPARED ONLY: not run in P1.

This read waits until CL v0.90 P2 has ended or the user has ruled the order waived (prompt section 3.0).
Steps, each stopping on failure:
  1. the approval line of the chosen variant must match exactly, and --cl90-p2-ended-or-waived must be given;
  2. the stdin script is rebuilt from READ_PLAN.json and remote_env_read.py and must match the stdin file and the SHA
     bound below; comparing that SHA with the approval note is still the executor's step before SSH;
  3. the local scan runs (read-only).  Without --confirmed, stop with exit 5 and no attempt directory;
  4. with --confirmed, the scan must show the VPN connected, no ssh-family client and no connection to the server;
  5. create the one evidence/server_env_read/<variant>/attempt_01, then one SSH.  No retry: an existing attempt means exit 4.
     A timeout keeps what arrived; a stdout without its done row is reported as a failure.

usage: run_env_read.py "<approval line>" --variant metadata|import-torch --cl90-p2-ended-or-waived [--confirmed "<words>"]
       run_env_read.py --write-stdin      (regenerate the two stdin files, refusing to change an existing one)"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APPROVAL_LINES = {'metadata': '批准 CL v0.92：服务器环境只读读取（变体 A）',
                  'import-torch': '批准 CL v0.92：服务器环境只读读取（变体 B，允许 import torch）'}  # neither stands in for the other
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'  # -S: no site, so no .pth or sitecustomize at startup; metadata is read from files
TIMEOUT = 900
SSH_EXE = r'C:\Windows\System32\OpenSSH\ssh.exe'
VPN_NAME = 'NEWSLAB442'
SERVER = '10.4.42.243'
VARIANTS = {'metadata': ('stdin_metadata_only.py', False), 'import-torch': ('stdin_import_torch.py', True)}
BOUND_STDIN = {'metadata': 'b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b',
               'import-torch': '6731ccda6c7a4ff6fa1a876779ca7357b3b486f565d3398c00b7b5d34d97e98f'}
SCAN = r'''
$vpn = @(Get-VpnConnection | Select-Object Name, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}})
$vpnAll = @(Get-VpnConnection -AllUserConnection | Select-Object Name, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}})
$clients = @(Get-CimInstance Win32_Process | Where-Object { [string]$_.Name -match '^(ssh|plink|putty|kitty|scp|sftp|winscp|mobaxterm)' } | Select-Object ProcessId, Name)
$tcp = @(Get-NetTCPConnection | Where-Object { $_.RemoteAddress -eq '10.4.42.243' } | Select-Object RemotePort, OwningProcess)
[pscustomobject]@{ vpn=@($vpn+$vpnAll); clients=$clients; tcp=$tcp } | ConvertTo-Json -Depth 4 -Compress
'''


def read_plan():
    with open(os.path.join(HERE, 'READ_PLAN.json'), encoding='utf-8') as handle:
        return json.load(handle)


def build_payload(plan, allow_import_torch):
    """The stdin script: the plan, the variant flag and the unchanged body, as exact bytes with LF line ends."""
    with open(os.path.join(HERE, 'remote_env_read.py'), encoding='utf-8', newline='') as handle:
        body = handle.read().replace('\r\n', '\n')
    head = 'PLAN = %s\nALLOW_IMPORT_TORCH = %s\n' % (json.dumps(plan, ensure_ascii=True, sort_keys=True), allow_import_torch)
    return (head + body).encode('utf-8')


def expected_shas():
    return {name: hashlib.sha256(build_payload(read_plan(), allow)).hexdigest() for name, allow in VARIANTS.values()}


def write_stdin():
    shas = {}
    for name, allow in VARIANTS.values():
        payload = build_payload(read_plan(), allow)
        path = os.path.join(HERE, name)
        if os.path.exists(path):
            with open(path, 'rb') as handle:
                if handle.read() != payload:
                    raise SystemExit('refusing to change %s: delete it deliberately if the plan changed' % name)
        else:
            with open(path, 'xb') as handle:
                handle.write(payload)
        shas[name] = hashlib.sha256(payload).hexdigest()
    return shas


def scan_local():
    done = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', SCAN], capture_output=True, text=True, timeout=120)
    return json.loads(done.stdout)


def _as_list(value):
    return value if isinstance(value, list) else ([] if value is None else [value])


def block_checks(scan, which_ssh):
    problems = []
    if not any(v.get('Name') == VPN_NAME and v.get('ConnectionStatus') == 'Connected' for v in _as_list(scan.get('vpn'))):
        problems.append('VPN %s is not connected' % VPN_NAME)
    if _as_list(scan.get('clients')):
        problems.append('ssh-family clients are running: %s' % scan['clients'])
    if _as_list(scan.get('tcp')):
        problems.append('connections to %s exist: %s' % (SERVER, scan['tcp']))
    if not which_ssh or which_ssh.lower() != SSH_EXE.lower():
        problems.append('ssh resolves to %r, not %s' % (which_ssh, SSH_EXE))
    return problems


def has_done_row(stdout):
    lines = stdout.splitlines()
    if not lines:
        return False
    try:
        return json.loads(lines[-1]).get('kind') == 'done'
    except ValueError:
        return False


def run(argv, ev_root=None, ssh=None, scanner=None, which=None):
    """Returns the exit code; ssh, scanner and which are injectable, and the tests always inject them."""
    parser = argparse.ArgumentParser()
    parser.add_argument('approval')
    parser.add_argument('--variant', required=True, choices=sorted(VARIANTS))
    parser.add_argument('--cl90-p2-ended-or-waived', action='store_true')
    parser.add_argument('--confirmed')
    args = parser.parse_args(argv)
    if args.approval != APPROVAL_LINES[args.variant]:
        print(json.dumps({'status': 'REFUSED', 'why': 'approval line differs for this variant'}, ensure_ascii=False))
        return 2
    if not args.cl90_p2_ended_or_waived:
        print(json.dumps({'status': 'REFUSED', 'why': 'this read waits until CL v0.90 P2 has ended or the user has waived the order'}, ensure_ascii=False))
        return 2
    name, allow = VARIANTS[args.variant]
    payload = build_payload(read_plan(), allow)
    with open(os.path.join(HERE, name), 'rb') as handle:
        if handle.read() != payload:
            print(json.dumps({'status': 'REFUSED', 'why': '%s differs from the rebuilt payload' % name}))
            return 3
    if hashlib.sha256(payload).hexdigest() != BOUND_STDIN[args.variant]:
        print(json.dumps({'status': 'REFUSED', 'why': 'the stdin SHA is not the one bound in this runner'}))
        return 3
    root = ev_root or os.path.join(os.path.dirname(HERE), 'evidence', 'server_env_read')
    attempt = os.path.join(root, args.variant, 'attempt_01')
    if os.path.exists(attempt):
        print(json.dumps({'status': 'REFUSED', 'why': 'the one attempt already exists: %s' % attempt}))
        return 4
    scan = (scanner or scan_local)()
    problems = block_checks(scan, (which or shutil.which)('ssh'))
    if not (args.confirmed and args.confirmed.strip()):
        print(json.dumps({'status': 'STOPPED_BEFORE_SSH', 'scan': scan, 'problems': problems,
                          'stdin_sha256': hashlib.sha256(payload).hexdigest()}, ensure_ascii=False))
        return 5
    if problems:
        print(json.dumps({'status': 'STOPPED_BEFORE_SSH', 'problems': problems}, ensure_ascii=False))
        return 5
    os.makedirs(attempt)
    with open(os.path.join(attempt, 'PAYLOAD.json'), 'x', encoding='utf-8') as handle:
        json.dump({'variant': args.variant, 'stdin_sha256': hashlib.sha256(payload).hexdigest(), 'ssh_argv': SSH + [REMOTE],
                   'approval': args.approval, 'confirmed': args.confirmed, 'scan': scan,
                   'cl90_p2_ended_or_waived': args.cl90_p2_ended_or_waived}, handle, ensure_ascii=False, indent=1)
    timed_out = False
    try:
        done = (ssh or subprocess.run)(SSH + [REMOTE], input=payload, capture_output=True, timeout=TIMEOUT)
        returncode, stdout, stderr = done.returncode, done.stdout, done.stderr
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        returncode, stdout, stderr = None, exc.stdout or b'', exc.stderr or b''
    with open(os.path.join(attempt, 'stdout.jsonl'), 'xb') as handle:
        handle.write(stdout)
    with open(os.path.join(attempt, 'stderr.txt'), 'xb') as handle:
        handle.write(stderr)
    has_done = has_done_row(stdout)
    with open(os.path.join(attempt, 'SSH_EXIT.json'), 'x', encoding='utf-8') as handle:
        json.dump({'returncode': returncode, 'timed_out': timed_out, 'has_done_row': has_done}, handle)
    print(json.dumps({'status': 'DONE', 'returncode': returncode, 'timed_out': timed_out, 'has_done_row': has_done, 'attempt': attempt}, ensure_ascii=False))
    return 0 if returncode == 0 and has_done else 1


if __name__ == '__main__':
    if sys.argv[1:] == ['--write-stdin']:
        print(json.dumps(write_stdin(), indent=1))
        sys.exit(0)
    sys.exit(run(sys.argv[1:]))
