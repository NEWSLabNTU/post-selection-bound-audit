"""CL v0.98 local runner core (approval note 366c7006..., rulings 3479f038..., prompt e08c56ba...; earlier in this list wins).  Copied in pieces from CL v0.97 runner_common_cl97.py (f57be496...), which
is kept as it was: the SSH line, local listing, token scan and the fixed order of run_gate are the reviewed ones; DIFF_from_cl97.diff shows every change.  The notes cover local work only: no runner is to be
called with --confirmed until its server step has its own approval.

Fixed order:
  1. evidence/<gate>/ must hold no attempt_* entry; otherwise exit 4 (nothing inferred, nothing cleaned);
  2. full-SHA checks of every binding; a gate prerequisite; stdin generated; token scan; compile in memory; stdin SHA = the gate's EXPECTED_STDIN_SHA.  Any failure exits 3;
  3. read-only local listing; without --confirmed stop with exit 5 and no attempt dir; with it the listing must show the VPN connected and no other client, else exit 5;
  4. create the one attempt dir with stdin.sha256 and PAYLOAD.json;
  5. one SSH, no retry; timeout, 255 or an unclear result saves the evidence and records remote_completion_unknown; the local ssh ending never proves the remote ended;
  6. the gate's judge over the rows that came back, written to <GATE>_JUDGEMENT.json, then the gate's exit code."""
import base64
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent

TOOL_VERSION = 'cl-v0.98'
SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
SSH_EXE = r'C:\Windows\System32\OpenSSH\ssh.exe'
SERVER = '10.4.42.243'
VPN_NAME = 'NEWSLAB442'
ACCOUNT, HOSTNAME = 'thsxw', 'newslab-server243'  # CL90 stdout row 4; CL97 G3b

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


def check_bindings(root=T5, bindings=()):
    rows = []
    for rel, want in bindings:
        p = root / rel
        got = sha(p.read_bytes()) if p.is_file() else None
        rows.append({'path': rel, 'registered': want, 'actual': got, 'equal': got == want})
    return {'files': rows, 'problems': [r['path'] for r in rows if not r['equal']]}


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


def stdin_bytes(payload, script):
    """One assignment line, then the remote file: the stdin SHA binds them together."""
    b64 = base64.b64encode(json.dumps(payload, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode('utf-8')).decode('ascii')
    return ("PAYLOAD_B64 = '%s'\n" % b64).encode('ascii') + script


def public_payload(payload):
    """What PAYLOAD.json keeps: bytes that are bound by SHA stay out, everything else stays in."""
    out = json.loads(json.dumps(payload))
    for spec in (out.get('deploy') or {}).get('files', {}).values():
        spec.pop('b64', None)
    if isinstance(out.get('t1'), dict):
        out['t1'].pop('template', None)
    return out


class Gate:
    """One gate: name, approval line, remote file, SSH limit, reviewed stdin SHA, scan allowances, payload builder, judge, bindings, prerequisite."""

    def __init__(self, name, approval_line, remote_script, ssh_timeout_s, expected_stdin_sha, allowed_tokens, counts, build_payload, judge, bindings, prerequisite=None, sql_statements=0, socket_send=False):
        self.name, self.approval_line, self.remote_script, self.ssh_timeout_s, self.expected_stdin_sha = name, approval_line, remote_script, ssh_timeout_s, expected_stdin_sha
        self.allowed_tokens, self.counts, self.build_payload, self.judge, self.prerequisite = allowed_tokens, counts, build_payload, judge, prerequisite
        self.bindings, self.sql_statements, self.socket_send = bindings, sql_statements, socket_send


def prepare(gate, root=T5, bindings=None):
    """Step 2 without a network or a write: (problems, step2 record, stdin bytes, stdin SHA, payload)."""
    b = check_bindings(root, gate.bindings if bindings is None else bindings)
    script = gate.remote_script.read_bytes()
    src = script.decode('utf-8')
    scan_tokens = token_scan(src, gate.allowed_tokens, gate.counts, sql_statements=gate.sql_statements, socket_send=gate.socket_send)
    identity_hits = identity_scan(src)
    try:
        compiled = compile_check(src)
    except SyntaxError as exc:
        compiled = 'failed: %s' % exc
    problems = list(b['problems']) + scan_tokens['problems'] + ([] if compiled == 'ok' else [compiled]) + (['identity written in the remote script: %s' % identity_hits] if identity_hits else [])
    step2 = {'bindings': b, 'token_scan': scan_tokens, 'identity_scan': identity_hits, 'compile': compiled, 'remote_script_sha256': sha(script)}
    stdin_data, stdin_sha, payload = None, None, None
    try:
        payload, extra_problems, extra = gate.build_payload(root, sha(script))
        step2['payload_checks'] = extra
        problems += extra_problems
        stdin_data = stdin_bytes(payload, script)
        stdin_sha = sha(stdin_data)
    except (OSError, ValueError, KeyError, StopIteration, IndexError, TypeError, AttributeError) as exc:
        problems.append('payload could not be prepared: %r' % exc)
    step2.update(stdin_sha256=stdin_sha)
    return problems, step2, stdin_data, stdin_sha, payload


def run_gate(gate, argv, ev_root=None, ssh=None, scanner=None, which=None, root=T5, bindings=None, expected_sha=None, attempt_group=None):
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
    problems, step2, stdin_data, stdin_sha, payload = prepare(gate, root, bindings)
    if gate.prerequisite is not None:
        pre = gate.prerequisite(ev)
        step2['prerequisite'] = pre
        problems += pre['problems']
    want = expected_sha or gate.expected_stdin_sha
    step2.update(expected_stdin_sha256=want, stdin_sha_equal=stdin_sha == want)
    print('stdin SHA-256 (payload line + remote file): %s' % stdin_sha)
    if stdin_sha != want:
        problems.append('stdin SHA %s differs from the reviewed %s' % (stdin_sha, want))
    if problems:
        print('refused (step 2): %s' % json.dumps(problems, ensure_ascii=False))
        return 3
    print('step 2 ok: %d bindings equal, token scan clean, compiled in memory' % len(step2['bindings']['files']))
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
    remote_cmd = payload['python'] + ' -B -I -S -'
    (adir / 'stdin.sha256').write_bytes((stdin_sha + '\n').encode('ascii'))
    runner_files = {p.name: sha(p.read_bytes()) for p in (Path(sys.modules[gate.__class__.__module__].__file__), Path(argv[0]).resolve() if Path(argv[0]).is_file() else None) if p is not None}
    dump(adir / 'PAYLOAD.json', {'tool_version': TOOL_VERSION, 'gate': gate.name, 'approval_line': argv[1], 'argv': argv, 'confirmation_verbatim': confirmed, 'attempt': 1, 'stdin_sha256': stdin_sha,
                                 'runner_files_sha256': runner_files, 'payload_fields': public_payload(payload), 'step2': step2, 'local_scan_clock': t_scan, 'block_checks': blocks, 'ssh_argv': SSH + [remote_cmd],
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


