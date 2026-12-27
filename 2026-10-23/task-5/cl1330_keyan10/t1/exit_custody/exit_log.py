"""CL131 phase B SSH wrapper: every remote call is logged (request, stdout, stderr, rc, SHA).
usage: python ssh_log.py HOST (--cmd CMD | --script FILE) [--timeout S]
Refuses sudo / kill / pkill / killall / reboot / systemctl / nvidia-smi admin flags and any rm outside the CL131 dirs.
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, sys

import sys,os,hashlib,time
from pathlib import Path
sys.excepthook=lambda *exc:sys.stderr.write('PC HOLD\n')
SAFE=Path('D:\\Codex\\2026-10-23\\task-5\\cl1330_keyan10\\t1\\exit_custody')
def require(b):
    if not b:raise RuntimeError('PC HOLD')
def pinned_local(p,h):require(hashlib.sha256(p.read_bytes()).hexdigest()==h)
require(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and Path.cwd()==Path('D:\\Codex\\2026-10-23\\task-5'))
require(Path(__file__).parent==SAFE==SAFE.resolve(strict=True))
pinned_local(SAFE/'owner_only.py','25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
sys.path.insert(0,str(SAFE))
import owner_only as acl
acl.identity()
for p in (SAFE/'owner_only.py',Path(__file__)):acl.existing(p,False)
pinned_local(Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\outer30_r2\\pc24.py'),'17242be6c21578e5d41d493c125b14fced12e4b923b5da36cfef1f7a7a4b09db')
pinned_local(Path('D:\\Codex\\2026-10-23\\task-5\\cl131_post_seed2_tools\\phase_b\\ssh_log.py'),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
EV=Path('D:\\Codex\\2026-10-23\\task-5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\event30')
def local_order():
    require(time.time()<1798043981)
    for f,h in [('issue','8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8'),('permit','7a699f28497f54088565eb8421e9cc272eae24f285d4aa5f6e7eb02a65c916cc'),('stage241','5bfdc438eac2dbf6c868c945b7b34287e60940d311f80c1e84d71ad85806fc49')]:
        p=EV/(f+'.json')
        acl.existing(p,False)
        pinned_local(p,h)
    for n in ('exit241.json','exit241.sent'):require(not os.path.lexists(EV/n))
HERE = pathlib.Path('D:\\Codex\\2026-10-23\\task-5\\cl131_post_seed2_tools\\phase_b')
LOG = HERE / 'ssh_log'
HOSTS = {'10.4.42.241', '10.4.42.243'}
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")
ALLOWED_RM = ('/home/thsxw/cl131/', '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    require(sys.argv[1:]==['10.4.42.241','--script',str(EV/'exit241.sh'),'--timeout','160'])
    local_order()
    acl.hold(EV)
    acl.private(EV,True)
    acl.private(EV/'exit241.sh',False)
    pinned_local(EV/'exit241.sh','e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')
    acl.hold(LOG)
    acl.existing(LOG/'index.jsonl',False)
    ap = argparse.ArgumentParser()
    ap.add_argument('host')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--cmd')
    g.add_argument('--script')
    ap.add_argument('--timeout', type=int, default=3600)
    ap.add_argument('--allow-term-own', action='store_true', help='permit only `kill -TERM "$p"` (own process, user-approved)')
    a = ap.parse_args()
    if a.host not in HOSTS:
        print('REFUSED host'); return 2
    if a.cmd is not None:
        text, data, remote = a.cmd, None, a.cmd
    else:
        data = pathlib.Path(a.script).read_bytes(); text = data.decode('utf-8', 'replace'); remote = 'bash --noprofile --norc -s'
    checked = re.sub(r'kill -TERM "\$p"', '', text) if a.allow_term_own else text
    if DENY.search(checked):
        print('REFUSED: denied word'); return 2
    for m in RM.findall(text):
        if not all(any(t.startswith(p) for p in ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
            print('REFUSED: rm outside CL131 dirs: %s' % m); return 2
    require(hashlib.sha256(data).hexdigest()=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')
    with (EV/'exit241.sent').open('xb') as sent:
        sent.write(hashlib.sha256(data).hexdigest().encode('ascii'))
        sent.flush()
        os.fsync(sent.fileno())
    acl.private(EV/'exit241.sent',False)
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / ('%04d_%s' % (n, a.host))
    acl.protect(d,fresh=True)
    (d / 'request.txt').write_text(text, encoding='utf-8')
    acl.private(d/'request.txt',False)
    require({p.name for p in d.iterdir()}=={'request.txt'})
    acl.private(EV,True)
    acl.private(d,True)
    cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15',
           '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@' + a.host, remote]
    meta = {'n': n, 'host': a.host, 'start': now(), 'request_sha256': hashlib.sha256(text.encode()).hexdigest()}
    try:
        p = subprocess.run(cmd, input=data, stdin=None if data is not None else subprocess.DEVNULL, capture_output=True, timeout=a.timeout)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = 'timeout', e.stdout or b'', e.stderr or b''
    meta.update(end=now(), rc=rc, stdout_sha256=hashlib.sha256(so).hexdigest(), stderr_sha256=hashlib.sha256(se).hexdigest())
    (d / 'stdout.txt').write_bytes(so); (d / 'stderr.txt').write_bytes(se)
    (d / 'meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
    with open(LOG / 'index.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(meta) + '\n')
    for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):acl.private(d/name,False)
    print('\n[ssh_log] #%d host=%s rc=%s' % (n, a.host, rc))
    return 0


if __name__ == '__main__':
    sys.exit(main())
