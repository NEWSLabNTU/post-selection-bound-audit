"""CL v0.90 local runner, P1 second fix version: the one read-only SSH of the train-s02-batch-0001 check (fix2 note
2dc70fd2..., fix note bcac418d..., approval note bde2403f..., prompt fa3c3979...; earlier in this list wins).  The notes cover
local work only: this runner is not to be called with --confirmed until the user has reviewed the new SHA and given the P2
approval line and the pre-SSH confirmation.  Derived from run_c2r_0001_readonly_fix1.py (24e17868...), which is kept as it was.

argv: run_c2r_0001_readonly_fix2.py "<approval line>" [--confirmed "<the user's confirmation, verbatim>"]
Fixed order:
  1. evidence/check/ must hold no attempt_* entry; otherwise print it and exit 4 (nothing inferred, nothing cleaned);
  2. full-SHA checks of every binding (no prefix comparison), identity constants against poll_011, forbidden-token and
     stale-identifier scan and py_compile of the remote script, stdin SHA (= remote script SHA, must equal
     EXPECTED_STDIN_SHA, the SHA the read list binds); any failure exits 3;
  3. read-only local listing of the connection-related processes, VPN entries, routes and TCP connections (no packet
     sent, no process touched), saved under evidence/local_scan/; without --confirmed stop here with exit 5 and no
     attempt dir; with --confirmed the same listing must also show the VPN connected, no ssh-family client and no
     connection to the server, and `ssh` must resolve to Windows OpenSSH -- otherwise exit 5, no attempt dir;
  4. create the one evidence/check/attempt_01/ with stdin.sha256 and PAYLOAD.json;
  5. one SSH (timeout 900 s); write stdout.jsonl, stderr.txt, attempt.json, SSH_EXIT.json.  No retry; an attempt once
     registered is never cleaned up, whatever its outcome.
SSH parameters and remote interpreter as cl87_c2_0003_readonly_check/run_forensics_0003.py."""
import base64
import datetime
import hashlib
import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(HERE))
import snapshot_old_evidence  # noqa: E402  (same folder; read-only manifest of the existing evidence dirs)

TOOL_VERSION = 'cl-v0.90-fix2'
APPROVAL_LINE = '批准 CL v0.90：0001 失败只读核查'
REMOTE_SCRIPT = HERE / 'remote_c2r_0001_readonly_fix2.py'
EXPECTED_STDIN_SHA = '607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b'  # READ_LIST_CL90_fix2.md
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
TIMEOUT = 900
SSH_EXE = r'C:\Windows\System32\OpenSSH\ssh.exe'
SERVER = '10.4.42.243'
VPN_NAME = 'NEWSLAB442'
POLL_011 = 'cl88_1_c2r_tools/evidence/polls/poll_011.json'
BINDINGS = (  # prompt section 1 (full SHAs), the prompt itself, the approval note and the two fix notes
    ('cl90_c2r_0001_readonly_check/APPROVAL_NOTE_CL_v0_90_P1_fix2.md', '2dc70fd2084b43b95b630e31f7ca7b56889ba3d89b50e9d50e73b494435c0c9c'),
    ('cl90_c2r_0001_readonly_check/APPROVAL_NOTE_CL_v0_90_P1_fix.md', 'bcac418db20cce4d756b74f508a0c8cc648611e915423b3f6be017eba5e529d8'),
    ('cl90_c2r_0001_readonly_check/PROMPT_CL_v0_90_c2r_0001_readonly_check.md', 'fa3c39798c123b17a69d5df8e8b82e033f825e9d568355cc7607e2193d9a537d'),
    ('cl90_c2r_0001_readonly_check/APPROVAL_NOTE_CL_v0_90_P1.md', 'bde2403f2366ee22f16e27d799e12a5d1b4a541a088136c3ec007ac704621d43'),
    ('cl88_1_c2r_tools/STAGE_C_RUN_REPORT.md', '307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e'),
    ('cl88_1_c2r_tools/STAGE_C_LAUNCH_REPORT.md', '7b76d182acc132ce0aa9edb509effc6be436f9cc1ca11407487397899c0006db'),
    ('cl88_1_c2r_tools/evidence/polls/poll_009.json', '35ce0ce1ebc4f5222a5918eb28560fbd718f6b363a950fc37ce66902292c4592'),
    ('cl88_1_c2r_tools/evidence/polls/poll_010.json', 'd3387998b3f24426d2f86056edd9a3608f1ac2626d653eb48258ecedf4f7dcc1'),
    (POLL_011, '1703613d4ed13810054c4efea9cd1bf8a6433bd975a58e0ad26661b35e1d7a7e'),
    ('cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json', '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'),
    ('cl87_c2_0003_readonly_check/CL87_REPORT.md', '235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d'),
    ('cl87_c2_0003_readonly_check/evidence/check/attempt_01/stdout.jsonl', '79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d'),
    ('cl87_c2_0003_readonly_check/P1_SOURCE_FINDINGS.md', '08a9d9b7198a8d18c4ac3fb16acdf2e9a50bdf82a287a7e5ed90359d2164d57d'),
    ('cl87_c2_0003_readonly_check/remote_forensics_0003.py', '0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5'),
    ('cl87_c2_0003_readonly_check/run_forensics_0003.py', 'e80c95b9ae7c9eec4abab7eebd142d1b94e90c5b3551e2b77197f106c9e4efea'),
    ('cl87_c2_0003_readonly_check/PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md', '63b8d8cea2669d7c77cc110280287f152f40489bb8ed83b710ad383a201eee11'),
    ('cl87_c2_0003_readonly_check/APPROVAL_NOTE_CL_v0_87.md', 'dea298ef0f439d7534380d91532512da6fc1da0bf6be6e1fa104dbbd1b7c50b4'),
    ('cl83_driver_v4_1/PAYLOAD_MANIFEST_v4_1_DRAFT.json', '4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79'),
    ('cl83_driver_v4_1/serial_driver.py', '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/d_parent.py', '1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/supervisor.py', '4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/run_full_autobot_h5.py', 'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/v4_rules.py', 'a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/verify_full_h5.py', 'a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/expected_set.py', '99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/ledger_client.py', 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/shared_budget.py', '69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/base_dataset_provenance.py', '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/dev_filter_confirm.py', 'c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0'),
)
CODE_DIRS = ('cl83_driver_v4_1/', 'cl76_supplement_6_7/')
MANIFEST_CODE_FILES = 11
FORBIDDEN_TOKENS = (
    "'w'", '"w"', "'wb'", '"wb"', "'a'", '"a"', "'ab'", '"ab"', "'x'", '"x"', "'xb'", '"xb"', "'r+'", "'rb+'", "'r+b'",
    "'w+'", "'a+'", "'+'", '"+"', 'os.remove', 'os.unlink', 'os.rename', 'os.replace', 'os.rmdir', 'os.removedirs',
    'os.mkdir', 'os.makedirs', 'os.chmod', 'os.lchmod', 'os.chown', 'os.lchown', 'os.utime', 'os.truncate',
    'os.ftruncate', 'os.symlink', 'os.link', 'os.mkfifo', 'os.mknod', 'os.write', 'os.open', 'os.kill', 'os.killpg',
    'os.system', 'os.popen', 'os.exec', 'os.spawn', 'os.fork', 'os.setuid', 'os.seteuid', 'os.setgid', 'os.chdir',
    'os.putenv', 'os.environ[', 'shutil', 'signal.', 'import signal', 'shell=True', 'sqlite3', 'subprocess.run',
    'subprocess.call', 'subprocess.check_call', 'subprocess.check_output', 'subprocess.getoutput',
    'subprocess.getstatusoutput', 'eval(', 'exec(', '__import__', 'pathlib', 'write_text', 'write_bytes', '.touch(',
    'tempfile', 'sendto', 'sendmsg', 'ctypes', 'fcntl', 'mmap', 'sudo', 'pkexec', '.terminate(', '.kill(',
    '.send_signal(', 'pickle', 'h5py', 'accept_residual', 'oomctl', "'unshare'", 'timedatectl', 'realpath', 'lexists',
    'os.listdir', 'os.walk', 'iter(lambda')
STALE_TOKENS = (  # identifiers of the CL v0.87 batch and run: none may survive in the derived remote script
    '22dd2d1e', 'run-1793324090858532204', 'train-s02-batch-0003-autobot', "train-s02-batch-0003'", 'train-s02-batch-0003/',
    'train-s02-batch-0002', '611e9a08aea748da82d08b5ffd6a941d', '5e3dbde305b14ebca3652c817aadcb1c',
    '973eb53b534e4845af2ae608751484f2', '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f',
    'driver-run-train-s02-batch-0002', 'serial_config_c2_v4_1.json', "'2026-10-30 10:", "'2026-10-30 11:", 'cl-v0.87',
    '0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5', 'attempt_', 'dev-v1-autobot-full')
EXACTLY_ONCE = ('subprocess.Popen(', 'socket.socket(', '.sendall(')
BLOCK_NAMES = ('ssh', 'plink', 'putty', 'kitty', 'scp', 'sftp', 'winscp', 'mobaxterm', 'xshell', 'xftp', 'termius',
               'tabby', 'mremoteng', 'securecrt')
SCAN_PS = r'''
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'SilentlyContinue'
$t0 = (Get-Date).ToString('o')
$all = @(Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, CommandLine, @{n='Created';e={ if ($_.CreationDate) { $_.CreationDate.ToString('o') } }})
$exactNames = @('ssh','ssh-agent','sshd','plink','putty','pageant','kitty','wsl','wslhost','bash','MobaXterm','Code','tmux','scp','sftp','WinSCP','Xshell','Xftp','Termius','Tabby','mRemoteNG','SecureCRT','mintty')
$exact = @($all | Where-Object { $exactNames -contains [IO.Path]::GetFileNameWithoutExtension([string]$_.Name) })
$pat = 'ssh|plink|putty|pageant|kitty|moba|xshell|xftp|winscp|termius|tabby|mremote|securecrt|wsl|tmux|remote-ssh|10\.4\.42\.243|thsxw|poll_c2|run_c2|remote_c2'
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
    man = json.loads((root / 'cl83_driver_v4_1/PAYLOAD_MANIFEST_v4_1_DRAFT.json').read_text(encoding='utf-8'))
    code = man['code_files']
    local = {r['path'].rsplit('/', 1)[1]: r['actual'] for r in rows if r['path'].endswith('.py') and r['path'].startswith(CODE_DIRS)}
    code_rows = [{'file': n, 'manifest': code[n], 'local': local.get(n), 'equal': local.get(n) == code[n]} for n in sorted(code)]
    problems = [r['path'] for r in rows if not r['equal']]
    if len(code) != MANIFEST_CODE_FILES or not all(r['equal'] for r in code_rows):
        problems.append('manifest code_files differ from the local copies')
    return {'files': rows, 'manifest_code_files': code_rows, 'problems': problems}


def remote_constant(src, name):
    m = re.search(r"^%s = '([^']*)'" % re.escape(name), src, re.M)
    return m.group(1) if m else None


def identity_check(src, poll_raw):
    """The batch identity of the remote script, item by item, against the raw lines of the bound poll_011."""
    result = json.loads(poll_raw.decode('utf-8'))['result']
    line = json.loads(result['new_lines'][-1])
    start = [json.loads(l) for l in result['driver_log']['non_heartbeat_tail']]
    shell = [r for r in start if r.get('event') == 'shell_start' and r.get('batch_id') == line['batch_id'] and r.get('role') == 'WRITE']
    ledger = [r for r in result['ledger']['run_tokens'] if r['token'] == line['token']]
    p = remote_constant(src, 'P')
    want = {'BATCH': line['batch_id'], 'RUN': line['run_tag'], 'TOKEN': line['token'], 'RECEIPT_SHA256': line['receipt_sha256'],
            'UNIT': shell[0]['unit'] if len(shell) == 1 else None, 'PLAN_SHA256': shell[0]['plan_sha256'] if len(shell) == 1 else None,
            'DRIVER_LOG': result['driver_log']['name'][:-len('.stdout.log')], 'PRODUCT': ledger[0]['output_root'].rsplit('/', 1)[1] if len(ledger) == 1 else None}
    rows = [{'name': k, 'bound': v, 'script': remote_constant(src, k), 'equal': v is not None and v == remote_constant(src, k)} for k, v in sorted(want.items())]
    path_rows = {'receipt_path': line['receipt_path'] == '%s/runtime/task_CL75_h5_serial/%s/%s/BATCH_RECEIPT.json' % (p, want['BATCH'], want['RUN']),
                 'output_root': bool(ledger) and ledger[0]['output_root'] == '%s/data/h5/%s' % (p, want['PRODUCT']),
                 'batch_status': line['status'] == 'FAILED_HELD_CLOSED' and bool(ledger) and ledger[0]['state'] == 'CLOSED_RESIDUAL',
                 'unit_full_name': "UNIT_FULL = UNIT + '.scope'" in src}
    problems = [r['name'] for r in rows if not r['equal']] + [k for k, ok in path_rows.items() if not ok]
    return {'constants': rows, 'derived': path_rows, 'problems': problems}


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
    stale = []
    for tok in STALE_TOKENS:
        for n, line in enumerate(src.splitlines(), 1):
            if tok in line:
                stale.append({'token': tok, 'line': n, 'text': line.strip()})
    counts = {t: src.count(t) for t in EXACTLY_ONCE}
    bad_counts = {t: c for t, c in counts.items() if c != 1}
    opens = [{'line': n, 'call': text, 'modes': re.findall(r"'([rwaxbt+]{1,3})'", text)} for n, text in calls(src, 'open')]
    bad_opens = [o for o in opens if not o['modes'] or set(o['modes']) - {'rb', 'r'}]
    send = [{'line': n, 'call': text} for n, text in calls(src, 's.sendall')]
    request_ok = "STATUS_REQUEST = b'{\"op\": \"status\"}\\n'" in src and all(c['call'] == 's.sendall(STATUS_REQUEST)' for c in send)
    problems = ([('forbidden token', h) for h in hits] + [('stale identifier', h) for h in stale]
                + [('count != 1', bad_counts)] * bool(bad_counts)
                + [('open mode', o) for o in bad_opens] + [('socket send', send)] * (not request_ok or len(send) != 1))
    return {'forbidden_hits': hits, 'stale_hits': stale, 'exactly_once_counts': counts, 'opens': opens, 'socket_sends': send,
            'status_request_ok': request_ok, 'problems': [repr(p) for p in problems]}


def compile_check(path):
    with tempfile.TemporaryDirectory() as tmp:
        py_compile.compile(str(path), cfile=str(Path(tmp) / 'remote.pyc'), doraise=True)
    return 'ok'


def local_scan():
    script = SCAN_PS.replace('RUNNER_PID', str(os.getpid()))
    enc = base64.b64encode(script.encode('utf-16-le')).decode('ascii')
    cp = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-EncodedCommand', enc], capture_output=True,
                        timeout=300)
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


def run(argv, ev_root=None, ssh=None, scanner=None, which=None, root=T5, bindings=BINDINGS, expected_sha=None):
    """Steps 1-5; returns the process exit code.  ssh / scanner / which / roots are injectable for the local tests."""
    if len(argv) < 2 or argv[1] != APPROVAL_LINE:
        print('refused: argv[1] must be exactly %r' % APPROVAL_LINE)
        return 2
    confirmed = None
    if argv[2:3] == ['--confirmed'] and len(argv) == 4 and argv[3].strip():
        confirmed = argv[3]
    elif len(argv) != 2:
        print('usage: run_c2r_0001_readonly_fix2.py "%s" [--confirmed "<confirmation>"]' % APPROVAL_LINE)
        return 2
    ev = Path(ev_root) if ev_root else HERE / 'evidence'
    check = ev / 'check'
    # 1
    existing = sorted(p.name for p in check.glob('attempt_*')) if check.is_dir() else []
    if existing:
        print('refused (step 1): evidence/check already holds %s; nothing is inferred or cleaned' % existing)
        return 4
    # 2
    b = check_bindings(root, bindings)
    script = REMOTE_SCRIPT.read_bytes()
    stdin_sha = sha(script)
    src = script.decode('utf-8')
    scan_tokens = token_scan(src)
    identity = identity_check(src, (root / POLL_011).read_bytes())
    try:
        compiled = compile_check(REMOTE_SCRIPT)
    except py_compile.PyCompileError as exc:
        compiled = 'failed: %s' % exc
    want = expected_sha or EXPECTED_STDIN_SHA
    step2 = {'bindings': b, 'identity': identity, 'token_scan': scan_tokens, 'py_compile': compiled, 'stdin_sha256': stdin_sha,
             'expected_stdin_sha256': want, 'stdin_sha_equal': stdin_sha == want}
    print('stdin SHA-256 (remote script): %s' % stdin_sha)
    problems2 = b['problems'] + identity['problems'] + scan_tokens['problems'] + ([] if compiled == 'ok' else [compiled]) + \
        ([] if stdin_sha == want else ['stdin SHA %s differs from the reviewed %s' % (stdin_sha, want)])
    if problems2:
        print('refused (step 2): %s' % json.dumps(problems2, ensure_ascii=False))
        return 3
    print('step 2 ok: %d bindings equal, manifest code_files 11/11 equal, identity equal to poll_011, token scan clean, '
          'py_compile ok' % len(b['files']))
    # 3
    t_scan = now_pair()
    scan = (scanner or local_scan)()
    which_ssh = (which or shutil.which)('ssh')
    blocks = block_checks(scan, which_ssh)
    (ev / 'local_scan').mkdir(parents=True, exist_ok=True)
    tag = t_scan[0].replace(':', '').replace('-', '').replace('+0000', 'Z')[:22]
    dump(ev / 'local_scan' / ('scan_%s.json' % tag), {'local_clock': t_scan, 'phase': 'confirmed' if confirmed else 'listing',
                                                      'scan': scan, 'which_ssh': which_ssh, 'block_checks': blocks})
    print(json.dumps({'connection_listing': summarize_scan(scan), 'block_checks': blocks}, indent=1, ensure_ascii=False,
                     default=str))
    if confirmed is None:
        print('stopped (step 3): waiting for the user to confirm in this session that other SSH / project sessions, '
              'tmux and idle shells are handled and the VPN is available; no attempt dir was created')
        return 5
    if blocks['problems']:
        print('stopped (step 3): confirmation given but the listing shows %s; no attempt dir was created'
              % json.dumps(blocks['problems'], ensure_ascii=False))
        return 5
    # 4
    check.mkdir(parents=True, exist_ok=True)
    adir = check / 'attempt_01'
    adir.mkdir()
    start = now_pair()
    old_before = sha(snapshot_old_evidence.manifest())
    (adir / 'stdin.sha256').write_bytes((stdin_sha + '\n').encode('ascii'))
    dump(adir / 'PAYLOAD.json', {'tool_version': TOOL_VERSION, 'approval_line': argv[1], 'argv': argv,
                                 'confirmation_verbatim': confirmed, 'attempt': 1, 'stdin_sha256': stdin_sha,
                                 'remote_script': str(REMOTE_SCRIPT.relative_to(T5)) if REMOTE_SCRIPT.is_relative_to(T5) else str(REMOTE_SCRIPT),
                                 'runner_sha256': sha(Path(__file__).read_bytes()), 'step2': step2,
                                 'local_scan_clock': t_scan, 'local_scan_summary': summarize_scan(scan),
                                 'block_checks': blocks, 'ssh_argv': SSH + [REMOTE], 'timeout_s': TIMEOUT,
                                 'old_evidence_manifest_sha256_before': old_before,
                                 'local_clock_utc_start': start[0], 'local_clock_local_start': start[1]})
    # 5
    try:
        cp = (ssh or subprocess.run)(SSH + [REMOTE], input=script, capture_output=True, timeout=TIMEOUT)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = now_pair()
    (adir / 'stdout.jsonl').write_bytes(out)
    (adir / 'stderr.txt').write_bytes(err)
    result = {'attempt': 1, 'approval_line': argv[1], 'tool_version': TOOL_VERSION, 'local_clock_utc_start': start[0],
              'local_clock_utc_end': end[0], 'local_clock_local_start': start[1], 'local_clock_local_end': end[1],
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': stdin_sha}
    dump(adir / 'attempt.json', result)
    rows, bad = jsonl_rows(out)
    order = []
    for r in rows:
        if r.get('section') not in order:
            order.append(r.get('section'))
    done = next((r for r in rows if r.get('section') == 'done'), None)
    old_after = sha(snapshot_old_evidence.manifest())
    result.update(rows=len(rows), unparsable_lines=bad, sections_in_order=order, done=done,
                  last_row_is_done=bool(rows) and rows[-1].get('section') == 'done',
                  old_evidence_manifest_sha256_before=old_before, old_evidence_manifest_sha256_after=old_after,
                  old_evidence_unchanged=old_before == old_after)
    if rc == 255 and not out:
        result['note_255'] = 'exit 255 with no output: whether the remote ran is unknown; not taken as "never connected"'
    dump(adir / 'SSH_EXIT.json', result)
    print(json.dumps({k: result[k] for k in ('exit_code', 'note', 'stdout_bytes', 'stderr_bytes', 'rows', 'unparsable_lines',
                                             'sections_in_order', 'last_row_is_done', 'old_evidence_unchanged')},
                     ensure_ascii=False))
    stop = rc != 0 or done is None
    if stop:
        print('stop: exit code %r, done row %s -- report and stop; no retry, the attempt dir stays' % (rc, 'present' if done else 'missing'))
    return 1 if stop else 0


if __name__ == '__main__':
    raise SystemExit(run(sys.argv))
