"""Offline administrative check only. No payloads, model construction, endpoint or ticket."""
import ast,hashlib,json,datetime
from pathlib import Path
def match(k,a,b):
    print(k,'expected',a,'observed',b,flush=True)
    if a!=b: raise ValueError(k)
def pinned(path,h):
    raw=Path(path).read_bytes()
    match(path,h,hashlib.sha256(raw).hexdigest())
    return raw
def field(raw,name):
    v=next(n.value for n in ast.parse(raw).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name)
    return {k.arg:ast.literal_eval(k.value) for k in v.keywords} if isinstance(v,ast.Call) else ast.literal_eval(v)
print(datetime.datetime.now().astimezone().isoformat())
p=json.loads(pinned('cl1330_keyan10/wf/approval22/preflight13/install01/FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'))
o=json.loads(pinned('cl1330_keyan10/wf/approval22/preflight13/ORIGINS142.json','fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10'))
dep=pinned('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/dependencies142.py','16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46')
log=pinned('cl471_wayformer_training/remote/ssh142_log/3264_10.2.15.142/stdout.txt','58f5af3991a36f10e0dafde5aa8435c0126ea78b4a11e7f0278669e3261c804d').decode().splitlines()
for name,(rel,h) in field(dep,'PINS').items():
    match('system '+name,h,next(x.split()[-1] for x in log if x.startswith(name+' /usr/lib/python3/dist-packages/'+rel+' ')))
g=p['142'];peer=p['241']['peer'];root='/tmp3/thsxw_wf/wf1206'
match('root',root,g['root'])
match('142 sources',24,len(g['sources']))
match('peer same',True,g['sources']==peer['sources'])
match('origins',sorted(['code/'+x for x in g['sources']]+['code/'+x+'.json' for x in ('20261006','20261007','20261008','models.review','terminal08')]),sorted(o))
data={k:pinned(v['t5_relative'],v['sha256']) for k,v in o.items()}
for k,v in g['sources'].items():match(k,v,o['code/'+k]['sha256'])
fw=data['code/forward142.py']
match('GPU0',field(fw,'PIN142'),g['device_identity'])
for v in (peer['mig_uuid'],g['mig_uuid'],g['device_identity']['mig_uuid']): match('MIG','MIG-1f985427-c4d5-5325-8248-9d6294931ce8',v)
match('host','arm-a100',g['host'])
m=json.loads(data['code/models.review.json'])
match('binding',dict(path=root+'/code/models.review.json',sha256=o['code/models.review.json']['sha256']),g['models'])
match('terminal08',dict(path=root+'/code/terminal08.json',sha256=o['code/terminal08.json']['sha256']),m['terminal08'])
for seed,(launch,ck,cfg) in field(fw,'LOCKS').items():
    key=str(seed);k='code/'+key+'.json'
    match('launch '+key,dict(path=root+'/'+k,sha256=launch,seed=seed),m['launch'][key])
    match('launch hash',launch,o[k]['sha256'])
    match('seed',seed,json.loads(data[k])['fields']['seed']['value'])
    r=json.loads(data['code/terminal08.json']) if seed==20261008 else m['checkpoints'][key]
    match('epoch and checkpoint',(150,ck),(r['epoch'],r['sha256']))
    match('peer model',dict(checkpoint_sha256=ck,config_sha256=cfg,source_sha256=field(fw,'SOURCE'),model='Wayformer',epoch=150,torch='2.11.0+cu128',device='cuda:0',precision='float32/highest',deterministic=True),peer['models'][key])
print('PC administrative only. No authority, input, model, keys, deployment, channel or stage.')
print(datetime.datetime.now().astimezone().isoformat())
