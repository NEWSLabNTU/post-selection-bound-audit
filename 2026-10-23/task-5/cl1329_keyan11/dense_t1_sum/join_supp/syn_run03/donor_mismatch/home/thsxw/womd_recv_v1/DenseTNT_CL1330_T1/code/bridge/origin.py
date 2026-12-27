"""118 metadata adapter. Invoked only under a separately authorized trusted read lease.
Controller owns the root descriptors, external digest pins, administrative review and transport.
"""
from pathlib import Path
import json,stat,os
from .transfer import SEEDS,WEIGHTS,INDEX,ACT,B1,B2,START_B1,START_B2,COMPLETE_B2,need,sha,pinned

HOME=Path('/home/thsxw')
VOL=Path('/mnt/renegade/thsxw')
MAIN=(HOME/'dense_B1_cl1306',VOL/'dense_B1_cl1306')
TRAIN=VOL/'cl1148_ctrain/dense_B2_cl1306_a02'
WINDOWS=VOL/'ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl'
def data(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    if pin is not None:need(sha(b)==pin)
    return b
def document(p,pin=None):return json.loads(data(p,pin))
def canonical(x):
    return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
def binding(grant,s,domain):
    need(domain in ('B1','B2') and s in SEEDS)
    root,manifest=(MAIN[0],B1) if domain=='B1' else (TRAIN,B2)
    attempt='DT-B1-CL1307-a01' if domain=='B1' else 'DT-B2-CL1307-a02'
    need(grant['attempt']==attempt and grant['seed']==s)
    need(grant['start']==(START_B1 if domain=='B1' else START_B2))
    if domain=='B2':need(grant['complete']==COMPLETE_B2)
    for k in ('ticket','complete','outer_exit','start','build','environment'):pinned(grant[k])
    t=document(root/(grant['ticket']+'.json'),grant['ticket'])
    wave=tuple(t['wave'])
    need(t['id']==grant['attempt'] and t['manifest']==manifest and s in wave)
    need(wave==SEEDS)
    folder=root/('all' if wave==SEEDS else 'first' if wave==SEEDS[:2] else 'last')
    issue=root/('issue-final08' if wave==SEEDS[2:] else 'issue-initial')
    need(data(issue/'rc',grant['outer_exit'])==b'0\n')
    need(not (folder/'STOP').exists() and not (folder/'YIELD').exists())
    start=document(folder/'start',grant['start']);end=document(folder/'complete',grant['complete'])
    for a in (start,end):
        need(a['roots']==t['roots'] and a['ticket']==grant['ticket'] and a['manifest']==manifest and a['seeds']==list(wave))
    lanes=(0,1,2) if domain=='B1' else (0,2)
    need(set(end['receipts'])=={'%d.%d'%(seed,j) for seed in wave for j in lanes})
    results={}
    for j in lanes:
        name='%d.%d'%(s,j);work=folder/name
        rc=document(work/'exit',end['receipts'][name])
        need(rc['rc']==0);pinned(rc['result'])
        obj=document(work/'result',rc['result']);meta=obj['meta']
        need(obj['seed']==s and meta==document(work/'spawn')==document(work/'entered')['meta'])
        need(meta['pid']==rc['pid'] and meta['parent']==start['pid'] and meta['ticket']==grant['ticket'])
        need(meta['manifest']==manifest and obj['build']['weight']==WEIGHTS[s])
        need(obj['build']['generator']==ACT and obj['build']['dd01']==grant['dd01'])
        need(meta['card']==('' if j==2 else grant['devices'][j]))
        if j!=2:
            need(obj['events']==['before_load','after_load','actual','end'])
            need(sha(canonical(obj['build']))==grant['build'])
            for event in obj['events']:
                record=document(work/event,grant['phases'][name][event])
                need(record['pid']==rc['pid'] and record['uuid']==meta['card'] and record['phase']==event)
                if event in ('actual','end'):need(record['build']==obj['build'])
        results[j]=(rc['result'],obj['output'])
    return t,folder,results

class Origin:
    def __init__(self,control):self.control=control
    def __getattr__(self,k):return getattr(self.control,k)
    def open_b1(self,s,m):
        need(m==B1)
        g=self.control.verified_grant('B3-source',s,B1)
        t,folder,res=binding(g,s,'B1')
        fds=self.control.pinned_readonly_directories(MAIN,t['roots'])
        need(len(fds)==2)
        for p,fd,identity in zip(MAIN,fds,t['roots'],strict=True):
            a=os.fstat(fd)
            need(p.resolve(strict=True)==p and os.path.samestat(p.stat(),a) and stat.S_ISDIR(a.st_mode))
            need([a.st_dev,a.st_ino]==identity and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o700)
        lanes=[];lane_sha={}
        for j in (0,1):
            rows=data(folder/('%d.%d'%(s,j))/'windows').splitlines(keepends=True)
            entries=[json.loads(b) for b in rows]
            need(all(canonical(e)+b'\n'==b for b,e in zip(rows,entries,strict=True)))
            need(res[j][1]['assignment']==t['assignment'])
            lane_sha[g['devices'][j]]=res[j][1]['receipts']
            lanes.append(entries)
        anchor={k:g[k] for k in ('seed','attempt','complete','ticket','environment','build','transfer_grant','transfer_code')}
        anchor.update({k:t[k] for k in ('assignment','roots','wave','budgets','used')})
        anchor.update(checkpoint_sha256=WEIGHTS[s],manifest=B1,native=INDEX,actions=ACT,
                      lane_sha=lane_sha,close_result=res[2][0],close=res[2][1])
        return anchor,data(WINDOWS,INDEX),lanes,fds

def private_table_envelope(control,s):
    """Training-domain provider only. No B3 route. Delivery requires a separate restricted grant."""
    g=control.verified_grant('B2-private-link',s,B2)
    t,folder,res=binding(g,s,'B2')
    row=res[2][1]
    need(row['independent'] is True and row['prediction']==res[0][1]['sha'])
    need(res[0][1]['bytes']==36854*5845)
    pinned(row['table'])
    path=TRAIN/('C_TRAIN_densetnt_%d.npz'%s)
    need(path.stat().st_nlink==1 and stat.S_IMODE(path.stat().st_mode)==0o600)
    return control.restricted_handoff_once(s,WEIGHTS[s],g['build'],res[2][0],row['table'],data(path,row['table']))
