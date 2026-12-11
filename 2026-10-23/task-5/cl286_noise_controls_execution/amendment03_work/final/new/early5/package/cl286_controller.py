"""Desktop owner of the access log and local report for a separately dispatched truth run."""
import argparse
import contextlib
import ctypes
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
import threading
import base64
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


def append_receipt(path, receipt):
    with exclusive_writer(path) as stream:
        previous = stream.read()
        before = hashlib.sha256(previous).hexdigest()
        number = last_number(previous) + 1
        key = f"CL286-amendment03/{receipt['freeze_sha256']}/{receipt['role']}"
        if key.encode() in previous:
            raise ValueError(f'duplicate access receipt {key}')
        entry = (f"\n## 第 {number} 条（CL286 修订 03，{receipt['role']}，{receipt['seed']}）\n\n"
                 f"{key}\n\n上条 {number-1}，追加前 SHA-256 {before}。\n\n"
                 + receipt_text(receipt) + '\n\nJSON 回执原文：\n'
                 + json.dumps(receipt, ensure_ascii=False, sort_keys=True) + '\n').encode('utf-8')
        stream.write(entry)
        stream.flush()
        os.fsync(stream.fileno())
        return {'role': receipt['role'], 'number': number, 'before_sha256': before,
                'after_sha256': hashlib.sha256(previous + entry).hexdigest(), 'local_time': now()}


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
        f"- 修订 03 冻结：{r.get('freeze_path')}；SHA-256 {r.get('freeze_sha256')}；签署时间 {r.get('freeze_signed_at')}。",
        f"读取路径：241，{r.get('driver_path')}；驱动 SHA-256 {r.get('driver_sha256')}。",
        f"H5Truth({r.get('split')!r}, {r.get('h5_path')!r}, {r.get('cache')!r}, 'scoring', unlock)。",
        f"unlock：{r.get('unlock')}；SHA-256 {r.get('unlock_sha256')}。check_split 返回：{j(r.get('truth_gate'))}。",
        f"H5 期望 SHA-256：{r.get('expected_h5_sha256')}；实测：{r.get('observed_h5_sha256', '本角色不重复核验；以 A1 为准或尚未取得')}。",
        f"本角色输入路径与 SHA：{j(r.get('inputs', {}))}；绑定文件 SHA-256 {r.get('source_sha256')}。",
        '读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。',
        f"计划打开 1 次、逐窗 get 一次，共 {r.get('planned_windows')} 窗；实际打开 {r.get('opens')} 次、尝试 get {r.get('gets')} 次、成功唯一窗口 {r.get('unique_windows')}、关闭 {r.get('closes')} 次。",
        '产物：' + ('无文件，聚合量只进最终报告。' if role.startswith('A') else j(r.get('products', {}))),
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


def fetch_reports(ssh, remote_py, remote_dir, evidence, preflight=False):
    names = ['PREFLIGHT_REPORT_CL286.md'] if preflight else ['REPORT_CL286.md', 'STOP_REPORT_CL286.md']
    script = ("import pathlib,subprocess,json,base64,sys; root=pathlib.Path(sys.argv[1]); out=[]\n"
              "for name in sys.argv[2:]:\n"
              " p=root/name\n"
              " if p.is_file():\n"
              "  sha=subprocess.check_output(['sha256sum','--',str(p)],text=True).split()[0]\n"
              "  out.append(dict(name=name,sha256=sha,body=base64.b64encode(p.read_bytes()).decode('ascii')))\n"
              "print('CL286_FILES '+json.dumps(out))")
    rc, output = stream_command(ssh + [shlex.join([remote_py, '-B', '-c', script, remote_dir] + names)], evidence, 'fetch')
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
    marker = ('\n<!-- CL286 amendment03 report ' + sha + ' -->\n').encode()
    section = marker + body + b'\n<!-- /CL286 amendment03 report -->\n'
    with exclusive_writer(path) as stream:
        prior = stream.read()
        if section in prior:
            return False
        if marker in prior:
            raise ValueError('partial prior report append; reconcile without rerunning truth')
        if b'<!-- CL286 amendment03 report ' in prior:
            raise ValueError('a different amendment03 success section already exists; reconcile without append')
        stream.write(section)
        stream.flush()
        os.fsync(stream.fileno())
    return True


def inspect_journal(path):
    with exclusive_writer(path) as stream:
        data = stream.read()
    return dict(last=last_number(data), sha256=hashlib.sha256(data).hexdigest(), at=now())


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--freeze-sha', required=True)
    ap.add_argument('--bindings-sha', required=True)
    ap.add_argument('--remote-bindings', required=True)
    ap.add_argument('--preflight', action='store_true')
    a = ap.parse_args(argv)
    task = Path(__file__).resolve().parent.parent
    cfg = load(Path(__file__).with_name('config.json'))
    ssh = desktop_environment(cfg)
    for name in ('PYTHONPATH', 'CL286_TRACE'):
        if os.environ.get(name):
            raise ValueError('test environment forbidden: ' + name)
    if 'sitecustomize' in sys.modules:
        raise ValueError('sitecustomize is forbidden')
    freeze = checked(task / 'CODE_FREEZE_CL286_AMENDMENT_03.md', a.freeze_sha)
    identity = json.loads(freeze.read_text(encoding='utf-8').split('\n\u0060\u0060\u0060json\n')[1].split('\n\u0060\u0060\u0060')[0])
    pkg_local = Path(__file__).resolve().parent
    manifest = load(checked(pkg_local / 'manifest.json', identity['manifest_sha256']))
    for name in ('cl286_controller.py', 'cl286_runtime.py', 'config.json'):
        checked(pkg_local / name, manifest[name])
    if not re.fullmatch('[0-9a-f]{64}', a.bindings_sha):
        raise ValueError('invalid dispatch binding digest')
    work = cfg['launch']['work']
    pkg = work + '/amendment03'
    py = cfg['launch']['python']
    log = task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'
    stamp = time.strftime('%Y%m%dT%H%M%S') + '-' + str(time.time_ns())
    evidence = task / 'preflight_runs' / stamp if a.preflight else task / 'truth_run_01'
    evidence.mkdir(parents=a.preflight, exist_ok=False)
    checked(pkg_local / 'cl286_preflight.py', manifest['cl286_preflight.py'])
    from cl286_preflight import desktop_checks
    try:
        write_json(evidence / 'desktop.json', desktop_checks(cfg, evidence, log, task / 'REPORT_CL286.md',
                                                           query_power=a.preflight))
    except BaseException as exc:
        write_json(evidence / 'desktop_failure.json', dict(passed=False, error=str(exc), at=now()))
        if a.preflight:
            save_new(evidence / 'PREFLIGHT_REPORT_CL286.md', '# Preflight stopped on desktop\n\n' + str(exc) +
                     '\n\nRemote preflight not launched. Development H5 opens/gets: 0.\n')
        raise
    initial = inspect_journal(log)
    write_json(evidence / 'access_start.json', initial)
    rc, gpu = stream_command(ssh + ['nvidia-smi'], evidence, 'nvidia-smi')
    save_new(evidence / 'gpu.txt', gpu)
    if rc:
        raise ValueError(f'nvidia-smi rc={rc}')
    args = [py, '-B', pkg + '/cl286_truth.py', '--freeze', work + '/' + freeze.name, '--freeze-sha', a.freeze_sha,
            '--bindings', a.remote_bindings, '--bindings-sha', a.bindings_sha]
    if a.preflight:
        args += ['--preflight', '--preflight-id', stamp]
    prefix = 'CL286_PREFLIGHT ' if a.preflight else 'CL286_ACCESS '
    def reply(line):
        if not line.startswith(prefix):
            return None
        receipt = json.loads(line[len(prefix):])
        if a.preflight:
            current = inspect_journal(log)
            if current['sha256'] != initial['sha256'] or receipt.get('id') != stamp:
                raise ValueError('preflight journal changed or receipt id mismatch')
            ack = dict(id=stamp, nonce=receipt['nonce'], desktop_sha256=digest(evidence / 'desktop.json'),
                       desktop_checks_passed=True, **current)
            write_json(evidence / 'preflight_ack.json', ack)
        else:
            ack = append_receipt(log, receipt)
            write_json(evidence / (receipt['role'] + '.json'), ack)
        return ack
    remote_dir = work + ('/preflight_runs/' + stamp if a.preflight else '/truth_run_01')
    command = shlex.join(args)
    if a.preflight:
        command = 'env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 19 ' + command
    try:
        rc, output = stream_command(ssh + [command], evidence, 'run', reply)
        save_new(evidence / 'stdout.txt', output)
    finally:
        try:
            fetched = fetch_reports(ssh, py, remote_dir, evidence, a.preflight)
        finally:
            if a.preflight:
                final = inspect_journal(log)
                write_json(evidence / 'access_end.json', final)
                if final['sha256'] != initial['sha256']:
                    raise ValueError('preflight changed authoritative access log')
    if 'REPORT_CL286.md' in fetched and 'STOP_REPORT_CL286.md' not in fetched:
        appended = append_success(task / 'REPORT_CL286.md', (evidence / 'REPORT_CL286.md').read_bytes())
        write_json(evidence / 'publication.json', dict(appended=appended, sha256=fetched['REPORT_CL286.md']))
    return rc if rc else (0 if ('PREFLIGHT_REPORT_CL286.md' if a.preflight else 'REPORT_CL286.md') in fetched else 1)


if __name__ == '__main__':
    sys.exit(main())
