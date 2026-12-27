"""Build the static two-site proposal from reviewed PC code and model metadata.
Nothing here issues a grant, loads a model, probes either host or binds a budget.
"""
import ast,csv,hashlib,json,zipfile,io,sys
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent
T=D.parents[3]
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
S=W/'cl1330/split/pc22/sources/site241/first22_r3'
M=W/'cl1330/mig142_pc_r1'
C=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2'
MROOT='/tmp3/thsxw_wf/wf1206'
MODELS='002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c'
TARGET='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
def need(ok):
    if not ok:raise ValueError('mismatched source or scope')
def canonical(v):return json.dumps(v,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def H(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    data=p.read_bytes()
    need(H(data)==h)
    return data
def named(tree,k):
    hits=[n.value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k]
    need(len(hits)==1)
    if isinstance(hits[0],ast.Call):
        call=hits[0]
        need(call.func.id=='dict' and not call.args)
        return {v.arg:ast.literal_eval(v.value) for v in call.keywords}
    return ast.literal_eval(hits[0])
def read_sources(cfg):
    roles=json.loads(exact(A/'issue13_r3/ROLES13.json','edfdf4d57bc13a4468c6de0355e66ac055934dbea63f716f94a5462fb1e21d58'))['selected']
    rows=list(csv.DictReader(exact(S/'SOURCES.tsv','e4bd859385743781b59df190757388a039fbf054a8c6cc691d4a760bea1485b2').decode('utf8').splitlines(),delimiter='\t'))
    pc={r['relative_to_code']:Path(r['candidate_on_PC']) for r in rows}
    cpu={k[9:]:v for k,v in roles.items() if k.startswith('241/code/')}
    need(len(cpu)==len(pc)==len(rows)==54 and cpu==cfg['sources'])
    with zipfile.ZipFile(io.BytesIO(exact(S/'COLD.zip','14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa'))) as archive:
        need(len(archive.namelist())==len(set(archive.namelist()))==64)
        for r in rows:
            k=r['relative_to_code']
            need(r['sha256']==cpu[k] and archive.read('code/'+k)==exact(pc[k],cpu[k]))
    remote={k.split('/')[-1]:v for k,v in roles.items() if k.startswith('142/transport-or-forward/')}
    need(len(remote)==10)
    for p in (M/'site142_r2/attach142.py',M/'site142_r2/port30_142.py',C/'endpoint142.py'):
        pc[p.name]=p
    shared=('census.py','model.py','control04.py','prechecks_r2.py','r6_scope.py','controls_r5.py',
            'production_ledger_r6.py','production_ledger_r3.py')
    ledger={k:v for k,v in cpu.items() if k.startswith('wfledger/')}
    need(len(ledger)==6)
    for k in (*shared,*ledger):remote[k]=cpu[k]
    for k,v in remote.items():
        if k in cpu:need(v==cpu[k])
        tree=ast.parse(exact(pc[k],v),filename=k)
        for n in ast.walk(tree):
            if not isinstance(n,(ast.Import,ast.ImportFrom)):continue
            names=[i.name for i in n.names] if isinstance(n,ast.Import) else [n.module]
            for x in names:
                stem=('wfledger/' if getattr(n,'level',0) else '')+x.replace('.','/')
                if stem+'.py' in pc:need(stem+'.py' in remote)
                elif stem=='wfledger':need('wfledger/__init__.py' in remote)
                else:need(stem.split('/')[0] in set(('bisect collections contextlib copy dataclasses hashlib importlib io json math os pathlib re resource shutil socket sqlite3 stat struct subprocess sys threading time types torch numpy omegaconf cryptography').split()))
    need(len(remote)==24 and 'phase.py' not in remote)
    return pc,remote,ledger
SEAL='ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'
def verify_seal():
    op=T/'cl_mainline_operations_20261222'
    seal=json.loads(exact(op/'WF7B_PREINPUT_SEAL_20261222.json',SEAL))
    need(seal['stage_permit'] is seal['truth_join'] is False)
    need(seal['analysis_sealed_at']=='2026-12-22T12:17:35.584047+08:00')
    need(len(seal['scope13'])==3 and len(seal['prior_synthetic_sha256'])==seal['synthetic']==25)
    for k,h in {**seal['scope13'],**seal['prior_synthetic_sha256']}.items():
        exact(T/k,h)
    exact(op/'WF7B_ITEM13_20261222_r2.md',seal['item13'])
    exact(op/'WF7B_FIRST_20261222_r4.md',seal['first_table'])
    idx=json.loads(exact(A/'issue13_r3/INDEX13.json',seal['index']))
    need(seal['item_entries']==[row['entry_sha256'] for row in idx['items']] and len(idx['items'])==12)
    need(seal['scope']==idx['at_signing'] and seal['analysis_item']==seal['item_entries'][9])
    ana=W/'cl1330/wf_k31_day_mt/preseal13_22'
    exact(ana/'ANALYSIS13.json',seal['analysis'])
    exact(ana/'FILES.tsv',seal['files'])
    own=seal['own_base']
    acc=json.loads(exact(D/'issue_WF7B241_OWN33_A01/accepted.json',own['accepted']))
    need(own['details']==acc['result'] and own['meta']==acc['ssh_meta'] and own['log']==acc['n']==10444)
    need(own['stdout']==acc['stdout_sha256'] and own['request']==acc['request_sha256'] and acc['exit_code']==0)
    need(len(seal['systems'])==len(idx['first_receipts'])==3)
    for s,r in zip(seal['systems'],idx['first_receipts']):
        e=json.loads(exact(op/'WF7B_FIRST_20261222'/(str(s['system'])+'.json'),s['attestation']))
        need(all(s[k]==r[k] for k in ('system','binding','checkpoint','evidence','handoff')))
        need(all(s[k]==r[k][0] for k in ('first_log','exit_log')))
        need(e['item13']==seal['item13'] and e['system']==s['system'] and e['handoff']==r['handoff'])
    return seal
def build():
    seal=verify_seal()
    cfg=json.loads(exact(S/'RECIPE.json','e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0'))
    pc,remote,ledger=read_sources(cfg)
    fw=ast.parse(exact(pc['forward142.py'],remote['forward142.py']))
    pin=named(fw,'PIN142')
    locks=named(fw,'LOCKS')
    source=named(fw,'SOURCE')
    need(pin['mig_uuid']==cfg['peer']['mig_uuid']==TARGET and pin['host']==cfg['peer']['host']=='arm-a100')
    need(pin['physical_index']==pin['gi']==pin['ci']==0 and pin['total_mib']==40443 and pin['cuda_total_bytes']==42406903808)
    need(cfg['state']=='UNBOUND' and cfg['writer_static']['limit_bytes'] is None and cfg['accepted_storage_contract'] is None)
    model_path=W/'supplement9/models.review.json'
    models=json.loads(exact(model_path,MODELS))
    old=json.loads(exact(W/'supplement9/lineage.json','59bad9a4bf5b17043f49426c87d16ac37059ff7c018fcad82798b9181a059081'))
    need(set(locks)=={20261006,20261007,20261008} and set(models['checkpoints'])=={'20261006','20261007'})
    term=W/'supplement9/terminal08.json'
    last=json.loads(exact(term,'b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc'))
    need(models['terminal08']==dict(path=MROOT+'/code/terminal08.json',sha256=H(term.read_bytes())))
    need(last==old['20261008']['metadata'] and last['seed']==20261008 and last['terminal_state']=='finished')
    ids={}
    origins={'code/'+k:pc[k] for k in remote}
    origins['code/models.review.json']=model_path
    origins['code/terminal08.json']=term
    for s,(launch,ck,conf) in locks.items():
        k=str(s)
        history=old[k]['ledger']
        need(seal['systems'][s-20261006]['checkpoint']==ck)
        need((history['checkpoint_sha256'],history['configuration_sha256'],history['source_sha256'])==(ck,conf,source))
        ckp=last if s==20261008 else models['checkpoints'][k]
        need(ckp['sha256']==ck and ckp['epoch']==150 and ckp['path']==old[k]['metadata']['path'])
        p=W.parent/'cl1134_xhost/inputs41'/(k+'.json')
        raw=json.loads(exact(p,launch))
        need(models['launch'][k]==dict(path=MROOT+'/code/'+k+'.json',seed=s,sha256=launch))
        need(raw['schema']=='cl94-run-config-v2' and raw['fields']['seed']['value']==s)
        need(raw['fields']['interpreter_path']['value']=='/home/thsxw/cl464/venv310/bin/python')
        origins['code/'+k+'.json']=p
        ids[k]=dict(model='Wayformer',checkpoint_sha256=ck,config_sha256=conf,source_sha256=source,
                    epoch=150,torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
    need(len(set(v['checkpoint_sha256'] for v in ids.values()))==3)
    cfg['models']=dict(path=cfg['root']+'/authority/models.review.json',sha256=MODELS)
    cfg['peer'].update(sources=remote,models=ids)
    gpu=dict(host=pin['host'],root=MROOT,python='/home/thsxw/cl464/venv310/bin/python',
             sources=remote,mig_uuid=TARGET,device_identity=pin,state='UNBOUND',
             models=dict(path=MROOT+'/code/models.review.json',sha256=MODELS))
    six=sorted((Path(k).name,v) for k,v in ledger.items())
    six_hash=H(canonical(six))
    need(six_hash=='1deeabc8f7d845a2a8e6e76705937812d1b7015781b480ec22b9b9dfe1f17331')
    admin={k:dict(t5_relative=p.relative_to(T).as_posix(),sha256=H(p.read_bytes())) for k,p in origins.items()}
    need(len(admin)==29)
    print('PC proposal only. 241=54 code, 142=24 code+5 model metadata. Six common wfledger files',six_hash)
    print('tool142',H(canonical(remote)),'models',MODELS,'no checkpoint contents read')
    return {'241':cfg,'142':gpu},admin
def check(pair):
    cfg=pair['241']; gpu=pair['142']
    need(set(pair)=={'241','142'} and cfg['peer']['sources']==gpu['sources'])
    need(gpu['mig_uuid']==cfg['peer']['mig_uuid']==TARGET and gpu['models']['sha256']==cfg['models']['sha256']==MODELS)
    need(pair==build()[0])
def save(p,b):
    with p.open('xb') as f:need(f.write(b)==len(b))
    need(p.read_bytes()==b)
    print(p.name,H(b))
if __name__=='__main__':
    pair,paths=build()
    check(pair)
    save(D/'PAIR_UNBOUND.json',canonical(pair)+b'\n')
    save(D/'ORIGINS142.json',canonical(paths)+b'\n')
