"""Strict bindings and append-only execution evidence; no ledger mutations."""
from __future__ import annotations
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import threading
from pathlib import Path


class Rejected(RuntimeError):
    pass


ACCOUNTING = None


def configure_accounting(value):
    global ACCOUNTING
    ACCOUNTING = value


def write_bytes_new(path, payload):
    if ACCOUNTING is not None:
        return ACCOUNTING.store(path,payload)
    with Path(path).open('xb') as f:f.write(payload)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def write_new(path, value):
    write_bytes_new(path,(json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode())


def binding(path):
    return {'path': str(Path(path).resolve()), 'sha256': sha(path)}


def read_bound(blob, relocations=None):
    path = Path((relocations or {}).get(blob['sha256'], blob['path']))
    if path.is_symlink() or not path.is_file() or sha(path) != blob['sha256']:
        raise Rejected('missing/changed bound file: ' + str(path))
    return path.resolve()


def load_bound(blob, relocations=None):
    return json.loads(read_bound(blob, relocations).read_text(encoding='utf-8'))


def load_module(blob, name):
    path = read_bound(blob)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def under(path, root):
    path, root = Path(path).resolve(), Path(root).resolve()
    if root not in path.parents:
        raise Rejected('path must be strictly inside namespace: ' + str(path))
    return path


def proc_start(pid):
    if os.name != 'posix':
        return {'status': 'NOT_AVAILABLE_NON_LINUX', 'start_ticks': None}
    try:
        raw = Path('/proc') / str(pid) / 'stat'
        # comm can contain spaces and parentheses; split after final closing ')'.
        fields = raw.read_text().rsplit(')', 1)[1].split()
        return {'status': 'OBSERVED', 'start_ticks': int(fields[19])}
    except FileNotFoundError:
        return {'status': 'ALREADY_EXITED_BEFORE_OBSERVATION', 'start_ticks': None}


def invoke(component, request, work, label):
    """Exactly one synchronous subprocess. Timeout never silently kills/retries."""
    work = Path(work)
    entry = read_bound(component['entry'])
    for item in component.get('support_files', []):
        read_bound(item)
    req, result = work / (label + '.request.json'), work / (label + '.result.json')
    write_new(req, request)
    if result.exists():
        raise Rejected('result path already exists')
    argv = [component['python'], '-B', str(entry), '--request', str(req),
            '--request-sha256', sha(req), '--result', str(result)]
    env = dict(os.environ)
    env.update({'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
                'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1', 'PYTHONDONTWRITEBYTECODE': '1'})
    exit_code, stdout, stderr = run_captured(argv,component['timeout_seconds'],work,label,env,sha(req))
    if exit_code != 0:
        raise Rejected(label + ' exited ' + str(exit_code))
    if component.get('result_transport') == 'stdout_json':
        doc=json.loads(stdout.decode())
        write_new(result,doc)
    else:
        doc = load_bound(binding(result))
    if doc.get('request_sha256') != sha(req):
        raise Rejected(label + ' result/request mismatch')
    for key in ('plan_sha256', 'batch_id'):
        if doc.get(key) != request[key]:
            raise Rejected(label + ' result/' + key + ' mismatch')
    if doc.get('status') != 'PASS':
        raise Rejected(label + ' returned non-PASS')
    return doc, binding(result)


def run_captured(argv, timeout, work, label, env=None, request_sha=None):
    """Bounded pipe capture, with identity persisted before child begins writing."""
    work=Path(work); cap=33554432
    barrier=Path(__file__).with_name('launch_barrier.py')
    child=subprocess.Popen([argv[0],'-B',str(barrier),json.dumps(argv)],cwd=str(work),env=env,
                           stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    identity={'pid':child.pid,**proc_start(child.pid),'argv':argv,'barrier_sha256':sha(barrier),
              'request_sha256':request_sha,'started_unix_ns':time.time_ns()}
    try:write_new(work/(label+'.launch.json'),identity)
    except BaseException:
        child.stdin.close()  # barrier exits without executing target
        child.wait(timeout=10)
        raise
    captures=[bytearray(),bytearray()];overflow=[False,False]
    def drain(stream,index):
        while True:
            chunk=stream.read(8192)
            if not chunk:break
            room=cap-len(captures[index])
            captures[index].extend(chunk[:max(room,0)])
            if len(chunk)>room:overflow[index]=True
    readers=[threading.Thread(target=drain,args=(s,i),daemon=True) for i,s in enumerate((child.stdout,child.stderr))]
    for t in readers:t.start()
    child.stdin.write(b'G');child.stdin.flush();child.stdin.close()
    try:code=child.wait(timeout=int(timeout))
    except subprocess.TimeoutExpired:
        # Do not retry or launch a next batch. This exact child can still write.
        write_new(work/(label+'.exit.json'),{'timed_out':True,'pid':child.pid,
                  'original_start_identity':identity,'retry':False,'outcome':'CHILD_MAY_STILL_BE_WRITING_STOP_AND_INSPECT'})
        raise Rejected(label+' timeout; no retry; child may still be running')
    for t in readers:t.join(timeout=5)
    if any(t.is_alive() for t in readers):raise Rejected('descendant still holds stdout/stderr; stop')
    out,err=map(bytes,captures)
    write_bytes_new(work/(label+'.stdout'),out);write_bytes_new(work/(label+'.stderr'),err)
    write_new(work/(label+'.exit.json'),{'exit_code':code,'timed_out':False,'overflow':overflow,
              'finished_unix_ns':time.time_ns(),'retry':False})
    if any(overflow):raise Rejected('outer logs exceeded 32 MiB bound; retained prefix, no continuation')
    return code,out,err
