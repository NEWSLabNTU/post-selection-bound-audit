set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'T1_ADMIN_ONLY'
"""One administrative snapshot. No reader, table, log, exit call, sleep or mutation."""
import hashlib, json, os, pwd, socket, stat, sys, time
from pathlib import Path
sys.excepthook = lambda *args: sys.stderr.write('T1 administrative evidence unknown\n')
root = Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1')
attempt = 'DenseTNT-CL1330-T1-a01'
tag = '5bfdc438eac2dbf6c868c945b7b34287e60940d311f80c1e84d71ad85806fc49'
detach = '72bb738a71d43a4c07e4300db6d01438c03435e7088706be64f031c2bd7c554b'
reader = '78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658'
pid, parent, tick = 2704514, 2704511, 44988465
def need(ok):
    if not ok:
        raise ValueError('unknown')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def wire(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()
def directory(p):
    s = p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and s.st_uid==os.getuid())
def marker(name):
    p = root/name
    directory(p.parent)
    directory(p.with_name(p.name+'.done'))
    s = p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1)
    need(stat.S_IMODE(s.st_mode)==0o600 and 0<s.st_size<=65536)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.path.samestat(os.fstat(f.fileno()),s))
        b = f.read(s.st_size+1)
    need(len(b)==s.st_size and os.path.samestat(s,p.lstat()))
    obj = json.loads(b)
    need(wire(obj)==b)
    return obj,sha(b)
need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode)
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
need(pwd.getpwuid(os.getuid()).pw_name=='thsxw')
need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66')
need(time.time()<1798043981)
directory(root)
need(stat.S_IMODE(root.stat().st_mode)==0o700)
spawn,sp = marker('spawn')
exe = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
arg = sha(wire([exe,'-IB',str(root/'code/worker24.py'),'241',tag]))
need(spawn==dict(pid=pid,outer=parent,event=tag,argv=arg))
handoff,hh = marker('cpu-independent')
need(hh==detach and handoff['pid']==pid and handoff['reader']==reader)
out = dict(attempt=attempt,session=tag,pid=pid,outer_pid=parent,spawn_sha=sp,detach_sha=hh)
if not os.path.lexists(root/'outer.done'):
    proc = Path('/proc')/str(pid)
    def live():
        q = (proc/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(q[0] in (b'R',b'S',b'D') and int(q[1])==parent and int(q[19])==tick)
    live()
    peak, = [s.split()[1:] for s in (proc/'status').read_text().splitlines() if s.startswith('VmHWM:')]
    need(peak[1:]==['kB'] and int(peak[0])>0)
    elapsed = time.clock_gettime_ns(time.CLOCK_BOOTTIME)-tick*10**9//os.sysconf('SC_CLK_TCK')
    live()
    need(elapsed>0 and not os.path.lexists(root/'outer.done'))
    out.update(state='active',tick=tick,elapsed_ns=elapsed,peak_kib=int(peak[0]))
else:
    x,h = marker('outer')
    need(set(x)==set('pid outer argv event rc returned when maxrss_kib elapsed_ns user_s system_s'.split()))
    need(all(x[k]==v for k,v in spawn.items()) and type(x['rc']) is int)
    need(x['when']>handoff['at'] and min(x['maxrss_kib'],x['elapsed_ns'])>0)
    need(min(x['user_s'],x['system_s'])>=0)
    out.update(outer_exit=x,exit_sha=h)
    if x['rc']==0:
        need(not any(os.path.lexists(root/n) for n in ('fault','leg-fault','terminal-fault-t1')))
        ret,rh = marker('returned')
        done,ch = marker('reader-journal/complete')
        need(rh==x['returned'] and ret['parent']==pid and ret['stage']=='241' and ret['release'] is False)
        need(ret['receipt']==ch and done['stage']=='complete' and done['attempt']==attempt)
        need(done['grant']==reader and done['previous']==done['body']['supplement'])
        out.update(state='outer_zero',returned=rh,complete_sha=ch)
    else:
        fault,fh = marker('terminal-fault-t1')
        need(x['returned'] is None and fault['attempt']==attempt and fault['host']=='241')
        need(fault['outer_sha']==h and all(fault[k]==x[k] for k in
             ('event','pid','outer','rc','elapsed_ns','maxrss_kib')))
        out.update(state='outer_failed',terminal_fault_sha=fh)
journal = root/'reader-journal'
directory(journal)
def present(name):
    try:
        st = (journal/(name+'.done')).lstat()
    except FileNotFoundError:
        return False
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid())
    return True
out['done'] = {op+'-'+seed:present(op+'-'+seed) for seed in ('20261006','20261007','20261008') for op in ('reserve','closed')}
out['at_ns'] = time.time_ns()
print('T1_ADMIN_STATUS',wire(out).decode())
T1_ADMIN_ONLY
