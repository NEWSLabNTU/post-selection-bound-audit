"""CL v0.97 local runner core of the G1, G3a and G3b tools (approval note G3a/G3b a13447be..., approval note 76a7d1be..., prompt 228d7855...; earlier in this list wins).
Derived by copy from CL v0.96 run_g2_preflight_fix1.py (8d84a1a9...), which is kept as it was: DIFF_from_cl96_fix1.diff.  The notes cover local work only: no runner is to be
called with --confirmed until its gate has its own approval.

Each gate is a thin file (run_g1_deploy.py, run_g3a_start.py, run_g3b_read.py) calling run_gate() with a Gate.  Fixed order:
  1. evidence/<gate>/ must hold no attempt_* entry; otherwise exit 4 (nothing inferred, nothing cleaned);
  2. full-SHA checks of every binding; the adopted config in memory; a gate prerequisite on the earlier gate's evidence; stdin generated; token scan; compile in memory;
     stdin SHA = the gate's EXPECTED_STDIN_SHA.  Any failure exits 3;
  3. read-only local listing; without --confirmed stop with exit 5 and no attempt dir; with it the listing must show the VPN connected and no other client, else exit 5;
  4. create the one attempt dir with stdin.sha256 and PAYLOAD.json;
  5. one SSH, no retry; timeout, 255 or an unclear result saves the evidence and records remote_completion_unknown; the local ssh ending never proves the remote ended;
  6. the gate's judge over the rows that came back, written to <GATE>_JUDGEMENT.json, then the gate's exit code."""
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

TOOL_VERSION = 'cl-v0.97'
LIB_SCRIPT = HERE / 'remote_lib_cl97.py'
WRAPPER_SCRIPT = HERE / 'wait_wrapper_g3a.py'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
SSH_EXE = r'C:\Windows\System32\OpenSSH\ssh.exe'
SERVER = '10.4.42.243'
VPN_NAME = 'NEWSLAB442'
ACCOUNT, HOSTNAME = 'thsxw', 'newslab-server243'  # CL90 stdout row 4

CL96 = 'cl96_g2_preflight_tool/'
CL97 = 'cl97_0001_accept_g1_g3/'
BASE_REL = 'cl88_1_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_B.json'
BASE_SHA = '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'
ADOPTED_REL = 'cl95_0001_residual_acceptance_prep/SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json'
ADOPTED_SHA = '629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2'
ADOPTED_BYTES = 109657
DEPLOYED_NAME = 'serial_config_c2r_v4_1_accept_0001.json'  # plan v3 section 3.1
G2_PAYLOAD_REL = CL96 + 'evidence/g2/attempt_01/PAYLOAD.json'  # isolation_root, target_roots, daemon argv, watch names, code files, inputs: the reviewed G2 fields
G2_STDOUT_REL = CL96 + 'evidence/g2/attempt_01/stdout.jsonl'
G2_JUDGEMENT_REL = CL96 + 'evidence/g2/attempt_01/G2_JUDGEMENT.json'
CL90_STDOUT_REL = 'cl90_c2r_0001_readonly_check/evidence/check/attempt_01/stdout.jsonl'  # the receipt, the source of the section 4.3 close_held comparison
G2_ACCEPTED_IDENTITY = {'pid': 1510837, 'start_ticks': 690467013}  # the 14:30 supplement: valid for G2 attempt_01 only; here it is a refused value
LEDGER_ACTUAL_BYTES = 10810093568  # plan v3 section 3.2
PRODUCT_FILES = 8  # plan v3 section 3.2
DRIVER_SUBCOMMAND = 'accept-residual'
RULE_VERSION = 'cl74-v0.74-rev1200-b1022060'
DRIVER_VERSION = 'cl75-serial-v4.1'
LAUNCHER_DIR_NAME = 'run-launcher-1793457600000000000'  # fixed now, so that G3b can name the directory without searching; one use: the token dir must be absent before it
OBSERVE_SECONDS, OBSERVE_STEP_SECONDS = 120, 5  # approval note G3a/G3b item 1
# approval note 76a7d1be, last paragraph; 'other' (plans, shell stderr, receipts, logs) is this tool's own limit, stated in READ_WRITE_LIST_CL97.md
RETRIEVAL_CAPS = {'expected_set': 64 << 20, 'verification': 64 << 20, 'report': 8 << 20, 'acceptance': 2 << 20, 'other': 2 << 20}

BINDINGS = (  # approval notes, prompt, plan, adopted config, G2 tools and evidence, driver and code
    (CL97 + 'APPROVAL_NOTE_CL_v0_97_G3a_G3b.md', 'a13447be6216a379f2bb48246b9bb747471f4412a97696df5cbd10a65a7c521b'),
    (CL97 + 'APPROVAL_NOTE_CL_v0_97.md', '76a7d1bec91884aad29a468d93e79d0c71b1db82e26134e292476c9f6e3408c5'),
    (CL97 + 'PROMPT_CL_v0_97_g1_g3_tools_local.md', '228d7855d40a7c13538ad3c25db1c501ea756d5744975f62a55906308389419a'),
    (CL97 + 'G1_G3_REQUEST_AND_TOOL_SCOPE_DRAFT.md', '80f9dc90d5e8ae6d045dc84d6382439f37b68c41811206e2f3724e7b1323d6ec'),
    ('cl95_0001_residual_acceptance_prep/SERVER_PLAN_ACCEPT_0001_v3.md', '4182b767ca8cad17e0985a2c5fc362ae17be64c6cc6966166878a584bd297ee0'),
    ('cl95_0001_residual_acceptance_prep/INPUT_INVENTORY.md', '67fac205d84bc860c4b27b33fc1f6f709049792482d870db8fdc45779d6c097c'),
    (CL96 + 'APPROVAL_NOTE_0001_external_unknown_exception.md', 'bb5724233a425459d8f19bfff8545afa8646b8a088f90f43c4b67f43d91f37d9'),
    (CL96 + 'APPROVAL_NOTE_0001_own_session_sshd_supplement.md', '2782ac95aa77342095d3ef2e839a03292fc777b75e2c113b08a409e496361edb'),
    (CL96 + 'remote_g2_preflight_fix1.py', 'a8766aa49d3c686924031c5c201b89f8ee176f031f1ebfe7515a26c5e0e4c537'),
    (CL96 + 'run_g2_preflight_fix1.py', '8d84a1a926907795afe0db818e82fb4ec5b0af06fe194f4df71bcd00307c50d7'),
    (CL96 + 'DELIVERY_MANIFEST_fix1.sha256', 'ce0c62a416ccc0cf93a67253ac304b974827ee1b76c2518d678938e1d591feb4'),
    (CL96 + 'P3_REPORT_CL_v0_96_G2.md', '9df8b4cc6cc49fa49df3586226eae97966bd664c5245cbcab332fd9f5007539d'),
    (G2_STDOUT_REL, 'be58201a43ed91e3075ade91cc25fe2f5145e92afdd53b9787677b6a3c23709a'),
    (G2_JUDGEMENT_REL, 'b6120124d378497d0ad2a3c071a385b5064b35c845958fa4575f1b85bed078a8'),
    (CL90_STDOUT_REL, '344a3ccf132093f6312fadb9783f15a4f90dc5b7a0998808d448501a139b8eff'),
    ('cl94_ledger_a_entrypoint_rev/APPROVAL_NOTE_CL_v0_94.md', '58da581e7525e825fdf64b8c07d75e0a6a604f7193183719cab78fc221ced72a'),
    (BASE_REL, BASE_SHA),
    (ADOPTED_REL, ADOPTED_SHA),
    ('cl83_driver_v4_1/serial_driver.py', '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/shared_budget.py', '69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4'),
    ('cl76_supplement_6_7/deploy/task_CL76_supplement_v1/d_parent.py', '1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03'),
)

COMMON_FORBIDDEN = (
    "'w'", '"w"', "'wb'", '"wb"', "'a'", '"a"', "'ab'", '"ab"', "'x'", '"x"', "'xb'", '"xb"', "'r+'", "'rb+'", "'r+b'",
    "'w+'", "'a+'", "'+'", '"+"', 'os.remove', 'os.unlink', 'os.rename', 'os.replace', 'os.rmdir', 'os.removedirs',
    'os.mkdir', 'os.makedirs', 'os.chmod', 'os.lchmod', 'os.fchmod', 'os.chown', 'os.lchown', 'os.utime', 'os.truncate', 'os.ftruncate', 'os.symlink', 'os.link', 'os.mkfifo', 'os.mknod',
    'os.write', 'os.open', 'os.fsync', 'os.close', 'os.kill', 'os.killpg', 'os.system', 'os.popen', 'os.exec', 'os.spawn', 'os.fork', 'os.setuid', 'os.seteuid', 'os.setgid', 'os.chdir', 'os.setsid',
    'os.putenv', 'os.environ[', 'shutil', 'signal.', 'import signal', 'shell=True', 'subprocess.run', 'subprocess.call', 'subprocess.check_call', 'subprocess.check_output', 'subprocess.getoutput',
    'subprocess.getstatusoutput', 'eval(', 'exec(', '__import__', 'write_text', 'write_bytes', '.touch(', '.mkdir(', '.unlink(', '.rmdir(',
    'tempfile', 'sendto', 'sendmsg', 'ctypes', 'fcntl', 'mmap', 'sudo', 'pkexec', '.terminate(', '.kill(', '.send_signal(', 'pickle', 'h5py', 'torch', 'cuda', 'accept_residual', 'accept-residual', 'ACCEPT_EXPECT', 'ACCEPT_VERIFY', "'unshare'",
    'journalctl', 'dmesg', 'timedatectl', 'realpath', 'lexists', 'os.listdir', 'os.walk', 'iter(lambda', 'import serial_driver', 'import shared_budget', 'import cross_stage',
    'import d_parent', 'import common_utils', 'INSERT', 'UPDATE', 'DELETE', 'DROP', 'PRAGMA', 'ATTACH', 'mode=rw', '.commit(', 'executescript')
IDENTITY_IN_SCRIPT = (re.compile(r'\b[0-9a-f]{32}\b'), re.compile(r'\b[0-9a-f]{64}\b'), re.compile(r'train-s02-batch-'), re.compile(r'/mnt/disk1'), re.compile(r'run-\d{6,}'))
BLOCK_NAMES = ('ssh', 'plink', 'putty', 'kitty', 'scp', 'sftp', 'winscp', 'mobaxterm', 'xshell', 'xftp', 'termius', 'tabby', 'mremoteng', 'securecrt')
SCAN_PS = r'''
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'SilentlyContinue'
$t0 = (Get-Date).ToString('o')
$all = @(Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, CommandLine, @{n='Created';e={ if ($_.CreationDate) { $_.CreationDate.ToString('o') } }})
$exactNames = @('ssh','ssh-agent','sshd','plink','putty','pageant','kitty','wsl','wslhost','bash','MobaXterm','Code','tmux','scp','sftp','WinSCP','Xshell','Xftp','Termius','Tabby','mRemoteNG','SecureCRT','mintty')
$exact = @($all | Where-Object { $exactNames -contains [IO.Path]::GetFileNameWithoutExtension([string]$_.Name) })
$pat = 'ssh|plink|putty|pageant|kitty|moba|xshell|xftp|winscp|termius|tabby|mremote|securecrt|wsl|tmux|remote-ssh|10\.4\.42\.243|thsxw|poll_c2|run_c2|remote_c2|run_g[0-9]|remote_g[0-9]'
$skip = @($PID, RUNNER_PID)
$matched = @($all | Where-Object { (([string]$_.Name + ' ' + [string]$_.CommandLine) -match $pat) -and ($skip -notcontains $_.ProcessId) })
$vpn = @(Get-VpnConnection | Select-Object Name, ServerAddress, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}}, @{n='TunnelType';e={[string]$_.TunnelType}}, SplitTunneling)
$vpnAll = @(Get-VpnConnection -AllUserConnection | Select-Object Name, ServerAddress, @{n='ConnectionStatus';e={[string]$_.ConnectionStatus}}, @{n='TunnelType';e={[string]$_.TunnelType}}, SplitTunneling)
$routes = @(Get-NetRoute | Where-Object { $_.DestinationPrefix -like '10.4.42.*' } | Select-Object DestinationPrefix, InterfaceAlias, NextHop)
$find = @(Find-NetRoute -RemoteIPAddress 10.4.42.243 | Select-Object InterfaceAlias, IPAddress, DestinationPrefix, NextHop)
$tcp = @(Get-NetTCPConnection | Where-Object { $_.RemoteAddress -eq '10.4.42.243' } | Select-Object LocalAddress, LocalPort, RemoteAddress, RemotePort, @{n='State';e={[string]$_.State}}, OwningProcess)
$sshCmd = (Get-Command ssh).Source
[pscustomobject]@{ started=$t0; ended=(Get-Date).ToString('o'); scanner_pid=$PID; runner_pid=RUNNER_PID; process_total=$all.Count; exact_name=$exact; pattern_match=$matched; vpn=$vpn; vpn_all_user=$vpnAll; routes=$routes; find_route=$find; tcp_to_server=$tcp; ssh_in_powershell=$sshCmd } | ConvertTo-Json -Depth 4 -Compress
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
    return {'files': rows, 'problems': [r['path'] for r in rows if not r['equal']]}


# ---------------------------------------------------------------- the adopted config (approval note item 1)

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


def check_adopted(base_raw, cand_raw, base_sha=BASE_SHA, cand_sha=ADOPTED_SHA, cand_bytes=ADOPTED_BYTES):
    problems = []
    if sha(base_raw) != base_sha:
        problems.append('base config SHA differs from the bound value')
    if sha(cand_raw) != cand_sha:
        problems.append('adopted config SHA differs from the bound value')
    if len(cand_raw) != cand_bytes:
        problems.append('adopted config size %d differs from %d' % (len(cand_raw), cand_bytes))
    base, cand = json.loads(base_raw.decode('utf-8')), json.loads(cand_raw.decode('utf-8'))
    paths = diff_paths(base, cand)
    if paths != ['$.acceptance[1]']:
        problems.append('structural difference is %s, not exactly $.acceptance[1]' % paths)
    ids = [a.get('batch_id') for a in cand.get('acceptance') or []]
    if len(set(ids)) != len(ids) or len(ids) != 2:
        problems.append('acceptance batch ids %s' % ids)
    a1 = (cand.get('acceptance') or [{}, {}])[1]
    if set(a1) != {'batch_id', 'close_receipt', 'expected_tree_state_sha256', 'output_root', 'token'}:
        problems.append('acceptance[1] keys %s' % sorted(a1))
    return {'base_sha256': sha(base_raw), 'adopted_sha256': sha(cand_raw), 'adopted_bytes': len(cand_raw), 'structural_difference': paths, 'acceptance_batch_ids': ids, 'problems': problems}, cand


def history_close(stdout_raw):
    """close_held of the bound receipt, from the bound CL90 evidence; the section 4.3 comparison reads it."""
    rows = [json.loads(l) for l in stdout_raw.decode('utf-8').splitlines()]
    parts = sorted((r for r in rows if r.get('item') == 'BATCH_RECEIPT.json' and 'b64' in r), key=lambda r: r['part'])
    receipt = b''.join(base64.b64decode(r['b64']) for r in parts)
    return next(s for s in json.loads(receipt.decode('utf-8'))['steps'] if s['step'] == 'close_held')['result'], sha(receipt)


def base_payload(cand, g2_fields, cand_raw, base_raw):
    """Every batch field comes from the adopted config as read; the reviewed G2 fields give the read lists.  Nothing batch-specific is written in this file except what the plan fixes."""
    a1 = cand['acceptance'][1]
    entry = next(e for e in cand['sequence'] if e['batch_id'] == a1['batch_id'])
    if g2_fields['batch']['token'] != a1['token'] or g2_fields['batch']['output_root'] != a1['output_root'] or g2_fields['batch']['task_id'] != entry['task_id']:
        raise ValueError('reviewed G2 fields differ from the adopted acceptance[1]')
    return {'tool_version': TOOL_VERSION,
            'candidate': {'label': 'adopted config, G0', 'sha256': sha(cand_raw), 'base_sha256': sha(base_raw), 'structural_difference': ['$.acceptance[1]'], 'acceptance_1': a1},
            'batch': {'batch_id': a1['batch_id'], 'token': a1['token'], 'output_root': a1['output_root'], 'close_receipt': a1['close_receipt'],
                      'expected_tree_state_sha256': a1['expected_tree_state_sha256'], 'task_id': entry['task_id']},
            'base_config': g2_fields['base_config'], 'deployed_config': {'path': cand['control_dir'] + '/' + DEPLOYED_NAME, 'sha256': sha(cand_raw), 'bytes': len(cand_raw)},
            'checker_plan': g2_fields['checker_plan'], 'h5': g2_fields['h5'], 'provenance': g2_fields['provenance'], 'bound_inputs': g2_fields['bound_inputs'],
            'project_root': cand['project_root'], 'control_dir': cand['control_dir'], 'code_dir': cand['code_dir'], 'endpoint': cand['endpoint'], 'python': cand['python'],
            'code_files': g2_fields['code_files'], 'isolation_root': g2_fields['isolation_root'], 'target_roots': g2_fields['target_roots'],
            'ledger_daemon_argv': g2_fields['ledger_daemon_argv'], 'watch_names': g2_fields['watch_names'], 'account': ACCOUNT, 'hostname': HOSTNAME,
            'g2_accepted_identity': dict(G2_ACCEPTED_IDENTITY), 'product_files': PRODUCT_FILES, 'ledger_actual_bytes': LEDGER_ACTUAL_BYTES,
            'scene_manifest_sha256': entry['scene_manifest']['sha256']}


def driver_argv(cand, cand_raw):
    """Plan v3 section 4.1, no --ruling."""
    a1 = cand['acceptance'][1]
    entry = next(e for e in cand['sequence'] if e['batch_id'] == a1['batch_id'])
    return [cand['python'], '-B', '-I', cand['code_dir'] + '/serial_driver.py', DRIVER_SUBCOMMAND, cand['control_dir'] + '/' + DEPLOYED_NAME, sha(cand_raw),
            a1['batch_id'], a1['token'], a1['output_root'], a1['expected_tree_state_sha256'], entry['scene_manifest']['sha256']]


def script_bytes(gate_script):
    return LIB_SCRIPT.read_bytes() + gate_script.read_bytes()


def stdin_bytes(payload, script):
    """One assignment line, then the library and the gate: the stdin SHA binds them all."""
    b64 = base64.b64encode(json.dumps(payload, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode('utf-8')).decode('ascii')
    return ("PAYLOAD_B64 = '%s'\n" % b64).encode('ascii') + script


def calls(src, name):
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


def token_scan(src, allowed=(), counts=None, sql_statements=3, socket_send=True):
    """allowed: exact strings each gate may hold, each with its exact count, taken out before the forbidden scan.  counts: strings that must occur exactly that many times."""
    bad_allowed = {}
    scan_src = src
    for text, n in allowed:
        found = scan_src.count(text)
        if found != n:
            bad_allowed[text] = found
        scan_src = scan_src.replace(text, '')
    hits = []
    for tok in COMMON_FORBIDDEN:
        for n, line in enumerate(scan_src.splitlines(), 1):
            if tok in line:
                hits.append({'token': tok, 'line': n, 'text': line.strip()})
    found = {t: src.count(t) for t in (counts or {})}
    bad_counts = {t: (c, (counts or {})[t]) for t, c in found.items() if c != (counts or {})[t]}
    opens = [{'line': n, 'call': text, 'modes': re.findall(r"'([rwaxbt+]{1,3})'", text)} for n, text in calls(src, 'open')]
    bad_opens = [o for o in opens if o['modes'] != ['rb']]
    send = [{'line': n, 'call': text} for n, text in calls(src, 's.sendall')]
    request_ok = "STATUS_REQUEST = b'{\"op\": \"status\"}\\n'" in src and all(c['call'] == 's.sendall(STATUS_REQUEST)' for c in send)
    selects = re.findall(r'"SELECT [^"]*"(?:\s*"[^"]*")?', src)
    non_ascii = [n for n, line in enumerate(src.splitlines(), 1) if not line.isascii()]
    problems = ([('forbidden token', h) for h in hits] + [('allowed text count differs', bad_allowed)] * bool(bad_allowed) + [('count differs', bad_counts)] * bool(bad_counts) + [('non-ASCII lines', non_ascii)] * bool(non_ascii)
                + [('open mode', o) for o in bad_opens] + [('socket send', send)] * ((not request_ok or len(send) != 1) if socket_send else bool(send)) +[('sql', selects)] * (len(selects) != sql_statements))
    return {'forbidden_hits': hits, 'allowed_counts': bad_allowed, 'counts': found, 'opens': opens, 'socket_sends': send, 'sql_statements': selects, 'problems': [repr(p) for p in problems]}


def identity_scan(src):
    return [{'pattern': rx.pattern, 'matches': rx.findall(src)[:5]} for rx in IDENTITY_IN_SCRIPT if rx.search(src)]


def compile_check(src):
    compile('PAYLOAD_B64 = ""\n' + src, 'remote_cl97', 'exec', dont_inherit=True)  # in memory: no .pyc anywhere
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
    to_server = [p for p in as_list(scan.get('pattern_match')) if SERVER in str(p.get('CommandLine') or '') or 'thsxw@' in str(p.get('CommandLine') or '')]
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
    return {'vpn_entries': vpn, 'vpn_connected': vpn_ok, 'route_via_vpn': route_ok, 'ssh_clients': clients, 'processes_naming_server': to_server, 'tcp_to_server': tcp, 'ssh_resolves_to': which_ssh,
            'ssh_is_windows_openssh': ssh_ok, 'problems': problems}


def jsonl_rows(raw):
    rows, bad = [], 0
    for line in raw.decode('utf-8', 'replace').splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            bad += 1
    return rows, bad


def one(rows, section, item=None):
    found = [r for r in rows if r.get('section') == section and (item is None or r.get('item') == item)]
    return found[-1] if found else {}


class Gate:
    """One gate: name, approval line(s), remote file, SSH limit, reviewed stdin SHA, scan allowances, payload additions, prerequisite and judge."""

    def __init__(self, name, approval_line, remote_script, ssh_timeout_s, expected_stdin_sha, allowed_tokens, counts, extend_payload, judge, prerequisite=None):
        self.name, self.approval_line, self.remote_script, self.ssh_timeout_s, self.expected_stdin_sha = name, approval_line, remote_script, ssh_timeout_s, expected_stdin_sha
        self.allowed_tokens, self.counts, self.extend_payload, self.judge, self.prerequisite = allowed_tokens, counts, extend_payload, judge, prerequisite


def prepare(gate, root=T5, bindings=BINDINGS, base_sha=BASE_SHA, cand_sha=ADOPTED_SHA, cand_bytes=ADOPTED_BYTES, cand_override=None):
    """Step 2 without a network or a write: (problems, step2 record, stdin bytes, stdin SHA, payload, config)."""
    b = check_bindings(root, bindings)
    script = script_bytes(gate.remote_script)
    src = script.decode('utf-8')
    scan_tokens = token_scan(src, gate.allowed_tokens, gate.counts)
    identity_hits = identity_scan(src)
    try:
        compiled = compile_check(src)
    except SyntaxError as exc:
        compiled = 'failed: %s' % exc
    problems = list(b['problems']) + scan_tokens['problems'] + ([] if compiled == 'ok' else [compiled]) + (['identity written in the remote script: %s' % identity_hits] if identity_hits else [])
    step2 = {'bindings': b, 'token_scan': scan_tokens, 'identity_scan': identity_hits, 'compile': compiled, 'remote_script_sha256': sha(script)}
    stdin_data, stdin_sha, payload, cand = None, None, None, None
    try:
        base_raw = (root / BASE_REL).read_bytes()
        cand_raw = cand_override if cand_override is not None else (root / ADOPTED_REL).read_bytes()
        cand_check, cand = check_adopted(base_raw, cand_raw, base_sha, cand_sha, cand_bytes)
        step2['adopted_check'] = cand_check
        problems += cand_check['problems']
        g2_fields = json.loads((root / G2_PAYLOAD_REL).read_bytes().decode('utf-8'))['payload_fields']
        payload = base_payload(cand, g2_fields, cand_raw, base_raw)
        gate.extend_payload(payload, cand, cand_raw, sha(script))
        stdin_data = stdin_bytes(payload, script)
        stdin_sha = sha(stdin_data)
    except (OSError, ValueError, KeyError, StopIteration, IndexError, TypeError, AttributeError) as exc:
        problems.append('adopted config or payload could not be prepared: %r' % exc)
    step2.update(stdin_sha256=stdin_sha)
    return problems, step2, stdin_data, stdin_sha, payload, cand


def run_gate(gate, argv, ev_root=None, ssh=None, scanner=None, which=None, root=T5, bindings=BINDINGS, expected_sha=None, base_sha=BASE_SHA, cand_sha=ADOPTED_SHA, cand_bytes=ADOPTED_BYTES, cand_override=None, attempt_group=None):
    """Steps 1-6; returns the exit code.  Everything that touches the network or the scan is injectable for the local tests."""
    if len(argv) < 2 or argv[1] != gate.approval_line:
        print('refused: argv[1] must be exactly %r' % gate.approval_line)
        return 2
    confirmed = None
    if argv[2:3] == ['--confirmed'] and len(argv) == 4 and argv[3].strip():
        confirmed = argv[3]
    elif len(argv) != 2:
        print('usage: %s "%s" [--confirmed "<the words of the approval>"]' % (Path(argv[0]).name, gate.approval_line))
        return 2
    ev = Path(ev_root) if ev_root else HERE / 'evidence'
    gdir = ev / gate.name / attempt_group if attempt_group else ev / gate.name
    # 1
    existing = sorted(p.name for p in gdir.glob('attempt_*')) if gdir.is_dir() else []
    if existing:
        print('refused (step 1): %s already holds %s; nothing is inferred or cleaned' % (gdir, existing))
        return 4
    # 2
    problems, step2, stdin_data, stdin_sha, payload, cand = prepare(gate, root, bindings, base_sha, cand_sha, cand_bytes, cand_override)
    if gate.prerequisite is not None:
        pre = gate.prerequisite(ev)
        step2['prerequisite'] = pre
        problems += pre['problems']
    want = expected_sha or gate.expected_stdin_sha
    step2.update(expected_stdin_sha256=want, stdin_sha_equal=stdin_sha == want)
    print('stdin SHA-256 (payload line + library + gate): %s' % stdin_sha)
    if stdin_sha != want:
        problems.append('stdin SHA %s differs from the reviewed %s' % (stdin_sha, want))
    if problems:
        print('refused (step 2): %s' % json.dumps(problems, ensure_ascii=False))
        return 3
    print('step 2 ok: %d bindings equal, config differs from the base only at $.acceptance[1], token scan clean, compiled in memory' % len(step2['bindings']['files']))
    # 3
    t_scan = now_pair()
    scan = (scanner or local_scan)()
    which_ssh = (which or shutil.which)('ssh')
    blocks = block_checks(scan, which_ssh)
    (ev / 'local_scan').mkdir(parents=True, exist_ok=True)
    tag = t_scan[0].replace(':', '').replace('-', '').replace('+0000', 'Z')[:22]
    dump(ev / 'local_scan' / ('%s_scan_%s.json' % (gate.name, tag)), {'local_clock': t_scan, 'phase': 'confirmed' if confirmed else 'listing', 'gate': gate.name, 'scan': scan, 'which_ssh': which_ssh, 'block_checks': blocks})
    print(json.dumps({'block_checks': blocks}, indent=1, ensure_ascii=False, default=str))
    if confirmed is None:
        print('stopped (step 3): waiting for the %s approval; no attempt dir was created' % gate.name)
        return 5
    if blocks['problems']:
        print('stopped (step 3): confirmation given but the listing shows %s; no attempt dir was created' % json.dumps(blocks['problems'], ensure_ascii=False))
        return 5
    # 4
    gdir.mkdir(parents=True, exist_ok=True)
    adir = gdir / 'attempt_01'
    adir.mkdir()
    start = now_pair()
    remote_cmd = cand['python'] + ' -B -I -S -'
    (adir / 'stdin.sha256').write_bytes((stdin_sha + '\n').encode('ascii'))
    runner_files = {p.name: sha(p.read_bytes()) for p in (Path(sys.modules[gate.__class__.__module__].__file__), Path(argv[0]).resolve() if Path(argv[0]).is_file() else None) if p is not None}
    public_payload = {k: v for k, v in payload.items() if k not in ('config_b64',)}
    dump(adir / 'PAYLOAD.json', {'tool_version': TOOL_VERSION, 'gate': gate.name, 'approval_line': argv[1], 'argv': argv, 'confirmation_verbatim': confirmed, 'attempt': 1, 'stdin_sha256': stdin_sha,
                                 'runner_files_sha256': runner_files, 'payload_fields': public_payload, 'step2': step2, 'local_scan_clock': t_scan, 'block_checks': blocks, 'ssh_argv': SSH + [remote_cmd],
                                 'timeout_s': gate.ssh_timeout_s, 'local_clock_utc_start': start[0], 'local_clock_local_start': start[1]})
    # 5
    try:
        cp = (ssh or subprocess.run)(SSH + [remote_cmd], input=stdin_data, capture_output=True, timeout=gate.ssh_timeout_s)
        rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
    except subprocess.TimeoutExpired as exc:
        rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
    end = now_pair()
    (adir / 'stdout.jsonl').write_bytes(out)
    (adir / 'stderr.txt').write_bytes(err)
    result = {'attempt': 1, 'gate': gate.name, 'approval_line': argv[1], 'tool_version': TOOL_VERSION, 'local_clock_utc_start': start[0], 'local_clock_utc_end': end[0], 'local_clock_local_start': start[1], 'local_clock_local_end': end[1],
              'exit_code': rc, 'note': note, 'stdout_bytes': len(out), 'stderr_bytes': len(err), 'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': stdin_sha, 'timeout_s': gate.ssh_timeout_s}
    dump(adir / 'attempt.json', result)
    rows, bad = jsonl_rows(out)
    done = next((r for r in rows if r.get('section') == 'done'), None)
    result.update(rows=len(rows), unparsable_lines=bad, done=done, last_row_is_done=bool(rows) and rows[-1].get('section') == 'done')
    if rc == 255 and not out:
        result['note_255'] = 'exit 255 with no output: whether the remote ran is unknown; not taken as "never connected"'
    result['remote_completion_unknown'] = rc is None or rc == 255 or done is None or not result['last_row_is_done']
    if result['remote_completion_unknown']:
        result['remote_completion_note'] = 'the local ssh ending does not prove the remote side ended; no remote action, no cleanup, no reconnect'
    dump(adir / 'SSH_EXIT.json', result)
    # 6
    verdict, code = gate.judge(rows, payload, result, ev, adir)
    dump(adir / ('%s_JUDGEMENT.json' % gate.name.upper()), verdict)
    print(json.dumps({k: result[k] for k in ('exit_code', 'note', 'stdout_bytes', 'stderr_bytes', 'rows', 'unparsable_lines', 'last_row_is_done', 'remote_completion_unknown')}, ensure_ascii=False))
    print(json.dumps({'verdict': verdict.get('summary')}, ensure_ascii=False))
    print('exit %d; report and stop; no retry, the attempt dir stays' % code)
    return code
