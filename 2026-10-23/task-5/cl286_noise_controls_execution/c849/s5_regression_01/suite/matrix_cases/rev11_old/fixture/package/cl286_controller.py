"""Desktop owner of the access log and local report for a separately dispatched truth run."""
import argparse
import contextlib
import ctypes
import hashlib
import json
import math
import os
import re
import shlex
import subprocess
import sys
import time
import threading
import base64
import uuid
from pathlib import Path

from cl286_runtime import checked, digest, now, save_new, load, write_json


@contextlib.contextmanager
def exclusive_writer(path):
    import msvcrt
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    open_file = kernel.CreateFileW
    open_file.argtypes = (wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                          wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE)
    open_file.restype = wintypes.HANDLE
    for retry in range(20):
        handle = open_file(str(path), 0xC0000000, 1, None, 3, 0x80, None)
        if handle != ctypes.c_void_p(-1).value:
            break
        error = ctypes.get_last_error()
        if error != 32 or retry == 19:
            raise ctypes.WinError(error)
        time.sleep(0.1)
    fd = msvcrt.open_osfhandle(handle, os.O_BINARY | os.O_RDWR)
    with os.fdopen(fd, 'r+b') as stream:
        yield stream


def last_number(data):
    hits = re.findall(r'^##\s*第\s*(\d+)\s*条', data.decode('utf-8-sig'), re.M)
    if not hits:
        raise ValueError('access log has no numbered entries')
    return int(hits[-1])


def receipt_entry(previous, number, receipt, local_time=None):
    before = hashlib.sha256(previous).hexdigest()
    key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}"
    return (f"\n## 第 {number} 条（CL286 修订 04，{receipt['role']}，{receipt['seed']}）\n\n"
            f"{key}\n\n上条 {number-1}，追加前 SHA-256 {before}。\n\n"
            + (f'控制端追加时间：{local_time}\n\n' if local_time else '')
            + receipt_text(receipt) + '\n\nJSON 回执原文：\n'
            + json.dumps(receipt, ensure_ascii=False, sort_keys=True) + '\n').encode('utf-8')


def existing_receipt(previous, receipt):
    key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}".encode()
    if key not in previous:
        return None
    starts = list(re.finditer(r'\n##[ \t]*第[ \t]*([0-9]+)[ \t]*条'.encode('utf-8'), previous))
    matches = []
    for index, match in enumerate(starts):
        begin = match.start()
        end = starts[index + 1].start() if index + 1 < len(starts) else len(previous)
        section = previous[begin:end]
        if b'\n' + key + b'\n' not in section:
            continue
        text = section.decode('utf-8')
        times = re.findall(r'^控制端追加时间：(.+)$', text, re.M)
        if len(times) != 1 or section != receipt_entry(previous[:begin], int(match[1]), receipt, times[0]):
            raise ValueError('same receipt key has different authoritative content')
        matches.append(dict(role=receipt['role'], number=int(match[1]),
                            before_sha256=hashlib.sha256(previous[:begin]).hexdigest(),
                            after_sha256=hashlib.sha256(previous[:end]).hexdigest(), local_time=times[0]))
    if len(matches) != 1:
        raise ValueError('ambiguous or incomplete authoritative receipt key')
    return matches[0]


def pending_directory(path):
    """One task-owned pending directory per canonical log path; no creation on inspection."""
    task = Path(__file__).resolve().parent.parent
    canonical = os.path.normcase(str(Path(path).resolve()))
    key = hashlib.sha256(canonical.encode('utf-8')).hexdigest()[:16]
    target = task / 'access_log_pending' / key
    if not target.resolve().is_relative_to(task):
        raise ValueError('pending journal directory outside this task')
    return target


def append_receipt(path, receipt, idempotent=False, existing_ack=None):
    with exclusive_writer(path) as stream:
        previous = recover_pending_append(path, stream)
        before = hashlib.sha256(previous).hexdigest()
        number = last_number(previous) + 1
        key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}"
        if key.encode() in previous:
            if not idempotent:
                raise ValueError(f'duplicate access receipt {key}')
            found = existing_receipt(previous, receipt)
            if existing_ack is not None and existing_ack != found:
                raise ValueError('remote acknowledgement differs from authoritative entry')
            return found
        if existing_ack is not None:
            raise ValueError('remote acknowledgement has no matching authoritative entry')
        local_time = now()
        entry = receipt_entry(previous, number, receipt, local_time if idempotent else None)
        pending = dict(original_length=len(previous), original_sha256=before, number=number,
                       local_time=local_time, entry_base64=base64.b64encode(entry).decode('ascii'),
                       entry_sha256=hashlib.sha256(entry).hexdigest())
        durable_local_record(pending_directory(path) / ('%06d.json' % number), pending)
        stream.seek(len(previous))
        stream.write(entry)
        stream.flush()
        os.fsync(stream.fileno())
        return {'role': receipt['role'], 'number': number, 'before_sha256': before,
                'after_sha256': hashlib.sha256(previous + entry).hexdigest(), 'local_time': local_time}


def durable_local_record(path, value):
    """Publish an immutable fsynced transaction before touching the authoritative tail."""
    path = Path(path)
    allowed = Path(__file__).resolve().parent.parent / 'access_log_pending'
    if not path.resolve().is_relative_to(allowed.resolve()):
        raise ValueError('pending record outside task access_log_pending')
    body = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        with temporary.open('xb') as stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        if path.exists():
            if path.read_bytes() != body:
                raise ValueError('conflicting pending journal transaction')
        elif os.name == 'nt':
            kernel = ctypes.WinDLL('kernel32', use_last_error=True)
            move = kernel.MoveFileExW
            move.argtypes = (ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint32)
            move.restype = ctypes.c_int
            if not move(str(temporary), str(path), 8):  # WRITE_THROUGH; never replace an existing record
                raise ctypes.WinError(ctypes.get_last_error())
        else:
            os.link(temporary, path)
            descriptor = os.open(str(path.parent), os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
        with path.open('r+b') as stream:
            os.fsync(stream.fileno())
    finally:
        temporary.unlink(missing_ok=True)


def recover_pending_append(path, stream):
    """Called with the native writer lock; only a uniquely proved missing suffix is appended."""
    stream.seek(0)
    data = stream.read()
    folder = pending_directory(path)
    for record in sorted(folder.glob('*.json')):
        pending = load(record)
        offset = pending['original_length']
        entry = base64.b64decode(pending['entry_base64'], validate=True)
        if (type(offset) is not int or offset < 0 or offset > len(data) or
                hashlib.sha256(data[:offset]).hexdigest() != pending['original_sha256'] or
                hashlib.sha256(entry).hexdigest() != pending['entry_sha256'] or
                record.name != '%06d.json' % pending['number'] or
                last_number(data[:offset]) + 1 != pending['number']):
            raise ValueError('pending journal prefix/identity conflict; no bytes changed')
        tail = data[offset:offset + len(entry)]
        if not entry.startswith(tail):
            raise ValueError('pending journal tail conflict; no bytes changed')
        if len(tail) < len(entry):
            stream.seek(len(data))
            stream.write(entry[len(tail):])
            stream.flush()
            os.fsync(stream.fileno())
            data += entry[len(tail):]
    return data


def receipt_text(r):
    role = r['role']
    kind = 'N1+N1b 四幅度共读' if role.startswith('A') else ('N2 打分' if role.startswith('B') else 'N2 描述')
    if not role.startswith('A'):
        kind += f"（ε = {r.get('epsilon')} m，幅度序号 {r.get('epsilon_index')}）"
    purpose = 'N1/N1b 打分' if role.startswith('A') else ('N2 相对自身 S0′ 打分' if role.startswith('B') else 'CL152 完整描述表')
    j = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True)
    authorities = '\n'.join(f"- {x['name']}：{x['path']}；SHA-256 {x['sha256']}；签署时间 {x.get('signed_at', '见所引文件')}" for x in r.get('authorities', []))
    return '\n'.join([
        f"范围：{kind}。用途：{purpose}；解锁用途 scoring。",
        '依据：\n' + authorities,
        f"- 修订 04 冻结：{r.get('freeze_path')}；SHA-256 {r.get('freeze_sha256')}；签署时间 {r.get('freeze_signed_at')}。",
        f"读取路径：241，{r.get('driver_path')}；驱动 SHA-256 {r.get('driver_sha256')}。",
        f"H5Truth({r.get('split')!r}, {r.get('h5_path')!r}, {r.get('cache')!r}, 'scoring', unlock)。",
        f"unlock：{r.get('unlock')}；SHA-256 {r.get('unlock_sha256')}。check_split 返回：{j(r.get('truth_gate'))}。",
        f"H5 期望 SHA-256：{r.get('expected_h5_sha256')}；实测：{r.get('observed_h5_sha256', '本角色不重复核验；以 A1 为准或尚未取得')}。",
        f"本角色输入路径与 SHA：{j(r.get('inputs', {}))}；绑定文件 SHA-256 {r.get('source_sha256')}。",
        '读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。',
        f"计划打开 1 次、逐窗 get 一次，共 {r.get('planned_windows')} 窗；实际打开 {r.get('opens')} 次、尝试 get {r.get('gets')} 次、成功唯一窗口 {r.get('unique_windows')}、关闭 {r.get('closes')} 次。",
        '产物：' + (('约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：' + (str(r['raw_gains']['path']) + '；字节数：' + str(r['raw_gains']['bytes']) + '；SHA-256：' + str(r['raw_gains']['sha256']) if r.get('raw_gains', {}).get('status') == 'written' else ('未尝试（角色未完成或约简结果未落盘）' if 'raw_gains' not in r else '未写成；原因：' + str(r['raw_gains'].get('reason', '未记录'))))) if role.startswith('A') else j(r.get('products', {}))),
        f"产物处置：{r.get('product_disposition', '未生成或待核')}；清点错误：{r.get('product_inventory_error', '无')}。",
        f"开始：{r.get('start')}；结束：{r.get('end')}；服务器时钟并注明时区：{r.get('clock')}。",
        f"状态：{r.get('status')}；错误：{r.get('error', '无')}；读取状态：{r.get('read_state', '见实际计数')}。",
        '其余数据集未访问。追加时汇总尚未查看。'])


def desktop_environment(cfg):
    desk = cfg['desktop']
    py, ssh = (Path(desk[k]) for k in ('python', 'ssh'))
    if not py.is_absolute() or not ssh.is_absolute() or not ssh.is_file():
        raise ValueError('configured desktop python/ssh must be absolute existing executables')
    if os.path.normcase(str(Path(sys.executable).resolve())) != os.path.normcase(str(py.resolve())):
        raise ValueError('sys.executable differs from configured desktop python')
    if not os.access(ssh, os.X_OK):
        raise ValueError('configured ssh is not executable')
    return [str(ssh), '-T', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
            '-o', 'PreferredAuthentications=publickey', '-o', 'ConnectTimeout=30',
            '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=6', desk['target']]


def stream_command(argv, evidence, label, on_line=None):
    """Drain both pipes concurrently; retain stderr even when the protocol callback fails."""
    stderr_path = evidence / (label + '.stderr.txt')
    errors, lines = [], []
    with stderr_path.open('x', encoding='utf-8', newline='\n') as errfile:
        with subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True, encoding='utf-8', errors='replace') as child:
            def drain():
                try:
                    for line in child.stderr:
                        try:
                            errfile.write(line)
                            errfile.flush()
                            sys.stderr.write(line)
                            sys.stderr.flush()
                        except (OSError, UnicodeError) as exc:
                            if not errors:
                                errors.append(str(exc))
                            # Keep draining on disk/display failure so the child cannot block on this pipe.
                except BaseException as exc:
                    errors.append(str(exc))
            thread = threading.Thread(target=drain, daemon=True)
            thread.start()
            error = None
            try:
                for line in child.stdout:
                    lines.append(line)
                    if on_line:
                        reply = on_line(line)
                        if reply is not None:
                            child.stdin.write(json.dumps(reply, ensure_ascii=True) + '\n')
                            child.stdin.flush()
            except BaseException as exc:
                error = f'{type(exc).__name__}: {exc}'
                child.terminate()
            finally:
                child.stdin.close()
                rc = child.wait()
                thread.join()
                errfile.flush()
                os.fsync(errfile.fileno())
        write_json(evidence / (label + '.exit.json'), dict(rc=rc, callback_error=error,
                   stderr_errors=errors, stderr_path=str(stderr_path), at=now()))
    if error or errors:
        raise ValueError(error or '; '.join(errors))
    return rc, ''.join(lines)


def fetch_reports(ssh, remote_py, remote_dir, evidence, preflight=False, runner=stream_command):
    names = ['PREFLIGHT_REPORT_CL286.md'] if preflight else ['REPORT_CL286.md', 'STOP_REPORT_CL286.md']
    script = ("import pathlib,subprocess,json,base64,sys; root=pathlib.Path(sys.argv[1]); out=[]\n"
              "for name in sys.argv[2:]:\n"
              " p=root/name\n"
              " if p.is_file():\n"
              "  sha=subprocess.check_output(['sha256sum','--',str(p)],text=True).split()[0]\n"
              "  out.append(dict(name=name,sha256=sha,body=base64.b64encode(p.read_bytes()).decode('ascii')))\n"
              "print('CL286_FILES '+json.dumps(out))")
    rc, output = runner(ssh + [shlex.join([remote_py, '-B', '-c', script, remote_dir] + names)], evidence, 'fetch')
    records = [json.loads(l[len('CL286_FILES '):]) for l in output.splitlines() if l.startswith('CL286_FILES ')]
    if rc or len(records) != 1:
        raise ValueError(f'report fetch failed: rc={rc}, records={len(records)}')
    fetched = {}
    for item in records[0]:
        if item['name'] not in names or item['name'] in fetched:
            raise ValueError('invalid or duplicate report name')
        body = base64.b64decode(item['body'], validate=True)
        if hashlib.sha256(body).hexdigest() != item['sha256']:
            raise ValueError('remote sha256sum / local report mismatch')
        if item['name'] == 'REPORT_CL286.md':
            decoded = body.decode('utf-8')
            marker = '\n```json\n'
            if decoded.count(marker) != 1 or not decoded.endswith('```\n'):
                raise ValueError('incomplete success report; retained remote, not published')
            report = json.loads(decoded.split(marker)[1].rsplit('\n```',1)[0])
            if len(report['accesses']) != 15 or any(r['status'] != 'completed' for r in report['accesses']):
                raise ValueError('success report lacks 15 completed role receipts')
        save_new(evidence / item['name'], body.decode('utf-8'))
        if digest(evidence / item['name']) != item['sha256']:
            raise ValueError('saved report SHA differs')
        fetched[item['name']] = item['sha256']
    write_json(evidence / 'fetched.json', dict(files=fetched, absent=[n for n in names if n not in fetched], at=now()))
    return fetched


def append_success(path, body):
    sha = hashlib.sha256(body).hexdigest()
    marker = ('\n<!-- CL286 amendment04 report ' + sha + ' -->\n').encode()
    section = marker + body + b'\n<!-- /CL286 amendment04 report -->\n'
    with exclusive_writer(path) as stream:
        prior = stream.read()
        if section in prior:
            return False
        if marker in prior:
            raise ValueError('partial prior report append; reconcile without rerunning truth')
        if b'<!-- CL286 amendment04 report ' in prior:
            raise ValueError('a different amendment04 success section already exists; reconcile without append')
        stream.write(section)
        stream.flush()
        os.fsync(stream.fileno())
    return True


def inspect_journal(path, data=None, recover=False):
    """Read-only by default; only truth controllers explicitly request recovery."""
    if recover:
        with exclusive_writer(path) as stream:
            data = recover_pending_append(path, stream)
    else:
        data = Path(path).read_bytes() if data is None else data
        for record in sorted(pending_directory(path).glob('*.json')):
            pending = load(record)
            offset = pending['original_length']
            entry = base64.b64decode(pending['entry_base64'], validate=True)
            if (type(offset) is not int or offset < 0 or offset > len(data) or
                    hashlib.sha256(data[:offset]).hexdigest() != pending['original_sha256'] or
                    hashlib.sha256(entry).hexdigest() != pending['entry_sha256'] or
                    data[offset:offset + len(entry)] != entry):
                raise ValueError('有未完成的日志追加，须先做真值阶段的对账')
    return dict(last=last_number(data), sha256=hashlib.sha256(data).hexdigest(), at=now())


@contextlib.contextmanager
def preflight_log_guard(path, evidence):
    """Pin raw preflight-entry bytes before any checks, including malformed UTF-8 tails."""
    body = Path(path).read_bytes()
    initial = dict(sha256=hashlib.sha256(body).hexdigest(), bytes=len(body), at=now())
    try:
        initial['last'] = last_number(body)
    except (UnicodeError, ValueError):
        initial['last'] = None
    write_json(Path(evidence) / 'access_start.json', initial)
    try:
        yield initial, body
    finally:
        final = Path(path).read_bytes()
        record = dict(sha256=hashlib.sha256(final).hexdigest(), bytes=len(final), at=now())
        write_json(Path(evidence) / 'access_end.json', record)
        if record['sha256'] != initial['sha256']:
            raise ValueError('preflight changed authoritative access log')
        if initial.get('pending_checked'):
            inspect_journal(path, data=final)


def local_record(path, value):
    body = (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
    path = Path(path)
    if path.exists():
        if path.read_bytes() != body:
            raise ValueError('conflicting local evidence: ' + str(path))
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(body)
        stream.flush()
        os.fsync(stream.fileno())


def short_command(argv, evidence, label):
    """Each SSH call has a bounded lifetime. A timeout never signals the remote run."""
    try:
        result = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
        out, err, rc = result.stdout, result.stderr, result.returncode
        error = None
    except subprocess.TimeoutExpired as exc:
        out, err, rc = exc.stdout or b'', exc.stderr or b'', None
        error = 'SSH short-connection timeout'
    for suffix, data in (('stdout.txt', out), ('stderr.txt', err)):
        with (Path(evidence) / (label + '.' + suffix)).open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    write_json(Path(evidence) / (label + '.exit.json'), dict(at=now(), rc=rc, error=error))
    if rc is None or rc == 255:
        raise ConnectionError(error or 'SSH connection failed: ' + err.decode('utf-8', 'replace'))
    return rc, out.decode('utf-8', 'strict')


def bounded_evidence(task, run_id, stamp, preflight, reconnect):
    """Retain existing names unless their longest generated descendant exceeds 240."""
    base = task / 'preflight_runs' / run_id if preflight else task / 'truth_run_01'
    evidence = base / 'controller_sessions' / stamp if reconnect else base
    # 24 counter characters, underscore, longest known label, longest result filename.
    suffix = '/connections/' + '0' * 24 + '_nvidia-smi/connection_failure.json'
    if len(str(evidence)) + len(suffix) > 240:
        if preflight:
            base = task / 'preflight_runs' / ('r-' + hashlib.sha256(run_id.encode()).hexdigest()[:32])
        evidence = base / 'controller_sessions' / ('s-' + hashlib.sha256(stamp.encode()).hexdigest()[:32]) if reconnect else base
    if len(str(evidence)) + len(suffix) > 240:
        raise ValueError('task root leaves insufficient room for bounded controller paths')
    return evidence


class ShortConnections:
    def __init__(self, ssh, py, package, auth, evidence, transport):
        self.ssh, self.py, self.package, self.auth = ssh, py, package, auth
        self.evidence, self.transport, self.counter = Path(evidence), transport, 0

    def call(self, argv, label):
        self.counter += 1
        if label not in ('nvidia-smi', 'launch', 'poll', 'reconcile', 'ack', 'fetch'):
            raise ValueError('unbounded connection label')
        number = '%06d' % self.counter
        if len(number) > 24:
            number = hashlib.sha256(number.encode()).hexdigest()[:24]
        folder = self.evidence / 'connections' / (number + '_' + label)
        folder.mkdir(parents=True)
        try:
            result = short_command(argv, folder, label)
            self.last_stderr = (folder / (label + '.stderr.txt')).read_text(encoding='utf-8', errors='replace')
            return result
        except ConnectionError as exc:
            write_json(folder / 'connection_failure.json', dict(at=now(), error=str(exc), remote_stopped=False,
                       reconnect_seconds=self.transport['reconnect_seconds']))
            raise

    def connected(self, argv, label):
        while True:
            try:
                return self.call(argv, label)
            except ConnectionError:
                time.sleep(self.transport['reconnect_seconds'])

    def rpc(self, operation, request, reconnect=True):
        payload = base64.b64encode(json.dumps(request, ensure_ascii=True).encode()).decode()
        argv = [self.py, '-B', self.package + '/cl286_truth.py']
        for name, value in zip(('freeze', 'freeze-sha', 'bindings', 'bindings-sha'), self.auth):
            argv += ['--' + name, value]
        argv += ['--transport-op', operation, '--request-json', payload]
        call = self.connected if reconnect else self.call
        rc, output = call(self.ssh + [shlex.join(argv)], operation)
        rows = [json.loads(line[len('CL286_RPC '):]) for line in output.splitlines() if line.startswith('CL286_RPC ')]
        if rc or len(rows) != 1:
            raise ValueError('remote ' + operation + ' failed: rc=' + str(rc) + '; ' + output[-1000:] + self.last_stderr[-3000:])
        return rows[0]


def acknowledge_snapshot(snapshot, connection, identity, log, initial_sha, desktop, evidence):
    roles = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]
    for index, item in enumerate(snapshot['receipts'], 1):
        envelope = item['receipt']
        if any(envelope.get(k) != v for k, v in identity.items()):
            raise ValueError('receipt belongs to another run/freeze/binding')
        role = 'PREFLIGHT' if identity['mode'] == 'preflight' else roles[index - 1] if index <= 15 else None
        if envelope['sequence'] != index or envelope['role'] != role or item['stem'] != '%03d_%s' % (index, role):
            raise ValueError('receipt sequence/role differs')
        payload = envelope['payload']
        raw = (json.dumps(payload, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
        if hashlib.sha256(raw).hexdigest() != envelope['payload_sha256']:
            raise ValueError('receipt payload digest differs')
        remote_ack = item['ack']
        keys = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode', 'sequence', 'role', 'payload_sha256')
        if remote_ack is not None and any(remote_ack.get(k) != envelope[k] for k in keys):
            raise ValueError('persisted remote acknowledgement identity differs')
        old_ack = remote_ack['acknowledgement'] if remote_ack is not None else None
        if identity['mode'] == 'preflight':
            current = inspect_journal(log)
            if current['sha256'] != initial_sha or payload.get('id') != identity['run_id']:
                raise ValueError('preflight journal changed or receipt id differs')
            ack = old_ack or dict(id=payload['id'], nonce=payload['nonce'], desktop_sha256=digest(desktop),
                                  desktop_checks_passed=True, **current)
            if (ack.get('id'), ack.get('nonce'), ack.get('sha256')) != (payload['id'], payload['nonce'], initial_sha):
                raise ValueError('persisted preflight acknowledgement differs')
            local_record(Path(evidence) / 'preflight_ack.json', ack)
        else:
            if payload.get('freeze_sha256') != identity['freeze_sha256'] or payload.get('source_sha256') != identity['bindings_sha256']:
                raise ValueError('access payload is not from this freeze/binding')
            ack = append_receipt(log, payload, idempotent=True, existing_ack=old_ack)
            local_record(Path(evidence) / (role + '.json'), ack)
        response = dict((k, envelope[k]) for k in keys)
        response['acknowledgement'] = ack
        proof = Path(evidence) / (item['stem'] + '.ack_confirmed.json')
        if remote_ack == response and proof.exists():
            if load(proof)['ack'] != response:
                raise ValueError('local acknowledgement proof differs')
            continue
        actual = connection.rpc('ack', dict(identity, stem=item['stem'], ack=response))
        body = (json.dumps(response, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
        if actual.get('ack') != response or actual.get('sha256') != hashlib.sha256(body).hexdigest():
            raise ValueError('acknowledgement was not durably confirmed')
        local_record(Path(evidence) / (item['stem'] + '.ack_confirmed.json'), dict(ack=response, sha256=actual['sha256']))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--freeze-sha', required=True)
    ap.add_argument('--bindings-sha', required=True)
    ap.add_argument('--remote-bindings', required=True)
    ap.add_argument('--preflight', action='store_true')
    action = ap.add_mutually_exclusive_group()
    action.add_argument('--attach')
    action.add_argument('--continue', dest='continue_id', help='truth continuation requires prior independent review')
    a = ap.parse_args(argv)
    task = Path(__file__).resolve().parent.parent
    cfg = load(Path(__file__).with_name('config.json'))
    ssh = desktop_environment(cfg)
    transport = cfg['transport']
    if set(transport) != {'poll_seconds', 'reconnect_seconds', 'ack_wait_hours', 'heartbeat_seconds'} or any(
            type(value) not in (int, float) or not math.isfinite(value) or value <= 0 for value in transport.values()):
        raise ValueError('invalid transport configuration')
    for name in ('PYTHONPATH', 'CL286_TRACE'):
        if os.environ.get(name):
            raise ValueError('test environment forbidden: ' + name)
    if 'sitecustomize' in sys.modules:
        raise ValueError('sitecustomize is forbidden')
    freeze = checked(task / 'CODE_FREEZE_CL286_AMENDMENT_04.md', a.freeze_sha)
    identity = json.loads(freeze.read_text(encoding='utf-8').split('\n\u0060\u0060\u0060json\n')[1].split('\n\u0060\u0060\u0060')[0])
    pkg_local = Path(__file__).resolve().parent
    manifest = load(checked(pkg_local / 'manifest.json', identity['manifest_sha256']))
    for name in ('cl286_controller.py', 'cl286_runtime.py', 'config.json'):
        checked(pkg_local / name, manifest[name])
    if not re.fullmatch('[0-9a-f]{64}', a.bindings_sha):
        raise ValueError('invalid dispatch binding digest')
    work = cfg['launch']['work']
    pkg = work + '/amendment04'
    py = cfg['launch']['python']
    log = task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'
    stamp = time.strftime('%Y%m%dT%H%M%S') + '-' + str(time.time_ns())
    reconnect_id = a.attach or a.continue_id
    if reconnect_id:
        if not re.fullmatch('[A-Za-z0-9_-]+', reconnect_id):
            raise ValueError('invalid attach/continue run id')
        a.preflight = a.preflight or reconnect_id != 'truth_run_01'
    run_id = reconnect_id or (stamp if a.preflight else 'truth_run_01')
    evidence = bounded_evidence(task, run_id, stamp, a.preflight, bool(reconnect_id))
    evidence.mkdir(parents=True, exist_ok=False)
    checked(pkg_local / 'cl286_preflight.py', manifest['cl286_preflight.py'])
    from cl286_preflight import desktop_checks
    with (preflight_log_guard(log, evidence) if a.preflight else contextlib.nullcontext()) as entry_snapshot:
        try:
            write_json(evidence / 'desktop.json', desktop_checks(cfg, evidence, log, task / 'REPORT_CL286.md',
                                                               query_power=a.preflight))
            if a.preflight:
                initial, original_bytes = entry_snapshot
                inspect_journal(log, data=original_bytes)
                initial['pending_checked'] = True
        except BaseException as exc:
            write_json(evidence / 'desktop_failure.json', dict(passed=False, error=str(exc), at=now()))
            if a.preflight:
                save_new(evidence / 'PREFLIGHT_REPORT_CL286.md', '# Preflight stopped on desktop\n\n' + str(exc) +
                         '\n\nRemote preflight not launched. Development H5 opens/gets: 0.\n')
            raise
        if not a.preflight:
            initial = inspect_journal(log, recover=True)
            write_json(evidence / 'access_start.json', initial)
        auth = (work + '/' + freeze.name, a.freeze_sha, a.remote_bindings, a.bindings_sha)
        connection = ShortConnections(ssh, py, pkg, auth, evidence, transport)
        rc, gpu = connection.connected(ssh + ['nvidia-smi'], 'nvidia-smi')
        save_new(evidence / 'gpu.txt', gpu)
        if rc:
            raise ValueError(f'nvidia-smi rc={rc}')
        identity = dict(run_id=run_id, freeze_sha256=a.freeze_sha, bindings_sha256=a.bindings_sha,
                        mode='preflight' if a.preflight else 'truth')
        remote_dir = work + ('/preflight_runs/' + run_id if a.preflight else '/truth_run_01')
        write_json(evidence / 'controller_session.json', dict(identity, at=now(), action='attach' if a.attach else 'continue' if a.continue_id else 'launch'))
        request = dict(identity, request=uuid.uuid4().hex, journal_sha256=initial['sha256'], **{'continue': bool(a.continue_id)})
        fetched = {}
        status = None
        startup_deadline = time.monotonic() + 60
        try:
            if reconnect_id:
                previous = connection.rpc('reconcile', identity)
                acknowledge_snapshot(previous, connection, identity, log, initial['sha256'], evidence / 'desktop.json', evidence)
                if a.continue_id and previous.get('state') in ('running', 'starting'):
                    raise ValueError('cannot continue while the original run is alive or starting; published accesses reconciled')
            if not a.attach:
                try:
                    connection.rpc('launch', request, reconnect=False)
                except ConnectionError:
                    # The launch may already have happened. Only poll this ID; never resubmit a start.
                    time.sleep(transport['reconnect_seconds'])
            while True:
                status = connection.rpc('poll', identity)
                if status.get('state') == 'exited':
                    status = connection.rpc('reconcile', identity)
                if any(status.get(k) != v for k, v in identity.items()):
                    raise ValueError('remote run identity differs')
                launch = status.get('launch')
                if not a.attach and (launch is None or launch.get('request') != request['request']):
                    # A continue launch can still expose the prior generation's terminal record.
                    # Wait for this request's process before accepting any launch or completion.
                    if status['state'] == 'absent' or time.monotonic() >= startup_deadline:
                        raise ValueError('requested launch did not publish its launch record')
                    time.sleep(transport['poll_seconds'])
                    continue
                if launch is not None:
                    if any(launch.get(k) != v for k, v in identity.items()):
                        raise ValueError('launch identity differs')
                    if a.preflight and launch.get('journal_sha256') != initial['sha256']:
                        raise ValueError('authoritative journal differs from original launch')
                    local_record(evidence / 'remote_launch.json', launch)
                heartbeat = status.get('heartbeat')
                if heartbeat is not None and any(heartbeat.get(k) != v for k, v in identity.items()):
                    raise ValueError('heartbeat identity differs')
                acknowledge_snapshot(status, connection, identity, log, initial['sha256'], evidence / 'desktop.json', evidence)
                if status.get('terminal') is not None:
                    rc = status['terminal']['rc']
                    break
                if status['state'] in ('absent', 'exited') or status['state'] == 'starting' and time.monotonic() >= startup_deadline:
                    rc = 1
                    break
                time.sleep(transport['poll_seconds'])
            write_json(evidence / 'remote_final_status.json', status)
            fetched = fetch_reports(ssh, py, remote_dir, evidence, a.preflight,
                                    runner=lambda argv, unused, label: connection.connected(argv, label))
            expected_report = 'PREFLIGHT_REPORT_CL286.md' if a.preflight else 'REPORT_CL286.md'
            if status.get('terminal') is None:
                complete = False
                if expected_report in fetched:
                    body = (evidence / expected_report).read_text(encoding='utf-8')
                    complete = json.loads(body.split('\n\n', 1)[1]).get('passed') is True if a.preflight else True
                rc = 0 if complete else 1
                if not complete:
                    save_new(evidence / 'CONTROLLER_STOP_REPORT.md', '# CL286 controller stopped\n\nRemote process is absent without a completed report. Evidence retained; no new process or role opened.\n')
            if not a.preflight and rc == 0 and 'REPORT_CL286.md' in fetched:
                appended = append_success(task / 'REPORT_CL286.md', (evidence / 'REPORT_CL286.md').read_bytes())
                write_json(evidence / 'publication.json', dict(appended=appended, sha256=fetched['REPORT_CL286.md']))
            return rc
        except BaseException as exc:
            if not (evidence / 'CONTROLLER_STOP_REPORT.md').exists():
                save_new(evidence / 'CONTROLLER_STOP_REPORT.md', '# CL286 controller stopped\n\n' + str(exc) + '\nRemote process was not signalled.\n')
            raise



if __name__ == '__main__':
    sys.exit(main())
