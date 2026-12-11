"""CL v0.96 fix1 local runner: the one read-only SSH of the G2 preflight of the residual train-s02-batch-0001 (fix1 note bdd6a1dc...,
approval note bd0aa853..., rulings aa8252f2..., prompt 872701c0...; earlier in this list wins).  The notes cover local work only: this
runner is not to be called with --confirmed until the tool has been reviewed and G2 has its own approval.
Saved next to run_g2_preflight.py (d549e4a9...), which is kept as it was; derived from CL v0.90 run_c2r_0001_readonly_fix2.py (ae3def29...).

argv: run_g2_preflight_fix1.py "<approval line>" [--confirmed "<the user's words, verbatim>"]
SSH_TIMEOUT_S (fix1 note item 3) is a limit on the wait, not a forecast.  A timeout, 255 or an unclear result saves the evidence and
stops, no retry; the local ssh ending does not prove the remote Python ended: remote_completion_unknown is recorded, nothing more is done.
Fixed order:
  1. evidence/g2/ must hold no attempt_* entry; otherwise print it and exit 4 (nothing inferred, nothing cleaned);
  2. full-SHA checks of every binding; candidate check in memory (its SHA, the base SHA, the structural difference exactly
     $.acceptance[1], no repeated batch_id, each field against the prompt's values and the history evidence); stdin generated from
     that candidate; forbidden-token scan of the remote script; compile in memory; stdin SHA = EXPECTED_STDIN_SHA.  Any failure
     exits 3.  The candidate goes to the server only inside stdin, labelled 候选值，未部署, and is never written there;
  3. read-only local listing of the connection-related processes, VPN entries, routes and TCP connections (no packet sent, no
     process touched), saved under evidence/local_scan/; without --confirmed stop here with exit 5 and no attempt dir; with
     --confirmed the listing must also show the VPN connected, no ssh-family client and no connection to the server, and `ssh` must
     resolve to Windows OpenSSH -- otherwise exit 5, no attempt dir;
  4. create the one evidence/g2/attempt_01/ with stdin.sha256 and PAYLOAD.json;
  5. one SSH; write stdout.jsonl, stderr.txt, attempt.json, SSH_EXIT.json.  No retry; an attempt once registered is never cleaned up;
  6. judge() in memory over whatever came back, with the bound shared_budget.evaluate for the four gates: G2_JUDGEMENT.json.  True /
     False / None (unknown); a missing input is None, never True.  Exit 0 only if SSH and the done row are fine and every criterion
     is True; exit 6 if the run was fine but a criterion is False or None; exit 1 if the SSH run itself was not fine."""
import base64
import datetime
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(HERE))
import snapshot_old_evidence  # noqa: E402  (same folder; read-only manifest of the existing evidence dirs)

TOOL_VERSION = 'cl-v0.96-g2-fix1'
APPROVAL_LINE = '批准 CL v0.96：G2 只读预检'
REMOTE_SCRIPT = HERE / 'remote_g2_preflight_fix1.py'
SSH_TIMEOUT_S = 7200
EXPECTED_STDIN_SHA = '45fa09242f6bbe5474ad43926894e1d36044143e70b22212cc2d577c163496f1'  # READ_LIST_CL96.md
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
SSH_EXE = r'C:\Windows\System32\OpenSSH\ssh.exe'
SERVER = '10.4.42.243'
VPN_NAME = 'NEWSLAB442'
ACCOUNT, HOSTNAME = 'thsxw', 'newslab-server243'  # CL90 stdout row 4

BASE_REL = 'cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json'
BASE_SHA = '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'
CANDIDATE_REL = 'cl95_0001_residual_acceptance_prep/SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json'
CANDIDATE_SHA = '629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2'
SCAN_PAYLOAD_REL = 'cl88_1_c2r_tools/evidence/preflight/attempt_01/PAYLOAD.json'  # isolation_root, target_roots, daemon argv, watch names, ruling files, config name
CL90_STDOUT_REL = 'cl90_c2r_0001_readonly_check/evidence/check/attempt_01/stdout.jsonl'  # receipt, checker_plan, stat of 0.h5
CL88_STDOUT_REL = 'cl88_1_c2r_tools/evidence/preflight/attempt_01/stdout.jsonl'  # historical sizes of the batch-6 reference (the config has none)
ACCEPT_0008_REL = 'cl75_driver_v4/stage_b3/evidence/files/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json'  # local copy of the record of batch 0008
SHARED_BUDGET_REL = 'cl76_supplement_6_7/deploy/task_CL76_supplement_v1/shared_budget.py'
LOCAL_COPIES = 'cl76_supplement_6_7/deploy/task_CL76_supplement_v1/'
COMMON_UTILS_KEY = 'unitraj/datasets/common_utils.py'  # serial_driver.py L271: under unitraj_root, not the code dir
CROSS_STAGE_NAME = 'cross_stage_ledger.py'
BINDINGS = (  # approval note, rulings, prompt, plan, read-boundary base, configs, code (INPUT_INVENTORY section E), scan and history sources
    ('cl96_g2_preflight_tool/APPROVAL_NOTE_CL_v0_96_fix1.md', 'bdd6a1dc59e4757a081b88c6758c2cbf05dfe1f9c098f5882ccd3eef2b0ca562'),
    ('cl96_g2_preflight_tool/APPROVAL_NOTE_CL_v0_96.md', 'bd0aa8533ba7dd08d455e4ea853ae3340b392bb4131ed0ee41037dd443355b60'),
    ('cl96_g2_preflight_tool/remote_g2_preflight.py', 'c860e6e2653775de259ea26c56b33524097d78e890e1c43d760952e4134cddbc'),
    ('cl96_g2_preflight_tool/run_g2_preflight.py', 'd549e4a93847e8fded08b2767723302e478582e772d70bc9e41d78a6c8bbaf80'),
    (CL88_STDOUT_REL, 'a9b58ce6a7c9d60cfa6e05044613878e0caf14aa0e8c38c90e931776fc71233c'),
    (ACCEPT_0008_REL, 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'),
    ('cl96_g2_preflight_tool/RULINGS_2026-10-31_1110_g2_tool_prep.md', 'aa8252f26db88e660926895ec1ee7fc3abd92134253500e2e68252cda733d44f'),
    ('cl96_g2_preflight_tool/PROMPT_CL_v0_96_g2_preflight_tool_local.md', '872701c07c2c1e41d05091077fa0bf0288abae46c3ad580def09509a1e417ca0'),
    ('cl95_0001_residual_acceptance_prep/SERVER_PLAN_ACCEPT_0001_v3.md', '4182b767ca8cad17e0985a2c5fc362ae17be64c6cc6966166878a584bd297ee0'),
    ('cl95_0001_residual_acceptance_prep/APPROVAL_NOTE_CL_v0_95_erratum_plan_rev.md', '2c0ebf8dd75f26e6789434e68ff71ea34426b919d9504e38beb472a0857e5997'),
    ('cl95_0001_residual_acceptance_prep/APPROVAL_NOTE_CL_v0_95.md', '0495dc0f5a32333b630ba25a30ade3e3d4e4c183733c7e98ae7683c2141787ea'),
    ('cl95_0001_residual_acceptance_prep/RULINGS_2026-10-31_1047_budget_withdrawn.md', 'cafd7bcb0db85ba5fb739bc9570d185993a684511d01c490ea694511919c08c6'),
    ('cl95_0001_residual_acceptance_prep/INPUT_INVENTORY.md', '67fac205d84bc860c4b27b33fc1f6f709049792482d870db8fdc45779d6c097c'),
    ('cl90_c2r_0001_readonly_check/remote_c2r_0001_readonly_fix2.py', '607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b'),
    ('cl90_c2r_0001_readonly_check/run_c2r_0001_readonly_fix2.py', 'ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46'),
    ('cl88_1_c2r_tools/remote_c2r_v4_1.py', 'fa71d0e8f94a3a72da5b2c0c18b7c55d88df666a6f5aa9b2dffa97718b3cfb74'),
    (SCAN_PAYLOAD_REL, 'e6655c331be4ee299972068af37be974691ef5020d633062a92aa464d0067cef'),
    (CL90_STDOUT_REL, '344a3ccf132093f6312fadb9783f15a4f90dc5b7a0998808d448501a139b8eff'),
    (BASE_REL, BASE_SHA),
    (CANDIDATE_REL, CANDIDATE_SHA),
    ('cl83_driver_v4_1/serial_driver.py', '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'),
    (SHARED_BUDGET_REL, '69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4'),
    (LOCAL_COPIES + 'd_parent.py', '1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03'),
    (LOCAL_COPIES + 'base_dataset_provenance.py', '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'),
    (LOCAL_COPIES + 'dev_filter_confirm.py', 'c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0'),
    (LOCAL_COPIES + 'expected_set.py', '99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568'),
    (LOCAL_COPIES + 'ledger_client.py', 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'),
    (LOCAL_COPIES + 'run_full_autobot_h5.py', 'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f'),
    (LOCAL_COPIES + 'supervisor.py', '4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f'),
    (LOCAL_COPIES + 'v4_rules.py', 'a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b'),
    (LOCAL_COPIES + 'verify_full_h5.py', 'a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd'),
    ('readonly_consumer_binding_20261026/originals/project/unitraj/datasets/common_utils.py', 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'),
    ('cl83_driver_v4_1/APPROVAL_NOTE_CL_v0_83.md', '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8'),
    ('cl83_driver_v4_1/PROMPT_CL_v0_83_driver_v4_1_local.md', 'de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152'),
    ('cl83_driver_v4_1/ruling/RESUME_EXCEPTION_RULING_dev-v1.json', '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87'),
)
CROSS_STAGE_LOCAL = T5.parent / 'task-4' / 'task_C_v1_2' / 'code' / CROSS_STAGE_NAME  # INPUT_INVENTORY section E; outside task-5
CROSS_STAGE_SHA = '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
# prompt section 1 and approval note item 3: checked against the candidate and the history evidence, never embedded from here
PROMPT_VALUES = {
    'batch_id': 'train-s02-batch-0001',
    'output_root': '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full',
    'token': '675f6a5dba724b13a7c382cb01884083',
    'receipt_path': '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json',
    'receipt_sha256': 'c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1',
    'tree_sha256': '25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0'}
CHECKER_NAME = 'checker_plan.json'
CHECKER_SHA = '7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22'
H5_TARGET_SHA = '0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486'
IDENTITIES_NAME = 'identities.json'
IDENTITIES_SHA = '33374d6d80b8e4d59a6d26a0b16877f5f8001e55f946b90ed4942444c166f237'
PROVENANCE_NAME = 'provenance.jsonl'
PROVENANCE_BYTES = 7306464  # registered size: CL90 stat table; only stat, checker_plan has no binding for it
H5_NAME = '0.h5'
H5_BYTES = 10791865942
NEXT_FUTURE = {'autobot_h5': 0}  # rulings 11:10 item 1: for this evaluation only
PRODUCT_FILES = 8  # plan v3 section 3.2
PRODUCT_FORBIDDEN = re.compile(r'^(?:supervisor_receipt.*|checker\..*|gate_report\.json|expected_set\.json|verification\.json)$')

FORBIDDEN_TOKENS = (
    "'w'", '"w"', "'wb'", '"wb"', "'a'", '"a"', "'ab'", '"ab"', "'x'", '"x"', "'xb'", '"xb"', "'r+'", "'rb+'", "'r+b'",
    "'w+'", "'a+'", "'+'", '"+"', 'os.remove', 'os.unlink', 'os.rename', 'os.replace', 'os.rmdir', 'os.removedirs',
    'os.mkdir', 'os.makedirs', 'os.chmod', 'os.lchmod', 'os.chown', 'os.lchown', 'os.utime', 'os.truncate',
    'os.ftruncate', 'os.symlink', 'os.link', 'os.mkfifo', 'os.mknod', 'os.write', 'os.open', 'os.kill', 'os.killpg',
    'os.system', 'os.popen', 'os.exec', 'os.spawn', 'os.fork', 'os.setuid', 'os.seteuid', 'os.setgid', 'os.chdir',
    'os.putenv', 'os.environ[', 'shutil', 'signal.', 'import signal', 'shell=True', 'subprocess.run',
    'subprocess.call', 'subprocess.check_call', 'subprocess.check_output', 'subprocess.getoutput',
    'subprocess.getstatusoutput', 'eval(', 'exec(', '__import__', 'write_text', 'write_bytes', '.touch(', '.mkdir(', '.unlink(', '.rmdir(',
    'tempfile', 'sendto', 'sendmsg', 'ctypes', 'fcntl', 'mmap', 'sudo', 'pkexec', '.terminate(', '.kill(',
    '.send_signal(', 'pickle', 'h5py', 'torch', 'cuda', 'accept_residual', 'accept-residual', 'ACCEPT_EXPECT', 'ACCEPT_VERIFY', "'unshare'",
    'journalctl', 'dmesg', 'timedatectl', 'realpath', 'lexists', 'os.listdir', 'os.walk', 'iter(lambda', 'import serial_driver', 'import shared_budget', 'import cross_stage',
    'import d_parent', 'import common_utils', 'INSERT', 'UPDATE', 'DELETE', 'DROP', 'PRAGMA', 'ATTACH', 'mode=rw', '.commit(', 'executescript')
IDENTITY_IN_SCRIPT = (re.compile(r'\b[0-9a-f]{32}\b'), re.compile(r'\b[0-9a-f]{64}\b'), re.compile(r'train-s02-batch-'), re.compile(r'/mnt/disk1'), re.compile(r'run-\d{6,}'))
EXACTLY_ONCE = ('subprocess.Popen(', 'socket.socket(', '.sendall(', 'os.readlink(', 'os.stat(', 'os.statvfs(', 'sqlite3.connect(', 'import pathlib', 'import sqlite3',
                'path.stat()', "?mode=ro&immutable=1', uri=True")
BLOCK_NAMES = ('ssh', 'plink', 'putty', 'kitty', 'scp', 'sftp', 'winscp', 'mobaxterm', 'xshell', 'xftp', 'termius',
               'tabby', 'mremoteng', 'securecrt')
SCAN_PS = r'''
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'SilentlyContinue'
$t0 = (Get-Date).ToString('o')
$all = @(Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, CommandLine, @{n='Created';e={ if ($_.CreationDate) { $_.CreationDate.ToString('o') } }})
$exactNames = @('ssh','ssh-agent','sshd','plink','putty','pageant','kitty','wsl','wslhost','bash','MobaXterm','Code','tmux','scp','sftp','WinSCP','Xshell','Xftp','Termius','Tabby','mRemoteNG','SecureCRT','mintty')
$exact = @($all | Where-Object { $exactNames -contains [IO.Path]::GetFileNameWithoutExtension([string]$_.Name) })
$pat = 'ssh|plink|putty|pageant|kitty|moba|xshell|xftp|winscp|termius|tabby|mremote|securecrt|wsl|tmux|remote-ssh|10\.4\.42\.243|thsxw|poll_c2|run_c2|remote_c2|run_g2|remote_g2'
$skip = @($PID, RUNNER_PID)
$matched = @($all | Where-Object { (([string]$_.Name + ' ' + [string]$_.CommandLine) -match $pat) -and ($skip -notcontains $_.ProcessId) })
$py = @($all | Where-Object { [string]$_.Name -match '^python' })
$vpn = @(Get-VpnConnection | Select-Object Name, ServerAddress, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}}, @{n='TunnelType';e={[string]$_.TunnelType}}, SplitTunneling)
$vpnAll = @(Get-VpnConnection -AllUserConnection | Select-Object Name, ServerAddress, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}}, @{n='TunnelType';e={[string]$_.TunnelType}}, SplitTunneling)
$adapters = @(Get-NetAdapter | Select-Object Name, InterfaceDescription, @{n='Status';e={[string]$_.Status}})
$routes = @(Get-NetRoute | Where-Object { $_.DestinationPrefix -like '10.4.42.*' } | Select-Object DestinationPrefix, InterfaceAlias, NextHop)
$find = @(Find-NetRoute -RemoteIPAddress 10.4.42.243 | Select-Object InterfaceAlias, IPAddress, DestinationPrefix, NextHop)
$tcp = @(Get-NetTCPConnection | Where-Object { $_.RemoteAddress -eq '10.4.42.243' } | Select-Object LocalAddress, LocalPort, RemoteAddress, RemotePort, @{n='State';e={[string]$_.State}}, OwningProcess)
$sshCmd = (Get-Command ssh).Source
[pscustomobject]@{ started=$t0; ended=(Get-Date).ToString('o'); scanner_pid=$PID; runner_pid=RUNNER_PID; process_total=$all.Count; exact_name=$exact; pattern_match=$matched; python=$py; vpn=$vpn; vpn_all_user=$vpnAll; adapters=$adapters; routes=$routes; find_route=$find; tcp_to_server=$tcp; ssh_in_powershell=$sshCmd } | ConvertTo-Json -Depth 4 -Compress
'''


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now_pair():
    t = datetime.datetime.now(datetime.timezone.utc)
    return t.isoformat(), t.astimezone().isoformat()


def dump(path, obj):
    path.write_bytes((json.dumps(obj, indent=1, ensure_ascii=False, default=str) + '\n').encode('utf-8'))


def check_bindings(root=T5, bindings=BINDINGS):
    rows = []
    for rel, want in bindings:
        p = root / rel
        got = sha(p.read_bytes()) if p.is_file() else None
        rows.append({'path': rel, 'registered': want, 'actual': got, 'equal': got == want})
    cross = sha(CROSS_STAGE_LOCAL.read_bytes()) if CROSS_STAGE_LOCAL.is_file() else None
    rows.append({'path': str(CROSS_STAGE_LOCAL), 'registered': CROSS_STAGE_SHA, 'actual': cross, 'equal': cross == CROSS_STAGE_SHA})
    return {'files': rows, 'problems': [r['path'] for r in rows if not r['equal']]}


# ---------------------------------------------------------------- the candidate (approval note item 2)

def diff_paths(a, b, where='$'):
    """Every path at which two parsed JSON values differ, stopping at the first differing node on each branch."""
    if type(a) is not type(b):
        return [where]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append('%s.%s' % (where, k))
            else:
                out.extend(diff_paths(a[k], b[k], '%s.%s' % (where, k)))
        return out
    if isinstance(a, list):
        out = []
        for i in range(max(len(a), len(b))):
            if i >= len(a) or i >= len(b):
                out.append('%s[%d]' % (where, i))
            else:
                out.extend(diff_paths(a[i], b[i], '%s[%d]' % (where, i)))
        return out
    return [] if a == b else [where]


def check_candidate(base_raw, cand_raw, base_sha=BASE_SHA, cand_sha=CANDIDATE_SHA, values=PROMPT_VALUES):
    """In memory only: nothing is written and nothing is sent by this function."""
    problems = []
    if sha(base_raw) != base_sha:
        problems.append('base config SHA %s differs from the bound %s' % (sha(base_raw), base_sha))
    if sha(cand_raw) != cand_sha:
        problems.append('candidate config SHA %s differs from the bound %s' % (sha(cand_raw), cand_sha))
    base, cand = json.loads(base_raw.decode('utf-8')), json.loads(cand_raw.decode('utf-8'))
    paths = diff_paths(base, cand)
    if paths != ['$.acceptance[1]']:
        problems.append('structural difference is %s, not exactly $.acceptance[1]' % paths)
    acc = cand.get('acceptance') or []
    ids = [a.get('batch_id') for a in acc]
    if len(set(ids)) != len(ids):
        problems.append('acceptance batch_id repeated: %s' % ids)
    a1 = acc[1] if len(acc) > 1 else {}
    entry = next((e for e in cand.get('sequence', []) if e.get('batch_id') == a1.get('batch_id')), {})
    field_rows = {
        'batch_id': (a1.get('batch_id'), values['batch_id']), 'output_root': (a1.get('output_root'), values['output_root']),
        'token': (a1.get('token'), values['token']), 'receipt_path': ((a1.get('close_receipt') or {}).get('path'), values['receipt_path']),
        'receipt_sha256': ((a1.get('close_receipt') or {}).get('sha256'), values['receipt_sha256']),
        'tree_sha256': (a1.get('expected_tree_state_sha256'), values['tree_sha256']),
        'sequence_output_root': (entry.get('output_root'), values['output_root'])}
    for name, (got, want) in field_rows.items():
        if got != want:
            problems.append('candidate %s %r differs from %r' % (name, got, want))
    if set(a1) != {'batch_id', 'close_receipt', 'expected_tree_state_sha256', 'output_root', 'token'}:
        problems.append('candidate acceptance[1] keys %s' % sorted(a1))
    return {'base_sha256': sha(base_raw), 'candidate_sha256': sha(cand_raw), 'structural_difference': paths, 'acceptance_batch_ids': ids,
            'fields': {k: {'candidate': g, 'expected': w, 'equal': g == w} for k, (g, w) in field_rows.items()}, 'problems': problems,
            'note': 'checked in memory on this machine; not deployed, not read through the server load_config'}, cand


def check_history(stdout_raw):
    """The bound CL90 evidence against the values the payload relies on (the length of 0.h5, the checker_plan target, the receipt)."""
    rows = [json.loads(l) for l in stdout_raw.decode('utf-8').splitlines()]
    parts = sorted((r for r in rows if r.get('item') == 'BATCH_RECEIPT.json' and 'b64' in r), key=lambda r: r['part'])
    receipt = b''.join(base64.b64decode(r['b64']) for r in parts)
    close = next(s for s in json.loads(receipt.decode('utf-8'))['steps'] if s['step'] == 'close_held')['result']
    checker = next(r for r in rows if r.get('item') == CHECKER_NAME)['text']
    target = json.loads(checker)['batches'][0]['target_artifact']
    table = next(r for r in rows if r.get('item') == 'stat_table')
    size = next(e for e in table['entries'] if e['name'] == H5_NAME)['size']
    identities = json.loads(checker)['batches'][0]['identities']
    prov = next(e for e in table['entries'] if e['name'] == PROVENANCE_NAME)['size']
    pairs = {'identities_sha256': (identities['sha256'], IDENTITIES_SHA), 'identities_path': (identities['path'], PROMPT_VALUES['output_root'] + '/' + IDENTITIES_NAME),
             'provenance_bytes': (prov, PROVENANCE_BYTES), 'receipt_sha256': (sha(receipt), PROMPT_VALUES['receipt_sha256']), 'receipt_token': (close.get('token'), PROMPT_VALUES['token']),
             'receipt_tree': (close['residual']['tree_state_sha256'], PROMPT_VALUES['tree_sha256']), 'checker_sha256': (sha(checker.encode('utf-8')), CHECKER_SHA),
             'target_sha256': (target['sha256'], H5_TARGET_SHA), 'h5_bytes': (size, H5_BYTES)}
    return {'pairs': {k: {'evidence': a, 'tool': b, 'equal': a == b} for k, (a, b) in pairs.items()},
            'problems': [k for k, (a, b) in pairs.items() if a != b], 'residual': close['residual'], 'committed_residual_bytes': close['committed_residual_bytes']}


def reference_sizes(cand, cl88_stdout_raw):
    """The bound config gives the path and SHA of the two batch-6 files and no size.  The size is the one the bound CL88.1 preflight measured for
    exactly that path with exactly that SHA, or the preparation fails."""
    rows = [json.loads(l) for l in cl88_stdout_raw.decode('utf-8').splitlines()]
    files = next(r for r in rows if r.get('kind') == 'bound_files')['files']
    out = {}
    for key, ref in cand['signature_reference_batch6_sample'].items():
        row = next(f for f in files if f['path'] == ref['path'])
        if row.get('sha256') != ref['sha256'] or row.get('stable') is not True or row.get('is_symlink') is not False or type(row.get('size')) is not int:
            raise ValueError('CL88.1 evidence differs from the config for %s' % ref['path'])
        out[key] = {'path': ref['path'], 'sha256': ref['sha256'], 'bytes': row['size'], 'bytes_source': CL88_STDOUT_REL}
    return out


def gather_extras(cand, root=T5):
    return {'reference': reference_sizes(cand, (root / CL88_STDOUT_REL).read_bytes()), 'accept_0008_sha256': sha((root / ACCEPT_0008_REL).read_bytes())}


def build_payload(cand, scan_payload, cand_sha=CANDIDATE_SHA, base_sha=BASE_SHA, extras=None):
    """Every batch field comes from the candidate as read; the rest from the bound config, the bound CL88.1 payload and the constants."""
    extras = extras or gather_extras(cand)
    a1 = cand['acceptance'][1]
    entry = next(e for e in cand['sequence'] if e['batch_id'] == a1['batch_id'])
    inputs = [{'path': a1['output_root'] + '/' + IDENTITIES_NAME, 'rel': IDENTITIES_NAME, 'sha256': IDENTITIES_SHA, 'group': 'identities'}]
    for name in ('scene_manifest', 'start_tokens', 'a_targets', 'dataset_mapping'):
        inputs.append({'path': entry[name]['path'], 'rel': name, 'sha256': entry[name]['sha256'], 'group': 'batch_input'})
    inputs.append({'path': cand['a_ego_exclusions']['path'], 'rel': 'a_ego_exclusions', 'sha256': cand['a_ego_exclusions']['sha256'], 'group': 'batch_input'})
    old = cand['acceptance'][0]
    inputs.append({'path': cand['control_dir'] + '/acceptance/ACCEPTANCE_%s.json' % old['token'], 'rel': 'acceptance_record_' + old['batch_id'], 'sha256': extras['accept_0008_sha256'], 'group': 'acceptance_existing'})
    code = cand['code_dir']
    files = []
    for name, digest in sorted(cand['code_sha256'].items()):
        base, group = (cand['unitraj_root'], 'unitraj_root') if name == COMMON_UTILS_KEY else (code, 'code_dir')
        files.append({'path': base + '/' + name, 'rel': name, 'sha256': digest, 'group': group})
    for name, digest in sorted(scan_payload['ruling_files'].items()):
        files.append({'path': code + '/' + name, 'rel': name, 'sha256': digest, 'group': 'code_dir'})
    files.append({'path': cand['c_dir'] + '/' + CROSS_STAGE_NAME, 'rel': CROSS_STAGE_NAME, 'sha256': cand['cross_stage_ledger_sha256'], 'group': 'c_dir'})
    return {'tool_version': TOOL_VERSION,
            'candidate': {'label': '候选值，未部署', 'sha256': cand_sha, 'base_sha256': base_sha, 'structural_difference': ['$.acceptance[1]'], 'acceptance_1': a1},
            'batch': {'batch_id': a1['batch_id'], 'token': a1['token'], 'output_root': a1['output_root'], 'close_receipt': a1['close_receipt'],
                      'expected_tree_state_sha256': a1['expected_tree_state_sha256'],
                      'task_id': next(e['task_id'] for e in cand['sequence'] if e['batch_id'] == a1['batch_id'])},
            'base_config': {'path': cand['control_dir'] + '/' + scan_payload['config_name'], 'sha256': base_sha,
                            'acceptance_batch_ids': [a['batch_id'] for a in cand['acceptance'] if a != a1]},
            'checker_plan': {'name': CHECKER_NAME, 'sha256': CHECKER_SHA, 'target_sha256': H5_TARGET_SHA},
            'h5': {'name': H5_NAME, 'bytes': H5_BYTES}, 'provenance': {'name': PROVENANCE_NAME, 'bytes': PROVENANCE_BYTES},
            'bound_inputs': inputs, 'reference': extras['reference'],
            'project_root': cand['project_root'], 'control_dir': cand['control_dir'], 'code_dir': code, 'endpoint': cand['endpoint'],
            'code_files': files, 'isolation_root': scan_payload['isolation_root'], 'target_roots': scan_payload['target_roots'],
            'ledger_daemon_argv': scan_payload['ledger_daemon_argv'], 'watch_names': scan_payload['watch_names']}


def stdin_bytes(payload, script):
    """One assignment line, then the script: the stdin SHA binds the candidate-derived fields and the script together."""
    b64 = base64.b64encode(json.dumps(payload, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode('utf-8')).decode('ascii')
    return ("PAYLOAD_B64 = '%s'\n" % b64).encode('ascii') + script


def check_payload(payload, cand, script_src):
    """The fields embedded in stdin, item by item, against the candidate as read, and no identity written in the script itself."""
    a1 = cand['acceptance'][1]
    pairs = {'candidate.acceptance_1': (payload['candidate']['acceptance_1'], a1), 'batch.batch_id': (payload['batch']['batch_id'], a1['batch_id']),
             'batch.token': (payload['batch']['token'], a1['token']), 'batch.output_root': (payload['batch']['output_root'], a1['output_root']),
             'batch.close_receipt': (payload['batch']['close_receipt'], a1['close_receipt']),
             'batch.expected_tree_state_sha256': (payload['batch']['expected_tree_state_sha256'], a1['expected_tree_state_sha256']),
             'project_root': (payload['project_root'], cand['project_root']), 'control_dir': (payload['control_dir'], cand['control_dir']),
             'code_dir': (payload['code_dir'], cand['code_dir']), 'endpoint': (payload['endpoint'], cand['endpoint']),
             'reference.h5': ((payload['reference']['h5']['path'], payload['reference']['h5']['sha256']), (cand['signature_reference_batch6_sample']['h5']['path'], cand['signature_reference_batch6_sample']['h5']['sha256'])),
             'reference.file_list': ((payload['reference']['file_list']['path'], payload['reference']['file_list']['sha256']), (cand['signature_reference_batch6_sample']['file_list']['path'], cand['signature_reference_batch6_sample']['file_list']['sha256']))}
    problems = [k for k, (a, b) in pairs.items() if a != b]
    hard = [{'pattern': rx.pattern, 'matches': rx.findall(script_src)[:5]} for rx in IDENTITY_IN_SCRIPT if rx.search(script_src)]
    if hard:
        problems.append('identity written in the remote script itself: %s' % hard)
    return {'fields_checked': sorted(pairs), 'problems': problems}


def calls(src, name):
    """(line, text) of every call `name(...)` in src, with balanced parentheses."""
    out = []
    for m in re.finditer(r'(?<![\w.])' + re.escape(name) + r'\(', src):
        depth, i = 0, m.end() - 1
        while i < len(src):
            depth += {'(': 1, ')': -1}.get(src[i], 0)
            if depth == 0:
                break
            i += 1
        out.append((src.count('\n', 0, m.start()) + 1, src[m.start():i + 1]))
    return out


def token_scan(src):
    hits = []
    for tok in FORBIDDEN_TOKENS:
        for n, line in enumerate(src.splitlines(), 1):
            if tok in line:
                hits.append({'token': tok, 'line': n, 'text': line.strip()})
    counts = {t: src.count(t) for t in EXACTLY_ONCE}
    bad_counts = {t: c for t, c in counts.items() if c != 1}
    opens = [{'line': n, 'call': text, 'modes': re.findall(r"'([rwaxbt+]{1,3})'", text)} for n, text in calls(src, 'open')]
    bad_opens = [o for o in opens if o['modes'] != ['rb']]
    send = [{'line': n, 'call': text} for n, text in calls(src, 's.sendall')]
    request_ok = "STATUS_REQUEST = b'{\"op\": \"status\"}\\n'" in src and all(c['call'] == 's.sendall(STATUS_REQUEST)' for c in send)
    selects = re.findall(r'"SELECT [^"]*"(?:\s*"[^"]*")?', src)
    non_ascii = [n for n, line in enumerate(src.splitlines(), 1) if not line.isascii()]  # stdin is decoded on the server whatever its locale
    problems = ([('forbidden token', h) for h in hits] + [('count != 1', bad_counts)] * bool(bad_counts) + [('non-ASCII lines', non_ascii)] * bool(non_ascii)
                + [('open mode', o) for o in bad_opens] + [('socket send', send)] * (not request_ok or len(send) != 1)
                + [('sql', selects)] * (len(selects) != 3))
    return {'forbidden_hits': hits, 'exactly_once_counts': counts, 'opens': opens, 'socket_sends': send, 'status_request_ok': request_ok,
            'sql_statements': selects, 'problems': [repr(p) for p in problems]}


def compile_check(src):
    compile('PAYLOAD_B64 = ""\n' + src, 'remote_g2_preflight', 'exec', dont_inherit=True)  # in memory: no .pyc anywhere
    return 'ok'


def local_scan():
    script = SCAN_PS.replace('RUNNER_PID', str(os.getpid()))
    enc = base64.b64encode(script.encode('utf-16-le')).decode('ascii')
    cp = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-EncodedCommand', enc], capture_output=True, timeout=300)
    text = cp.stdout.decode('utf-8', 'replace').strip()
    scan = json.loads(text[text.find('{'):]) if '{' in text else {'unparsed_stdout': text}
    scan['powershell_returncode'] = cp.returncode
    scan['powershell_stderr'] = cp.stderr.decode('utf-8', 'replace')[-4000:]
    return scan


def as_list(v):
    return [] if v is None else v if isinstance(v, list) else [v]


def block_checks(scan, which_ssh):
    vpn = [v for v in as_list(scan.get('vpn')) + as_list(scan.get('vpn_all_user')) if v.get('Name') == VPN_NAME]
    vpn_ok = any(v.get('ConnectionStatus') == 'Connected' for v in vpn)
    route_ok = any(r.get('InterfaceAlias') == VPN_NAME for r in as_list(scan.get('find_route')))
    clients = [p for p in as_list(scan.get('exact_name')) if str(p.get('Name', '')).lower().rsplit('.', 1)[0] in BLOCK_NAMES]
    to_server = [p for p in as_list(scan.get('pattern_match'))
                 if SERVER in str(p.get('CommandLine') or '') or 'thsxw@' in str(p.get('CommandLine') or '')]
    tcp = as_list(scan.get('tcp_to_server'))
    ssh_ok = bool(which_ssh) and which_ssh.lower() == SSH_EXE.lower()
    problems = []
    if not vpn_ok:
        problems.append('VPN %s not Connected' % VPN_NAME)
    if not route_ok:
        problems.append('route to %s not via %s' % (SERVER, VPN_NAME))
    if clients:
        problems.append('ssh-family client processes: %s' % [(p.get('ProcessId'), p.get('Name')) for p in clients])
    if to_server:
        problems.append('processes naming the server: %s' % [(p.get('ProcessId'), p.get('Name')) for p in to_server])
    if tcp:
        problems.append('TCP connections to %s: %s' % (SERVER, tcp))
    if not ssh_ok:
        problems.append('ssh resolves to %r, not %s' % (which_ssh, SSH_EXE))
    return {'vpn_entries': vpn, 'vpn_connected': vpn_ok, 'route_via_vpn': route_ok, 'ssh_clients': clients,
            'processes_naming_server': to_server, 'tcp_to_server': tcp, 'ssh_resolves_to': which_ssh,
            'ssh_is_windows_openssh': ssh_ok, 'problems': problems}


def summarize_scan(scan):
    keep = ('ProcessId', 'ParentProcessId', 'Name', 'Created')
    return {'window': [scan.get('started'), scan.get('ended')], 'process_total': scan.get('process_total'),
            'exact_name': [{k: p.get(k) for k in keep} for p in as_list(scan.get('exact_name'))],
            'pattern_match': [{**{k: p.get(k) for k in keep}, 'CommandLine': (p.get('CommandLine') or '')[:300]}
                              for p in as_list(scan.get('pattern_match'))],
            'python': [{k: p.get(k) for k in keep} for p in as_list(scan.get('python'))],
            'vpn': as_list(scan.get('vpn')), 'vpn_all_user': as_list(scan.get('vpn_all_user')),
            'routes': as_list(scan.get('routes')), 'find_route': as_list(scan.get('find_route')),
            'tcp_to_server': as_list(scan.get('tcp_to_server')), 'ssh_in_powershell': scan.get('ssh_in_powershell')}


def jsonl_rows(raw):
    rows, bad = [], 0
    for line in raw.decode('utf-8', 'replace').splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            bad += 1
    return rows, bad


# ---------------------------------------------------------------- the judgement (local, over the rows that came back)

def load_shared_budget(path=None):
    p = path or (T5 / SHARED_BUDGET_REL)
    spec = importlib.util.spec_from_file_location('shared_budget_bound', str(p))
    mod = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(mod)
    return mod


def is_count(n):
    return type(n) is int and n >= 0


def four_gates(status, free, configured, fresh, SB):
    """shared_budget.evaluate (SB L12-37) with the inputs of serial_driver.py L841-846 and remote_c2r_v4_1.py L180-187; next = future = 0.
    unwritten = status in-flight (the ACTIVE / HELD unwritten bytes) + external; external = max(configured, fresh), where fresh is
    the full ACTIVE / HELD reservation of the isolation ledgers.  Stage reserved is the full reservation of the ledger's ACTIVE / HELD
    rows; CLOSED_RESIDUAL sits in committed.  What cannot be computed is None, not a pass; no input is ever substituted."""
    missing = []
    stages = status.get('stages') if status else None
    rows = status.get('active_held_rows') if status else None
    if not status or status.get('complete') is not True:
        missing.append('ledger status not complete')
    if not is_count(free):
        missing.append('free bytes')
    if not is_count(configured):
        missing.append('configured external_inflight_bytes (server config not read as bound)')
    if not is_count(fresh):
        missing.append('isolation ledger reading not complete')
    inflight = status.get('inflight_unwritten_bytes') if status else None
    if not is_count(inflight):
        missing.append('status in-flight')
    stages_ok = isinstance(stages, dict) and bool(stages) and 'autobot_h5' in stages and isinstance(rows, list) and status.get('complete') is True and all(
        isinstance(v, dict) and all(is_count(v.get(k)) for k in ('cap_bytes', 'fixed_overhead_bytes', 'committed_bytes', 'reserved_bytes')) for v in stages.values()) and all(
        isinstance(r, dict) and isinstance(r.get('stage'), str) and r.get('state') in ('ACTIVE', 'HELD') and is_count(r.get('reserved_bytes')) and is_count(r.get('actual_written_bytes')) for r in rows)
    if not stages_ok:
        missing.append('stage summaries or ACTIVE / HELD rows')
    floor_ok = bool(status) and status.get('reserve_free_bytes') == SB.FLOOR
    if status and not floor_ok:
        missing.append('status reserve_free_bytes %r differs from FLOOR %r' % (status.get('reserve_free_bytes'), SB.FLOOR))
    consistency = {}
    if stages_ok:
        for s, v in stages.items():
            total = sum(r.get('reserved_bytes', 0) for r in rows if r.get('stage') == s)
            consistency[s] = {'status_reserved': v['reserved_bytes'], 'sum_of_rows': total, 'equal': total == v['reserved_bytes']}
        unw = sum(max(r.get('reserved_bytes', 0) - r.get('actual_written_bytes', 0), 0) for r in rows)
        consistency['in_flight'] = {'status': inflight, 'sum_of_rows': unw, 'equal': unw == inflight}
        if not all(c['equal'] for c in consistency.values()):
            stages_ok = False
            missing.append('status summaries differ from the ACTIVE / HELD rows')
    disk_known = is_count(free) and is_count(configured) and is_count(fresh) and is_count(inflight) and floor_ok
    external = max(configured, fresh) if is_count(configured) and is_count(fresh) else None
    out = {'next': dict(NEXT_FUTURE), 'future': dict(NEXT_FUTURE),
           'next_future_scope': 'this evaluation only: the residual acceptance adds no product reservation, this task has no later product write duty, the C-2R list has no batch after 0001; '
                                'not a statement that the control dir takes no writes, nor that no other approved unreserved write exists',
           'inputs': {'free_bytes': free, 'status_inflight_unwritten_bytes': inflight, 'external_configured': configured,
                      'external_isolation_active_held_reserved': fresh, 'external_used': external, 'external_rule': 'max(configured, fresh)',
                      'floor': SB.FLOOR, 'status_reserve_free_bytes': status.get('reserve_free_bytes') if status else None},
           'terms': 'disk gates subtract in-flight unwritten bytes (+ external); stage gates add the full reservation of ACTIVE / HELD; CLOSED_RESIDUAL is in committed; none counted twice',
           'status_consistency': consistency, 'missing_inputs': missing, 'evaluate_full': None}
    gates = {'realtime': None, 'completion': None, 'stage_next': None, 'stage_completion': None}
    per_stage = None
    try:
        budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in stages.items()} if stages_ok else {}
        artifacts = [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in stages.items()] if stages_ok else []
        reservations = [r for r in rows if r['state'] in ('ACTIVE', 'HELD')] if stages_ok else []
        if disk_known and stages_ok:
            r = SB.evaluate({'unwritten': inflight + external, 'artifacts': artifacts, 'reservations': reservations},
                            {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}, free, dict(NEXT_FUTURE), dict(NEXT_FUTURE))
            out['evaluate_full'] = r
            gates.update(realtime=r['gates']['realtime'], completion=r['gates']['completion'])
            per_stage = r['stages']
        elif disk_known:  # only the two disk gates are computable: evaluate with no stage, its stage part unused
            r = SB.evaluate({'unwritten': inflight + external, 'artifacts': [], 'reservations': []},
                            {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': {}}, free, {}, {})
            gates.update(realtime=r['gates']['realtime'], completion=r['gates']['completion'])
        elif stages_ok and floor_ok:  # only the stage gates are computable: its disk part unused
            r = SB.evaluate({'unwritten': 0, 'artifacts': artifacts, 'reservations': reservations},
                            {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}, 0, dict(NEXT_FUTURE), dict(NEXT_FUTURE))
            per_stage = r['stages']
    except SB.BudgetRejected as exc:
        out['evaluate_rejected'] = repr(exc)
        gates = {k: None for k in gates}
        per_stage = None
    if per_stage is not None:
        gates['stage_next'] = all(s['next_pass'] for s in per_stage.values())
        gates['stage_completion'] = all(s['completion_pass'] for s in per_stage.values())
        out['stages'] = per_stage
    out['gates'] = gates
    values = list(gates.values())
    out['passed'] = False if any(v is False for v in values) else None if any(v is None for v in values) else True
    return out


def find_rows(rows, section, item=None):
    return [r for r in rows if r.get('section') == section and (item is None or r.get('item') == item)]


def one(rows, section, item=None):
    found = find_rows(rows, section, item)
    return found[-1] if found else {}


def judge(rows, payload, SB):
    """Every criterion True / False / None; None = could not be determined from this observation, never a pass."""
    crit = []

    def c(name, ok, **detail):
        crit.append({'criterion': name, 'ok': ok, **detail})

    def equal(a, b, known=True):
        return None if not known else a == b

    batch, out = payload['batch'], payload['batch']['output_root']
    token, tree_want = batch['token'], batch['expected_tree_state_sha256']
    c('nvidia_smi_first', None if not rows else rows[0].get('section') == 'nvidia_smi', first=rows[0].get('section') if rows else None)
    ident = one(rows, 'identity_time', 'identity')
    c('account_and_host', equal((ident.get('user'), ident.get('hostname')), (ACCOUNT, HOSTNAME), bool(ident) and 'error' not in ident), user=ident.get('user'), host=ident.get('hostname'))
    c('payload_identity', one(rows, 'binding').get('identity_ok'), problems=one(rows, 'binding').get('problems'))
    done = one(rows, 'done')
    c('done_row_last', None if not rows else rows[-1].get('section') == 'done')

    cfg = one(rows, 'base_config', 'server_config')
    bound = cfg.get('equal_to_bound')
    c('server_config_sha_equals_base', bound, sha256=cfg.get('sha256_whole_file'), state=cfg.get('state'), error=cfg.get('error'))
    c('server_config_acceptance_only_0008', equal(cfg.get('acceptance_batch_ids'), payload['base_config']['acceptance_batch_ids'], bound is True), got=cfg.get('acceptance_batch_ids'))

    rc = one(rows, 'history_files', 'BATCH_RECEIPT.json')
    close = rc.get('close_held') or {}
    c('receipt_sha', rc.get('equal_to_bound'), sha256=rc.get('sha256_whole_file'), state=rc.get('state'))
    known_close = rc.get('equal_to_bound') is True
    c('receipt_close_held_of_this_token', None if not known_close else (close.get('token') == token and close.get('state') == 'CLOSED_RESIDUAL'
                                                                         and close.get('files_modified_or_deleted') is False
                                                                         and (close.get('worker_exit_proof') or {}).get('mode') == 'PID_START_IDENTITY_EXITED'
                                                                         and (close.get('residual') or {}).get('tree_state_sha256') == tree_want),
      note='serial_driver.py L1503-1508, L1524; the receipt value is a historical record')
    ck = one(rows, 'history_files', payload['checker_plan']['name'])
    c('checker_plan_sha', ck.get('equal_to_bound'), sha256=ck.get('sha256_whole_file'), state=ck.get('state'))
    c('checker_plan_target_equals_bound', ck.get('target_equal') if ck.get('equal_to_bound') is True else None, target=ck.get('target_artifact'))

    residual = close.get('residual') or {}
    trees = {}
    for label in ('tree_before', 'tree_after'):
        t = one(rows, label, 'tree_state')
        trees[label] = t
        complete = t.get('complete') is True and t.get('tree') is not None
        c(label + '_complete_and_equal', None if not complete else t['tree_state_sha256'] == tree_want,
          sha256=t.get('tree_state_sha256'), state=t.get('state'), cap_hit=t.get('cap_hit'), reason=t.get('reason') or t.get('error'))
        c(label + '_five_keys_equal_receipt_residual', None if not (complete and known_close and residual) else
          t['tree'] == {k: residual.get(k) for k in t['tree']}, tree=t.get('tree'), note='serial_driver.py L1509')
    t0 = trees['tree_before']
    t_rows = t0.get('rows') if t0.get('complete') is True and not t0.get('rows_cap_hit') else None
    if t_rows is None:
        c('product_listing', None, note='tree rows not complete')
    else:
        files = [r for r in t_rows if r[1] == 'f']
        odd = [r[0] for r in t_rows if r[1] not in ('f', 'd')]
        bad = [r[0] for r in files if PRODUCT_FORBIDDEN.match(r[0])]
        c('product_listing', len(files) == PRODUCT_FILES and not odd and not bad, files=[r[0] for r in files], other_kinds=odd, forbidden_names=bad,
          note='no symlink: tree_state refuses any; plan v3 section 3.2')
        c('h5_size_in_tree_equals_bound', next((r[2] for r in files if r[0] == payload['h5']['name']), None) == payload['h5']['bytes'])

    h5 = one(rows, 'h5_long_read', payload['h5']['name'])
    cmp_row = one(rows, 'h5_long_read', 'comparison')
    h5_stop = h5.get('sha_state') == 'read_failed' or h5.get('incomplete_reason') == 'size_differs_from_bound_before_read'  # plan v3 section 3.2: not verified, stop
    c('h5_full_sha_complete', True if h5.get('complete') is True else False if h5_stop else None,
      sha_state=h5.get('sha_state'), reason=h5.get('incomplete_reason'), bytes_read=h5.get('bytes_read'), bound_bytes=payload['h5']['bytes'])
    c('h5_full_sha_equals_target', None if h5.get('sha256') is None else h5['sha256'] == payload['checker_plan']['target_sha256'] and cmp_row.get('equal') is True,
      sha256=h5.get('sha256'), evidence_level='equal means the bytes are those the writer hashed then; not an independent content acceptance')
    c('h5_bytes_read_equal_limit', None if h5.get('sha256') is None else h5.get('bytes_read') == payload['h5']['bytes'], bytes_read=h5.get('bytes_read'))

    scan = one(rows, 'process_scan', 'scan')
    known_scan = bool(scan) and 'error' not in scan
    drv = scan.get('driver_rule_references')
    cov = scan.get('coverage') or {}
    if not known_scan:
        c('process_reference_driver_rule', None, error=scan.get('error'))
    elif drv:
        c('process_reference_driver_rule', False, references=drv)
    else:
        c('process_reference_driver_rule', True if cov.get('complete_in_scope') is True and scan.get('complete') is True else None, gaps=cov.get('gaps'),
          out_of_scope=cov.get('out_of_scope_other_accounts'), note='no hit among what this account could read; any gap keeps this unknown')
    c('process_scan_reviewed_rules', scan.get('ok') if known_scan else None, stop_reasons=scan.get('stop_reasons'), companion=[(r.get('pid'), r.get('exempt')) for r in scan.get('user_manager_companion') or []])
    c('no_h5_scope_process', None if not known_scan else not scan.get('h5_scope_processes'), rows=scan.get('h5_scope_processes'))

    status = one(rows, 'ledger_status', 'status')
    row_state = status.get('token_row_state')
    row = (status.get('token_rows') or [None])[0] if row_state == 'present' and len(status.get('token_rows') or []) == 1 else None
    if row is None:
        c('ledger_row', None if row_state != 'confirmed_absent' else False, state=row_state, error=status.get('error'), reason=one(rows, 'ledger_status').get('reason'))
    else:
        want_actual = close.get('committed_residual_bytes')
        ok = (row.get('state') == 'CLOSED_RESIDUAL' and row.get('output_root') == out and row.get('task_id') == batch['task_id'])
        c('ledger_row', None if want_actual is None else ok and row.get('actual_written_bytes') == want_actual, row=row, note='serial_driver.py L1518-1523')

    free_row = one(rows, 'free_bytes', 'statvfs')
    iso = one(rows, 'isolation_ledgers', 'summary')
    fresh = iso.get('fresh_active_held_reserved_total') if iso.get('complete') is True else None
    c('isolation_ledgers_all_read', True if iso.get('read_complete') is True else None, files=iso.get('files'), opened=iso.get('opened'), problems=iso.get('problem_files'), reason=iso.get('reason'))
    c('isolation_read_view_confirmed', True if iso.get('complete') is True else None, unconfirmed=iso.get('view_unconfirmed_files'), count=iso.get('view_unconfirmed_count'), sqlite_version=iso.get('sqlite_version'),
      note='a non-empty -wal or -journal is not a failure; the view read may lack what it holds, so the affected gates stay unknown; the configured value in the max is not proof that nothing is missed')
    gates = four_gates(status if status.get('ok') is True else None, free_row.get('free_bytes'), cfg.get('external_inflight_bytes') if bound is True else None, fresh, SB)
    for name in ('realtime', 'completion', 'stage_next', 'stage_completion'):
        c('gate_' + name, gates['gates'][name])
    c('four_gates_passed', gates['passed'], missing=gates['missing_inputs'])

    acc = {r.get('role'): r for r in find_rows(rows, 'acceptance_dirs')}
    def acc_state(role):
        return (acc.get(role) or {}).get('state')
    def present_as(role, kind):
        st = acc_state(role)
        return True if st == 'present' and acc[role].get('kind') == kind else False if st in ('present', 'confirmed_absent') else None
    def absent(role):
        st = acc_state(role)
        return True if st == 'confirmed_absent' else False if st == 'present' else None
    c('acceptance_control_root_present', present_as('control_root', 'dir'), state=acc_state('control_root'))
    c('acceptance_root_present', present_as('acceptance_root', 'dir'), state=acc_state('acceptance_root'), note='an earlier batch made it; says nothing about this batch')
    c('acceptance_token_dir_absent', absent('token_dir'), state=acc_state('token_dir'))
    c('acceptance_record_absent', absent('acceptance_record'), state=acc_state('acceptance_record'))

    named = find_rows(rows, 'code_files', 'named_sha')
    wrong = [r.get('rel') for r in named if r.get('sha256') is not None and r.get('sha256') != r.get('bound_sha256')]
    unread = [r.get('rel') for r in named if r.get('sha256') is None]
    want = len(payload['code_files'])
    c('code_sha_equal', False if wrong else None if unread or len(named) != want else True, wrong=wrong, unread=unread, count=len(named), want=want)
    code_rows = [r for r in named if r.get('group') == 'code_dir']
    bad_mode = [r.get('rel') for r in code_rows if r.get('mode') is not None and r.get('mode') != '0o100444']
    c('code_mode_0444', False if bad_mode else None if any(r.get('mode') is None for r in code_rows) or not code_rows else True, wrong=bad_mode)
    lst = one(rows, 'code_files', 'code_dir_listing').get('listing')
    want_names = sorted(os.path.split(r['rel'])[1] for r in payload['code_files'] if r['group'] == 'code_dir' and '/' not in r['rel'])
    want_ruling = sorted(os.path.split(r['rel'])[1] for r in payload['code_files'] if r['group'] == 'code_dir' and r['rel'].startswith('ruling/'))
    if not lst:
        c('code_dir_exact_names', None)
    else:
        c('code_dir_exact_names', lst['.']['names'] == sorted(want_names + ['ruling']) and lst['ruling']['names'] == want_ruling and not lst['.']['cap_hit'], top=lst['.']['names'], ruling=lst['ruling']['names'])
    for group, name in (('identities', 'identities_sha_equal'), ('batch_input', 'batch_inputs_sha_equal'), ('acceptance_existing', 'existing_acceptance_record_sha_equal')):
        grp = [r for r in find_rows(rows, 'bound_inputs', 'named_sha') if r.get('group') == group]
        bad = [r.get('rel') for r in grp if (r.get('sha256') is not None and r.get('sha256') != r.get('bound_sha256')) or r.get('state') == 'confirmed_absent']
        none = [r.get('rel') for r in grp if r.get('sha256') is None and r.get('state') != 'confirmed_absent']
        want_n = sum(1 for f in payload['bound_inputs'] if f['group'] == group)
        c(name, False if bad else None if none or len(grp) != want_n else True, wrong=bad, unread=none, count=len(grp), want=want_n)
    for key in ('file_list', 'h5'):
        rr = one(rows, 'reference_read', key)
        stop = rr.get('sha_state') == 'read_failed' or rr.get('incomplete_reason') == 'size_differs_from_bound_before_read'
        c('reference_%s_sha_equal' % key, False if stop else None if rr.get('sha256') is None else rr['sha256'] == payload['reference'][key]['sha256'] and rr.get('bytes_read') == payload['reference'][key]['bytes'],
          sha256=rr.get('sha256'), bytes_read=rr.get('bytes_read'), bound_bytes=payload['reference'][key]['bytes'], reason=rr.get('incomplete_reason'), scope='named exception: bytes hashed only')
    if t_rows is None:
        c('provenance_size_equals_registered', None)
    else:
        size = next((r[2] for r in t_rows if r[0] == payload['provenance']['name']), None)
        c('provenance_size_equals_registered', size == payload['provenance']['bytes'], size=size, registered=payload['provenance']['bytes'], note='stat only; the file is not opened')
    c('load_config_candidate', 'not_executed', note='G1 not done: not executed, recorded as such; not counted as a pass or a stop')

    judged = [x for x in crit if x['ok'] != 'not_executed']
    false, unknown = [x['criterion'] for x in judged if x['ok'] is False], [x['criterion'] for x in judged if x['ok'] is None]
    overall = 'STOP' if false else 'UNKNOWN_PRESENT' if unknown else 'ALL_CRITERIA_TRUE'
    return {'overall': overall, 'false': false, 'unknown': unknown, 'criteria': crit, 'four_gates': gates,
            'candidate_label': '候选值，未部署', 'scope': 'readings of this one observation; not a statement about any later time, not an acceptance, not a content check',
            'done_row': {k: done.get(k) for k in ('sections', 'item_errors')}}


def run(argv, ev_root=None, ssh=None, scanner=None, which=None, root=T5, bindings=BINDINGS, expected_sha=None, base_sha=BASE_SHA, cand_sha=CANDIDATE_SHA, cand_override=None):
    """Steps 1-6; returns the process exit code.  ssh / scanner / which / roots / candidate bytes are injectable for the local tests."""
    if len(argv) < 2 or argv[1] != APPROVAL_LINE:
        print('refused: argv[1] must be exactly %r' % APPROVAL_LINE)
        return 2
    confirmed, ssh_timeout = None, SSH_TIMEOUT_S
    if argv[2:3] == ['--confirmed'] and len(argv) == 4 and argv[3].strip():
        confirmed = argv[3]
    elif len(argv) != 2:
        print('usage: run_g2_preflight_fix1.py "%s" [--confirmed "<confirmation>"]' % APPROVAL_LINE)
        return 2
    ev = Path(ev_root) if ev_root else HERE / 'evidence'
    g2 = ev / 'g2'
    # 1
    existing = sorted(p.name for p in g2.glob('attempt_*')) if g2.is_dir() else []
    if existing:
        print('refused (step 1): evidence/g2 already holds %s; nothing is inferred or cleaned' % existing)
        return 4
    # 2
    b = check_bindings(root, bindings)
    script = REMOTE_SCRIPT.read_bytes()
    src = script.decode('utf-8')
    scan_tokens = token_scan(src)
    try:
        compiled = compile_check(src)
    except SyntaxError as exc:
        compiled = 'failed: %s' % exc
    problems2 = list(b['problems'])
    step2 = {'bindings': b, 'token_scan': scan_tokens, 'compile': compiled}
    stdin_data, stdin_sha, payload = None, None, None
    try:
        base_raw = (root / BASE_REL).read_bytes()
        cand_raw = cand_override if cand_override is not None else (root / CANDIDATE_REL).read_bytes()
        cand_check, cand = check_candidate(base_raw, cand_raw, base_sha, cand_sha)
        hist = check_history((root / CL90_STDOUT_REL).read_bytes())
        step2.update(candidate_check=cand_check, history_check=hist)
        problems2 += cand_check['problems'] + hist['problems']
        scan_payload = json.loads((root / SCAN_PAYLOAD_REL).read_bytes().decode('utf-8'))
        payload = build_payload(cand, scan_payload, sha(cand_raw), sha(base_raw), gather_extras(cand, root))
        pay_check = check_payload(payload, cand, src)
        step2['payload_check'] = pay_check
        problems2 += pay_check['problems']
        stdin_data = stdin_bytes(payload, script)
        stdin_sha = sha(stdin_data)
    except (OSError, ValueError, KeyError, StopIteration, IndexError, TypeError, AttributeError) as exc:
        problems2.append('candidate, history or payload could not be prepared: %r' % exc)
    want = expected_sha or EXPECTED_STDIN_SHA
    step2.update(stdin_sha256=stdin_sha, expected_stdin_sha256=want, stdin_sha_equal=stdin_sha == want, remote_script_sha256=sha(script))
    print('stdin SHA-256 (payload line + remote script): %s' % stdin_sha)
    problems2 += scan_tokens['problems'] + ([] if compiled == 'ok' else [compiled])
    if stdin_sha != want:
        problems2.append('stdin SHA %s differs from the reviewed %s' % (stdin_sha, want))
    if problems2:
        print('refused (step 2): %s' % json.dumps(problems2, ensure_ascii=False))
        return 3
    print('step 2 ok: %d bindings equal, candidate differs from the base only at $.acceptance[1], history evidence equal, token scan clean, compiled in memory' % len(b['files']))
    # 3
    t_scan = now_pair()
    scan = (scanner or local_scan)()
    which_ssh = (which or shutil.which)('ssh')
    blocks = block_checks(scan, which_ssh)
    (ev / 'local_scan').mkdir(parents=True, exist_ok=True)
    tag = t_scan[0].replace(':', '').replace('-', '').replace('+0000', 'Z')[:22]
    dump(ev / 'local_scan' / ('scan_%s.json' % tag), {'local_clock': t_scan, 'phase': 'confirmed' if confirmed else 'listing',
                                                      'scan': scan, 'which_ssh': which_ssh, 'block_checks': blocks})
    print(json.dumps({'connection_listing': summarize_scan(scan), 'block_checks': blocks}, indent=1, ensure_ascii=False, default=str))
    if confirmed is None:
        print('stopped (step 3): waiting for the G2 approval; no attempt dir was created')
        return 5
    if blocks['problems']:
        print('stopped (step 3): confirmation given but the listing shows %s; no attempt dir was created' % json.dumps(blocks['problems'], ensure_ascii=False))
        return 5
    # 4
    g2.mkdir(parents=True, exist_ok=True)
    adir = g2 / 'attempt_01'
    adir.mkdir()
    start = now_pair()
    old_before = sha(snapshot_old_evidence.manifest())
    remote_cmd = cand['python'] + ' -B -I -S -'
    (adir / 'stdin.sha256').write_bytes((stdin_sha + '\n').encode('ascii'))
    dump(adir / 'PAYLOAD.json', {'tool_version': TOOL_VERSION, 'approval_line': argv[1], 'argv': argv, 'confirmation_verbatim': confirmed, 'attempt': 1,
                                 'stdin_sha256': stdin_sha, 'remote_script_sha256': sha(script), 'runner_sha256': sha(Path(__file__).read_bytes()),
                                 'payload_fields': payload, 'step2': step2, 'local_scan_clock': t_scan, 'local_scan_summary': summarize_scan(scan), 'block_checks': blocks,
                                 'ssh_argv': SSH + [remote_cmd], 'timeout_s': ssh_timeout, 'old_evidence_manifest_sha256_before': old_before,
                                 'local_clock_utc_start': start[0], 'local_clock_local_start': start[1]})
    # 5
    try:
        cp = (ssh or subprocess.run)(SSH + [remote_cmd], input=stdin_data, capture_output=True, timeout=ssh_timeout)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = now_pair()
    (adir / 'stdout.jsonl').write_bytes(out)
    (adir / 'stderr.txt').write_bytes(err)
    result = {'attempt': 1, 'approval_line': argv[1], 'tool_version': TOOL_VERSION, 'local_clock_utc_start': start[0], 'local_clock_utc_end': end[0],
              'local_clock_local_start': start[1], 'local_clock_local_end': end[1], 'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': stdin_sha, 'timeout_s': ssh_timeout}
    dump(adir / 'attempt.json', result)
    rows, bad = jsonl_rows(out)
    order = []
    for r in rows:
        if r.get('section') not in order:
            order.append(r.get('section'))
    done = next((r for r in rows if r.get('section') == 'done'), None)
    old_after = sha(snapshot_old_evidence.manifest())
    result.update(rows=len(rows), unparsable_lines=bad, sections_in_order=order, done=done, last_row_is_done=bool(rows) and rows[-1].get('section') == 'done',
                  old_evidence_manifest_sha256_before=old_before, old_evidence_manifest_sha256_after=old_after, old_evidence_unchanged=old_before == old_after)
    if rc == 255 and not out:
        result['note_255'] = 'exit 255 with no output: whether the remote ran is unknown; not taken as "never connected"'
    result['remote_completion_unknown'] = rc is None or rc == 255 or done is None or not result['last_row_is_done']
    if result['remote_completion_unknown']:
        result['remote_completion_note'] = 'the local ssh ending does not prove the remote Python ended; no remote kill, no cleanup, no reconnect'
    dump(adir / 'SSH_EXIT.json', result)
    # 6
    verdict = judge(rows, payload, load_shared_budget(root / SHARED_BUDGET_REL))
    dump(adir / 'G2_JUDGEMENT.json', verdict)
    print(json.dumps({k: result[k] for k in ('exit_code', 'note', 'stdout_bytes', 'stderr_bytes', 'rows', 'unparsable_lines', 'sections_in_order', 'last_row_is_done', 'old_evidence_unchanged', 'remote_completion_unknown')}, ensure_ascii=False))
    print(json.dumps({'overall': verdict['overall'], 'false': verdict['false'], 'unknown': verdict['unknown']}, ensure_ascii=False))
    if rc != 0 or done is None:
        print('stop: exit code %r, done row %s -- report and stop; no retry, the attempt dir stays' % (rc, 'present' if done else 'missing'))
        return 1
    if verdict['overall'] != 'ALL_CRITERIA_TRUE':
        print('stop: %s -- report and stop; no retry, nothing else runs' % verdict['overall'])
        return 6
    return 0


if __name__ == '__main__':
    raise SystemExit(run(sys.argv))
