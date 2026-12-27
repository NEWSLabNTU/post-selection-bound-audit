"""Administrative evidence on PC. No authority, private directory or research paths."""
import hashlib, io, json, re
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parents[8]
K=T/'cl1330_keyan10/wf'
G=K/'approval22'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log'
SCOPE='88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031'
INDEX='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
TIMING='2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51'
DESK='9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48'
ROOT='/home/thsxw/wf_nuplan_7b_241_a01'
PRIOR='3140d89af389239a5acb4a94184583edc050c36c01f52762bf9cf08d953d53d2'
def need(ok):
    if not ok:raise ValueError('administrative evidence mismatch')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    need(p.is_file() and not p.is_symlink() and p.resolve()==p)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def frames(row,keys):
    n,h=row
    stream=io.BytesIO(read(LOG/(str(n)+'_10.4.42.241/stdout.txt'),h))
    out={}
    for k in keys:
        a,b,c,d=stream.readline(256).decode('ascii').rstrip('\n').split()
        need(a=='WF241' and b==k and 0<int(c)<=65536)
        raw=stream.read(int(c))
        need(len(raw)==int(c) and sha(raw)==d)
        out[k]=(d,json.loads(raw))
    need(stream.read()==b'WF241 END\n')
    return out
def verify():
    read(G/'issue13_r3/SCOPE13.md',SCOPE)
    read(G/'service_pc01/FIT_TIMING.md',TIMING)
    idx=json.loads(read(G/'issue13_r3/INDEX13.json',INDEX))
    desk=json.loads(read(G/'desk22.json',DESK))
    need(idx['first_receipts']==desk['systems'] and len(desk['systems'])==3)
    need(desk['archive_attested_independently'] is False)
    report=read(K/'WF241_RECEIPT_r2.md','612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce').decode()
    claims={int(n):(p.replace('\\','/'),h) for n,p,h in re.findall(
        r'^C(\d+) \| sha \| T5\\([^|]+) \| ([0-9a-f]{64})\s*$',report,re.M)}
    def ref(i,name):
        p,h=claims[i]
        need(p=='cl1330_keyan10/records/'+name+'.txt')
        return read(T/p,h).decode().split()
    old=ref(7,'wf_original_account06')
    need(old[:3]==['wf20261006_a01','HOLD','NOT_INVOKED'])
    prior=read(LOG/'10437_10.4.42.241/stdout.txt',PRIOR).decode().splitlines()
    need(prior[1]==ROOT+' absent')
    out=[]
    prev=None
    for j,r in enumerate(desk['systems']):
        seed=20261006+j
        a=f'wf{seed}_a01'
        i=9+5*j
        n,m=r['first_log'][0],r['exit_log'][0]
        need(r['system']==seed and r['launch_id']==a and r['checkpoint_epoch']==150)
        need(r['previous']==prev and r['evidence']=='ACCOUNTED_DECLARATION_ONLY')
        t=ref(i,f'wf_adm02_pre_{j+6}_{[10263,10268,10274][j]}')
        need(t[:-1]==[a,'PRECOMMITTED','readback','OK','eligible_snapshot',a+'.ticket.json'])
        need(ref(i+2,f'wf_adm02_first_{j+6}_{n}')==[a,'SUCCESS_LOCKED'])
        need(ref(i+4,f'wf_adm02_close_{j+6}_{m}')==[a,r['evidence'],r['closed']])
        f=frames(r['first_log'],['first','public'])
        f.update(frames(r['exit_log'],['intent','child','terminal','consume','admin','done','room']))
        d={k:v[0] for k,v in f.items()}
        first,pub,intent,child,term,consume,admin,done,room=(v[1] for v in f.values())
        need(all(o['attempt']==a for o in (first,intent,child,term,consume,admin,done,room)))
        need(all(o['seed']==seed for o in (first,consume,admin,done,room)))
        need(all(o['ticket_sha']==t[-1] for o in (intent,child,term,consume)))
        need(all(o['host']=='newslab-server-241' for o in (intent,child,term)))
        need(all(o['intent_sha']==d['intent'] for o in (child,term,consume)))
        need(intent['state']=='BEFORE_SPAWN' and child['state']=='SPAWNED' and term['state']=='EXIT_ZERO')
        need(term['child_record_sha']==d['child'] and term['wait_status']==term['exit_code']==0)
        need(term['archive_declaration']=='DECLARED' and done['status']=='PENDING')
        need(all(done[k+'_sha']==d[k] for k in ('intent','child','terminal','consume','admin','first','public')))
        need(admin['event']=='DEV_READ_RESERVED' and admin['status']=='MATCHED')
        need(d['first']==r['first'] and d['terminal']==r['terminal'] and first['public_sha']==d['public']==r['receipt'])
        need(pub['system']==seed and pub['launch_id']==a and pub['receipt_utc']==r['receipt_utc'])
        need(pub['schema']=='cl449-blindfit-receipt-v1' and pub['entry_version']=='cl1025-wf-blindfit-1.0')
        need(pub['status']=='SUCCESS' and pub['exit_status']==pub['nonfinite_flag']==0)
        need(pub['binding_sha256']==admin['binding_sha256']==r['binding'] and pub['code_manifest_sha256']==r['manifest'])
        need(pub['handoff_sha256']==r['handoff'])
        prev=r['closed']
        out.append(dict(r,precommit_sha=claims[i][1],ticket_sha=t[-1],prelog_sha=consume['prelog_sha'],
                        first_lock_sha=claims[i+2][1],close_record_sha=claims[i+4][1],frame_sha=d,
                        administration=admin['event'],match=admin['status'],done_at_source=done['status']))
    need(len({r['checkpoint'] for r in out})==3 and len({r['manifest'] for r in out})==1)
    return dict(scope=SCOPE,index=INDEX,timing=TIMING,desk=DESK,systems=out,
        old06_not_invoked=claims[7][1],historic_root=dict(root=ROOT,record=10437,sha256=PRIOR,observed=prior[0],absent=True),
        independent_confirmation=None,current_root=None,unused=None,stage_authority=False)
if __name__=='__main__':
    print(json.dumps(verify(),sort_keys=True,indent=2))
