"""Read only the separate B administrative receipt. Never open a prediction or private projection."""
import json,os,sys,hashlib,socket
from pathlib import Path
HOME=Path('/home/thsxw')
JOB=HOME/'MT_CL1330_07B'
OUT=HOME/'MT139-CL1311-07-a01.CL1330_07B'
def need(b):
    if not b:raise ValueError('receipt')
def sha(b):return hashlib.sha256(b).hexdigest()
def summary(s,auth_sha):
    need(s['authority']==auth_sha and s['attempt']=='07B' and s['run']=='MT139-CL1311-07-a01')
    need(s['release'] is False and s['C_exit']==1 and s['C_end']=='UNKNOWN')
    x=s['summary'];c=s['census'];m=s['masks']
    need(x['actions']==c['actions']==3150786 and x['windows']==c['windows']==5858)
    need(len(m)==7 and all(type(v) is int and v>=0 for v in m))
    for i,k in enumerate(('winner','ordered','all64')):
        need(x[k][3]==sum(n for j,n in enumerate(m,1) if j&(1<<i)))
    need(c['counts']['all'][:7]==[3150786]+[x[k][3] for k in ('winner','ordered','all64')]+[x[k] for k in ('winner_changes','order_changes','set_changes')])
    need(c['hold_N4']==bool(c['S0_replaceable_outside'] or c['outside_unique_max']))
    allowed=('windows','actions','winner_changes','order_changes','set_changes','winner','ordered','all64','shared','A_mm','W_mm')
    return dict(metrics={k:x[k] for k in allowed},masks=m,union=sum(m),C_exit=1,C_end='UNKNOWN',release=False,
        census={k:c[k] for k in ('windows','actions','replaceable_windows','unique_max_actions','outside','S0_outside','S0_replaceable_outside','outside_unique_max','hold_N4')})
def collect(auth_sha):
    def data(p):
        need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid())
        return p.read_bytes()
    need(sha(data(JOB/'authority.json'))==auth_sha)
    if not os.path.lexists(JOB/'EXIT'):return dict(state='PENDING',started=(OUT/'START').is_file())
    rc=data(JOB/'EXIT')
    if rc!=b'0\n' or os.path.lexists(OUT/'HOLD'):
        result=dict(state='HOLD',exit_sha=sha(rc),started=(OUT/'START').is_file())
        if (OUT/'HOLD').is_file():result['failure']=json.loads(data(OUT/'HOLD'))
        return result
    need(sha(data(OUT/'START'))==auth_sha)
    raw=data(OUT/'SUPPLEMENT')
    need(data(JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+sha(raw).encode())
    return dict(state='SEALED',receipt=sha(raw),**summary(json.loads(raw),auth_sha))
if __name__=='__main__':
    need(socket.gethostname()=='newslab-server139' and Path(__file__).resolve()==JOB/'exception30/receive07b.py')
    print(json.dumps(collect(sys.argv[1]),sort_keys=True))
