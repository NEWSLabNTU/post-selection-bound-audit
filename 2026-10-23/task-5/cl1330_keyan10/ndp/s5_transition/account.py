"""Offline readback of active K6 + a02 admission arithmetic, never a grant."""
from pathlib import Path
import sys, json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import authority_pc as pc
from admission import Reservation,growth
from parent import Ticket,Snapshot,room
from site_custody import need,checked,sha,parse
from site_resources import ORIGIN
G=2**30
def evaluate(available, k, a, idle, cores):
    need(k['VmSwap']==a['VmSwap']==0 and len(k['banks'])==3 and not a['banks'])
    need(cores>=3 and type(available) is int and len(idle)==3)
    for role,task in [('a02',a),('K6',k)]:
        need((task['pid'],task['tick'])==ORIGIN[role][2:])
        need(0<=task['RssAnon']<=task['VmRSS'])
    need(all(size==9686609744 for size in k['banks'].values()))
    protected=(Reservation('K6','running','dense',94*G,(('k6',k['RssAnon']),*k['banks'].items())),
        Reservation('a02','running','a02',20*G,(('a02',a['RssAnon']),)),
        Reservation('T1','outstanding','dense',70*G),Reservation('WF','released','wf',0),
        Reservation('management','outstanding','mgmt',2*G))
    cpus=tuple(range(max(0,cores*min(idle)//100-2)))
    fake=Ticket('fixture','no-run',(0,),1,1e-6,20*G,1,1250,1000,1,1,'fixture')
    z=Snapshot(available,growth(protected),{},cpus,True,True,True,True,0)
    free,pending,_,ok=room(fake,z,{},1,0)
    left=available+sum(k['banks'].values())+k['RssAnon']-94*G
    need(free==left-22*G-max(0,20*G-a['RssAnon']))
    return dict(available=available,pending=pending,remaining=free,only_k6=left,
                after_growth=free+22*G,minimum_idle_percent=min(idle),
                memory_and_idle_only=ok,not_authority=True)
def read(n,pin):
    d=here.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')
    m=parse((d/'meta.json').read_bytes())
    need(m['host']=='10.4.42.241' and m['n']==n and m['rc']==0 and m['stdout_sha256']==pin)
    need(not checked(d/'stderr.txt',m['stderr_sha256']))
    need(sha((d/'request.txt').read_bytes().replace(b'\r\n',b'\n'))==m['request_sha256'])
    return checked(d/'stdout.txt',pin).splitlines()
if __name__=='__main__':
    raw=read(10341,'0d961843aff720d14acbdae30a7b7a8a0eee6038d201351e3fe0a95b5b2ecf34')
    k,a,m=(parse(row.split(b' ',1)[1]) for row in raw[15:18])
    z=evaluate(m['available'],k,a,[int(row.split()[14]) for row in raw[5:8]],m['own'][1])
    print(json.dumps(z))
