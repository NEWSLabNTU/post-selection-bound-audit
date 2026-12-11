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
from pathlib import Path

from cl286_runtime import checked, digest, now, save_new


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
        key = f"CL286-amendment01/{receipt['freeze_sha256']}/{receipt['role']}"
        if key.encode() in previous:
            raise ValueError(f'duplicate access receipt {key}')
        entry = (f"\n## 第 {number} 条（CL286 修订 01，{receipt['role']}，{receipt['seed']}）\n\n"
                 f"{key}\n\n上条 {number-1}，追加前 SHA-256 {before}。\n\n"
                 + json.dumps(receipt, ensure_ascii=False, sort_keys=True) +
                 '\n\n读取 ego 的 center_gt_trajs 与 center_gt_trajs_mask。仅内存使用。追加时汇总尚未查看。\n').encode()
        stream.write(entry)
        stream.flush()
        os.fsync(stream.fileno())
        return {'role': receipt['role'], 'number': number, 'before_sha256': before,
                'after_sha256': hashlib.sha256(previous + entry).hexdigest(), 'local_time': now()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--freeze-sha', required=True)
    ap.add_argument('--bindings-sha', required=True)
    ap.add_argument('--remote-bindings', required=True)
    a = ap.parse_args()
    task = Path(__file__).resolve().parent.parent
    freeze = checked(task / 'CODE_FREEZE_CL286_AMENDMENT_01.md', a.freeze_sha)
    if not re.fullmatch('[0-9a-f]{64}', a.bindings_sha):
        raise ValueError('invalid dispatch binding digest')
    target = 'thsxw@10.4.42.241'
    ssh = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'PreferredAuthentications=publickey', target]
    work = '/home/thsxw/cl131/cl286_noise_controls_execution'
    pkg = work + '/amendment01'
    py = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
    log = task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'
    evidence = task / 'truth_run_01'
    evidence.mkdir()
    initial = log.read_bytes()
    save_new(evidence / 'access_start.json', json.dumps({'at': now(), 'last': last_number(initial),
             'sha256': hashlib.sha256(initial).hexdigest()}))
    subprocess.run(ssh + ['nvidia-smi'], check=True)
    args = [py, '-B', pkg + '/cl286_truth.py', '--freeze', work + '/' + freeze.name, '--freeze-sha', a.freeze_sha,
            '--bindings', a.remote_bindings, '--bindings-sha', a.bindings_sha]
    with subprocess.Popen(ssh + [shlex.join(args)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                          encoding='utf-8') as child:
        for line in child.stdout:
            if line.startswith('CL286_ACCESS '):
                receipt = json.loads(line[len('CL286_ACCESS '):])
                ack = append_receipt(log, receipt)
                save_new(evidence / (receipt['role'] + '.json'), json.dumps(ack))
                child.stdin.write(json.dumps(ack) + '\n')
                child.stdin.flush()
        rc = child.wait()
    title = 'STOP_REPORT_CL286.md' if rc else 'REPORT_CL286.md'
    remote = work + '/truth_run_01/' + title
    result = subprocess.check_output(ssh + ['cat ' + shlex.quote(remote)])
    local = evidence / title
    save_new(local, result.decode('utf-8'))
    if not rc:
        with (task / title).open('ab') as out:
            out.write(b'\n' + result)
    return rc


if __name__ == '__main__':
    sys.exit(main())
