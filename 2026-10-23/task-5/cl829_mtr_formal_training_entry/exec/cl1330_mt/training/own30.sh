if echo "$state" | grep -q PENDING;then
/usr/bin/python3 -IBS - <<'ACTIVE'
import os,subprocess
from pathlib import Path
def cmd(*args):return subprocess.check_output(args,text=True).strip()
def smi(q):return cmd('/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits')
def own():
    pid=cmd('tmux','list-panes','-t','MT_CL1308_a02_p06','-F','#{pane_pid}')
    assert pid.isdigit()
    pending=[int(pid)]
    tree={}
    while pending:
        p=pending.pop()
        r=Path('/proc')/str(p)
        if p in tree or r.stat().st_uid!=os.getuid():continue
        v=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        if str(p)!=pid and int(v[1]) not in tree:continue
        tree[p]=int(v[19])
        pending.extend(map(int,(r/'task'/str(p)/'children').read_text().split()))
    return pid,tree
try:
 a,b=own()
 row=smi('gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu')
 apps=smi('compute-apps=pid,used_gpu_memory').splitlines()
 c,d=own()
 assert a==c
 print('GPU',row,'count',len(apps))
 for line in apps:
  p,m=map(int,line.split(','))
  if p in b and b[p]==d.get(p):print('p06_pane',a,'worker',p,'tick',b[p],'used_mib',m)
except (OSError,ValueError,AssertionError,subprocess.SubprocessError):print('NO_STABLE_SAMPLE')
ACTIVE
fi
