"""Offline boundary. Run the unmodified wrapper with only inert local transport.
No SSH executable, helper, shell, account log, network or production data is used.
"""
import sys, subprocess, pathlib, runpy, json, os
from unittest.mock import patch
here=pathlib.Path(__file__).resolve().parent
fixture=here/'unrelated'
wrapper=fixture/'sandbox'/'ssh_log.py'
script=fixture/'ACK28_once.sh'
inert=b'nvidia-smi --help >/dev/null || exit 68\n# OFFLINE ONLY, NON-EXECUTABLE EXAMPLE\n'
child=[sys.executable,'-IB','-c',
       'import sys,json; b=sys.stdin.buffer.read(); assert b.endswith(b"EXAMPLE\\n"); sys.stdout.buffer.write(json.dumps({str(s):"HISTORICAL_ACK_MATCH" for s in (20261006,20261007,20261008)},sort_keys=True).encode("ascii")+b"\\n")']
def trap(event,args):
    if event=='subprocess.Popen':
        if args[0]!=child[0] or args[1] not in (child,subprocess.list2cmdline(child)):raise RuntimeError('nonlocal-child')
    if event in ('os.system','socket.connect','socket.bind','socket.getaddrinfo','os.startfile'):raise RuntimeError('not-local')
sys.addaudithook(trap)
launch=subprocess.run
def substitute(cmd,**kwargs):
    if not (cmd[0]=='ssh' and cmd[-1]=='bash --noprofile --norc -s' and
            kwargs['input']==inert and kwargs['timeout']==160 and
            kwargs['capture_output'] and 'BatchMode=yes' in cmd and 'StrictHostKeyChecking=yes' in cmd):
        raise RuntimeError('transport-shape')
    # Verify creation-time custody before there would have been any transport.
    import ctypes
    raw=(here.parent/'custody_engineering_am28_01'/'custody28.py').read_bytes()
    import hashlib,types
    if hashlib.sha256(raw).hexdigest()!='e125f67df87235188fff5943fcf7b48996c053e0676693d7d60acf985cdfed88':raise RuntimeError('guard')
    guard=types.ModuleType('guard')
    exec(compile(raw,'<same-original-guard>','exec'),guard.__dict__)
    with guard.Locked(fixture) as lock:
        leaf=fixture/'sandbox'/'ssh_log'/('0001_'+sys.argv[1])
        lock.chain(leaf)
        guard.require(lock.read(leaf/'request.txt',1024)==inert.replace(b'\n',os.linesep.encode('ascii')),'at-creation')
        guard.require(not os.path.lexists(leaf.parent/'index.jsonl'),'before-index')
    return launch(child,executable=child[0],input=inert,capture_output=True,check=False,timeout=30)
if __name__=='__main__':
    if len(sys.argv)!=7 or pathlib.Path(sys.argv[3])!=script or sys.argv[2]!='--script' or sys.argv[4:6]!=['--timeout','160'] or sys.argv[6]!='OFFLINE': raise RuntimeError('invalid-fixture')
    sys.argv=[str(wrapper)]+sys.argv[1:6]
    with patch.object(subprocess,'run',substitute):
        runpy.run_path(str(wrapper),run_name='__main__')
