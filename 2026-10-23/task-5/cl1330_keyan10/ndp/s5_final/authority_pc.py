"""PC issuer helper. No auto-run, no server, no deployment or polling.
Only the named coordinator may use create_after_review after independently authenticating
the original session, fresh consumption state, resource commitments and site evidence.
"""
from pathlib import Path
from dataclasses import asdict
import sys,os,time,hashlib
here=Path(__file__).resolve().parent
code=here/'code'
sys.path.insert(0,str(code))
import site_custody as sc,site_entry,admission,parent
N=10**9
G=2**30
H=3600*N
NEED=sc.need
ATTEMPT='E9-S5-125705-a01'
BASE='/home/thsxw/cl1330_ndp_s5_'+ATTEMPT
OWNER='d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b'
REQUEST='feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3'
PACKAGE='675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'
RECEIPT='e18d37ba6302513d965dadc1562b0d538f946bd60355854ba92f229acc4b1757'
PINS=(parent.FIRST,parent.BUCKETS,parent.READER)
def pins():
    for p,h in [(here.parent/'DELEGATED_S5_EXECUTE.txt',OWNER),(here.parent/'START_S5.md',REQUEST),
                (here/'receipt_pc.py',RECEIPT)]:
        sc.checked(p,h)
    files=sc.inventory(code,PACKAGE,PINS)
    NEED(len(files)==98 and files['code.json']=='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e')
    return files

def protected(rows):
    """Use only the current owner-verified non-overlap of K6 with T1.
    A frozen grant cannot cancel a claim on PID disappearance. No credit then.
    """
    NEED(len({r['role'] for r in rows})==len(rows))
    claims={r['role']:dict(r) for r in rows}
    required={'K6':94,'T1':70,'a02':20,'WF':0}
    NEED(set(required)<=claims.keys() and 'management' not in claims)
    NEED(claims['WF']['status']=='released')
    live=set()
    for key,r in claims.items():
        state=r['status']
        NEED(state in ('running','outstanding','released'))
        NEED(r['envelope']==('dense' if key in ('T1','K6') else 'own.'+key))
        NEED(type(r['cap']) is int and r['cap']>=0)
        if state=='released':NEED(r['cap']==0 and sc.token(r['exit_evidence']))
        elif key in required:NEED(r['cap']==required[key]*G)
        else:NEED(r['cap']>0)
        if state=='running':
            NEED(type(r['tick']) is type(r['pid']) is int and r['tick']>0 and r['pid']>1)
            NEED(r['pid'] not in live and r['on_exit']=='reserve')
            live.add(r['pid'])
            if key in ('K6','a02'):NEED(r['pid']=={'K6':3654495,'a02':457032}[key])
        NEED(r.get('banks') is None or key=='K6' and r['banks'] is True and state=='running')
    NEED(claims['K6']['status']=='released' or claims['T1']['status']=='outstanding')
    return list(claims.values())+[dict(role='management',status='outstanding',cap=2*G,envelope='management')]

def create_after_review(proof):
    """Caller explicitly supplies verified evidence. Do not call on preflight failure.
    Hash binds the exact offline review covering the current usable domain and obligations.
    """
    pins()
    p=sc.parse(proof)
    NEED(p['package']==PACKAGE and p['attempt']==ATTEMPT and p['root']==BASE)
    for k in ('site_sha','obligations_sha','isolation_sha','unspent_sha','runtime_sha'):
        sc.token(p[k])
    NEED(p['no_conflict'] is True and p['all_98_match'] is True and p['no_swap'] is True)
    NEED(p['ready_cpu'] is True and p['disk_bytes']>=2*G and p['inodes']>=100000)
    NEED(p['boot'] and p['protected_cores']>=2 and p['cpu_set'] and p['start_clear'] is True)
    # Transient changes after issue still use the parent-side pre-registration wait.
    NEED(p['after_external_growth']>=22*G)
    now=time.time_ns()
    end=min(now+24*24*H,p['priority_until_ns'])
    NEED(0<p['site_ns']<=now and end>now+10*H)
    res=dict(boot=p['boot'],priority_until_ns=p['priority_until_ns'],
             protected_cores=p['protected_cores'],protected_cpus=p['protected_cpus'],
             idle_margin=2,disk_bytes=2*G,inodes=100000,reservations=protected(p['claims']))
    scope=dict(site='S5',scope='E9',host='241',entropy=125705,groups=107,model='NDPNet',
               training='pending_control',mode='integrated',pins=list(PINS),resources=res,
               package_sha256=PACKAGE,owner_sha256=OWNER,request_sha256=REQUEST,
               receipt_sha256=RECEIPT,site_review=sc.sha(proof),issued_ns=now)
    h=admission.identity(scope)
    cpus=tuple(p['cpu_set'])
    NEED(len(cpus)<=3 and all(c in p['allowed'] for c in cpus))
    ticket=parent.Ticket(h,ATTEMPT,cpus,len(cpus),1e-6,20*G,4*H,1250,end,6*H,576*H,site_entry.first_pin(code,h))
    site_entry.policy(ticket,res)
    raw=sc.pack(dict(root=BASE+'/admin',scope=scope,ticket=asdict(ticket)))+b'\n'
    directory=here/ATTEMPT
    directory.mkdir(exist_ok=False)
    for name,body in (('review.json',proof),('grant.json',raw)):
        with (directory/name).open('xb') as f:
            NEED(f.write(body)==len(body));f.flush();os.fsync(f.fileno())
        NEED((directory/name).read_bytes()==body)
    return directory/'grant.json',sc.sha(raw)
