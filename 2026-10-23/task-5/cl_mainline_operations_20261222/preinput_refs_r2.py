"""Mainline comparison of signed items and declared public analysis materials. No service or data access."""
import hashlib,json,sys,csv,re
from pathlib import Path
from datetime import datetime,timezone,timedelta
from io import StringIO
out=Path(__file__).resolve().parent
t=out.parent
s=t/'cl1330_keyan10/wf/approval22'
r=s/'issue13_r3'
n=t/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/preseal13_22'
def require(x):
    if not x: raise ValueError('mainline verification mismatch')
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    b=p.read_bytes()
    require(sha(b)==h)
    return b
def record(name,h):
    get(out/(name+'.md'),h)
    lines=(out/('CLAIMS_'+name+'.txt')).read_text('utf8').splitlines()
    require(lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+h in lines)
item13='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
first='f129bfcfab6058a4342f2d192d189e7aec27e35ed1dbc6c6a390ae48dc57a0dc'
analysis='b0e669393902eb22b7e594e64268143fc98ba5256ff7ed011cbea5bc84c403ef'
index='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
proofs=['6a25eabe5c3aa8f3b86c46c9086ec5ba87dff8af4b85b2ab227337549ab2aae5','4a56fb10f026da9618ec6e83031129d18aff9a7ea972127670972e1e2c032cb4','955fa44e229b778698e25a1e9670119a3eac8312aedf7f3427a576ec948b3f1e']
def review():
    record('WF7B_ITEM13_20261222_r2',item13)
    record('WF7B_FIRST_20261222_r4',first)
    g=json.loads(get(out/'WF7B_BINDING_20261222.json','a4d8fffb0527f1657bbaf685f5d330d04703aab74ad065e0c00f049a4d1f4505'))
    ix=json.loads(get(r/'INDEX13.json',index))
    a=json.loads(get(n/'ANALYSIS13.json',analysis))
    require(not g['truth_join'] and not ix['truth_join'] and not a['truth_join'] and not a['stage_permit'])
    require(ix['at_signing']==g['at_signing'] and len(ix['items'])==12)
    for j,row in enumerate(ix['items']):
        require(row['item']==j+1 and all(row[key]==value for key,value in g['adopted_items'][j].items()))
    require(a['adoption_as_relayed']['at']==g['signed_at'] and a['adoption_as_relayed']['source']==g['source_user_message'])
    for k,h in g['documents'].items():require(a['basis'][k]==h)
    tab=get(n/'FILES.tsv',a['files']['sha256'])
    rows=list(csv.DictReader(StringIO(tab.decode()),delimiter='\t'))
    hs={}
    for row in rows:
        path=row['t5_relative']
        p=(t/path).resolve(strict=True)
        require(t in p.parents and p.relative_to(t).as_posix()==path and path not in hs)
        require(len(get(p,row['sha256']))==int(row['bytes']))
        hs[path]=row['sha256']
    require(len(hs)==a['files']['unique']==141)
    item=ix['items'][9]
    require(item['entry_sha256']==a['item10_entry_sha256'] and len(item['evidence'])==a['direct_sources']==76)
    for d in (a['basis'],item['evidence'],a['additional_scoped']):
        for path,h in d.items():require(hs[path]==h)
    for path,h in a['additional_scoped'].items():require(h==ix['additional_scoped_files'][path])
    for d in (a['matching_upstream_roles'],a['selected_interfaces']):
        for role,path in d.items():require(hs[path]==ix['selected_role_map'][role] and path not in a['historical_only'])
    for path,count in a['nested_members'].items():
        require(ix['checked_manifests'][path]==dict(sha256=hs[path],members=count))
    require(len(a["registration_history"])==len(ix["versions"])==5)
    for x,y in zip(a['registration_history'],ix['versions']):
        require(hs[x['path']]==y['sha256'] and {k:v for k,v in x.items() if k!='path'}==y)
    require(len(a['synthetic_receipts'])==25 and set(a['synthetic_receipts'])=={x['t5_relative'] for x in rows if x['use']=='prior_synthetic_evidence'})
    require(len(ix['first_receipts'])==3)
    systems=[]
    require(len(ix["first_receipts"])==len(a["historical_fits_from_index_only"])==len(proofs)==3)
    for row,prior,h in zip(ix['first_receipts'],a['historical_fits_from_index_only'],proofs):
        system=row['system']
        require(all(row[k]==v for k,v in prior.items()) and row['checkpoint_epoch']==150)
        ev=json.loads(get(out/'WF7B_FIRST_20261222'/(str(system)+'.json'),h))
        for k in 'binding closed first handoff launch_id manifest receipt system terminal'.split():require(ev[k]==row[k])
        require(ev['item13']==item13 and ev['kind']==row['evidence']=='ACCOUNTED_DECLARATION_ONLY')
        systems.append(dict(system=system,evidence=row['evidence'],attestation=h,checkpoint=row['checkpoint'],binding=row['binding'],handoff=row['handoff'],first_log=row['first_log'][0],exit_log=row['exit_log'][0]))
    return dict(item13=item13,index=index,first_table=first,analysis=analysis,files=a['files']['sha256'],references=len(hs),direct=len(item['evidence']),synthetic=len(a['synthetic_receipts']),systems=systems,truth_join=False,stage_permit=False)
if __name__=='__main__':print(json.dumps(review(),sort_keys=True))
