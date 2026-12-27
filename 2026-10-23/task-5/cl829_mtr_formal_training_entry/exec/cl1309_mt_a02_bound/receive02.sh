set -- 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86 f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c 2065 45501587 223947 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(readlink -f "$D")" = "$D"
test "$#" = 6
"$PY" -IB - "$@" <<'PYEND'
import json,os,hashlib,stat,sys,re
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
pkg,rel,dev,ino,pid,chain=sys.argv[1:]
phases=set('bootstrap identity package probe authority metadata release_recheck reservation output_dir path_recheck mount_plan spawn child_wait exit_write mount_or_exec child_setup worker protocol code_recheck closure done launcher_spawn launcher_wait no_status'.split())
handoffs={'none','no_entry','entered','bound','invalid'}
def need(ok):
    if not ok:raise ValueError('hold')
def digest(d):return type(d) is str and bool(re.fullmatch('[a-f0-9]{64}',d))
def number(v):return type(v) is int and v>0
def status(v):return v is None or (type(v) is int and -255<=v<=255)
def read(name):
    p=root/(name+'.json')
    try:s=p.lstat()
    except FileNotFoundError:return None,None
    need(stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and s.st_nlink==1 and s.st_size<=8192)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:b=f.read(8193)
    d=hashlib.sha256(b).hexdigest()
    print(name,len(b),d)
    if not b:
        print('EMPTY_RECEIPT',name)
        return {},d
    try:v=json.loads(b)
    except (ValueError,UnicodeError):
        print('INVALID_RECEIPT',name)
        return {},d
    need(type(v) is dict)
    return v,d
def collect():
    need(digest(pkg) and digest(rel))
    s=root.lstat()
    need((s.st_dev,s.st_ino,s.st_uid)==(int(dev),int(ino),1000090) and stat.S_ISDIR(s.st_mode))
    r,d=read('release')
    need(pkg=='28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86' and digest(chain) and r['chain_sha256']==chain)
    need(r['owner']=='0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b' and r['request']=='b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7')
    need(r['science']=='5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a' and r['physical']=='7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358')
    need(d==rel and r['package']==pkg and r['run']=='MT-CL1308-a02' and r['role']=='origin')
    need(r['scope']=='25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05')
    # Parent is published last. A concurrent or incomplete snapshot cannot close.
    p,_=read('PARENT')
    pre,_=read('PRECHECK')
    a,x=read('START')
    e,y=read('EXIT')
    hold,_=read('HOLD')
    c,z=read('CLOSED')
    if pre:
        counts=pre['counts']
        need(pre['scope']==r['scope'] and set(counts)<=set('ok missing link path permission type empty alias metadata mapping writable'.split()))
        need(all(number(i) for i in counts.values()) and sum(counts.values())==407)
        print('metadata',counts)
    if a:
        need(a['run']==r['run'] and a['scope']==r['scope'] and a['role']=='origin' and a['host']=='newslab-server-241')
        need(a['package']==pkg and a['release']==rel and a['physical']=='7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358' and digest(a['metadata']) and number(a['time_ns']))
        print('start_ns',a['time_ns'])
    if e:
        need(a and e['start']==x and status(e['exit']) and e['handoff'] in handoffs and number(e['time_ns']))
        print('worker',e['exit'],e['handoff'],e['time_ns'])
    if hold:
        need(a and hold['start']==x and hold['phase'] in phases and number(hold['time_ns']))
        need(hold['handoff'] in handoffs and status(hold['exit']))
        print('hold',hold['phase'],hold['handoff'],hold['exit'],hold['time_ns'])
    if p:
        need((p['pid'],p['package'],p['release'])==(int(pid),pkg,rel))
        need(p['phase'] in phases and status(p['exit']) and number(p['begin']) and number(p['end']))
        print('parent',p['phase'],p['exit'],p['begin'],p['end'])
    need(pre is None and hold is None and p and p['exit']==0 and p['phase']=='done')
    need(a and e and c and c['exit_sha256']==y and e['handoff']=='bound' and e['exit']==c['exit']==0)
    need(c['package']==pkg and c['run']==r['run'] and digest(c['projection']) and digest(c['roster']))
    need([c[k] for k in ('inputs','roots','converted','members','excluded')]==[407,100,48379,486484,507])
    need(number(c['ego']) and c['ego']<=48379 and p['begin']<=a['time_ns']<=e['time_ns']<=p['end'])
    print('closed',z,'ego',c['ego'])
try:collect()
except BaseException:
    print('UNACCEPTED')
    sys.exit(74)
PYEND
