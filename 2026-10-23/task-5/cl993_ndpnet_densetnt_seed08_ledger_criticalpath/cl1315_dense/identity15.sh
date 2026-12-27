set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
from pathlib import Path
import socket,pwd,os,stat,hashlib,json,re
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
root=Path('/home/thsxw/dense_B1_cl1306')
def sha(x):return hashlib.sha256(x).hexdigest()
def administrative(path):
    p=root/path
    if not os.path.lexists(p):return None
    s=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and s.st_size<=16384
    return p.read_bytes()
def live(pid,cmd):
    q=Path('/proc')/str(pid)
    return q.is_dir() and q.stat().st_uid==os.getuid() and sha((q/'cmdline').read_bytes())==cmd
a=administrative('issue-initial/arguments')
print('B1 initial present',a is not None)
if a:
    shell,stage,tag,mh,th=a.decode().splitlines()
    assert stage=='B1' and tag=='initial' and shell.isdecimal() and re.fullmatch('[a-f0-9]{64}',mh) and re.fullmatch('[a-f0-9]{64}',th)
    cmd=administrative('issue-initial/cmd').split()[0].decode()
    assert re.fullmatch('[a-f0-9]{64}',cmd)
    print('B1 shell',shell,'cmd',cmd,'match_live',live(int(shell),cmd),'manifest',mh,'approved',mh=='c8910c7d3eb9ab37b11dbada546526368a578057a58dfd586f772d26c606e1fe')
    print('arguments_sha',sha(a),'issue_initial_rc',administrative('issue-initial/rc'))
    for name in ('first','all'):
        b=administrative(name+'/start')
        if not b:continue
        start=json.loads(b)
        seeds=start['seeds']
        assert seeds in ([20261006,20261007],[20261006,20261007,20261008])
        print(name,'start_sha',sha(b),'seeds',seeds,'at',start['at'],'run_pid',start['pid'],'match_live',live(start['pid'],start['cmd']),'matching_args',mh==start['manifest'] and th==start['ticket'])
        print('flags',[(k,(root/name/k).exists()) for k in ('STOP','YIELD','complete')])
        for s in seeds:
            for lane in range(3):
                path=f'{name}/{s}.{lane}/'
                spawn=administrative(path+'spawn')
                if not spawn:continue
                worker=json.loads(spawn)
                entered=administrative(path+'entered')
                out=administrative(path+'exit')
                print('lane',s,lane,'pid',worker['pid'],'at',worker['at'],'bound',worker['parent']==start['pid'] and worker['ticket']==th and worker['manifest']==mh,'entered',entered is not None and json.loads(entered)['meta']==worker,'match_live',live(worker['pid'],worker['cmd']),'rc',None if not out else json.loads(out)['rc'])
PY
date -Is
