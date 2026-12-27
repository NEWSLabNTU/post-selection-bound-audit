"""241 dev only. Check authenticated bytes in memory after issuance. No signer, ticket or writer."""
import json
from hashlib import sha256
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}

def h(b):
    return sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError("unbound 241 attempt")
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def decode(b):
    return json.loads(b,object_pairs_hook=unique)

def verify(x,desktop):
    # x comes from the authorized verifier of provenance, decision, manifest and all signatures.
    # An owner document alone cannot confer launch authority.
    seed=x.seed
    need(seed in (20261006,20261007,20261008))
    need(h(x.template)=='c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f')
    marker=b'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS'
    need(x.template.count(marker)==1)
    need(x.outer==x.template.replace(marker,h(x.arguments).encode('ascii')))
    need(h(x.outer)==x.approved_outer and h(x.arguments)==x.approved_arguments)
    args=desktop.arguments(x.arguments,seed,x.sign,x.owner,x.approved_arguments)
    attempt='wf%d_a01'%seed
    owner,b,r,u,s=map(decode,(x.owner,x.binding,x.release,x.unlock,x.sign))
    d=s['systems'][str(seed)]
    need(s['launcher']==h(x.launcher)=='4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf')
    need(owner['attempt']==attempt and owner['owner'] and owner['signed_at'])
    need(owner['binding']==d['binding']==h(x.binding) and owner['release']==d['release']==h(x.release))
    need(owner['decision_sha256']==h(x.decision) and d['unlock']==h(x.unlock))
    need(u['seed']==seed and u['purpose']=='scoring' and u['registration_sha256']==d['plan']==h(x.registration))
    need(b['mode']=='real' and b['system']==seed and b['runtime']==RUNTIME and b['labels']['kind']=='real')
    base='/home/thsxw/cl788/wf1302b'
    need(b['run_root']==base+'/runs/'+str(seed))
    for kind in ('release','unlock'):
        need(b['labels'][kind+'_path']==base+'/authority/%d.%s.json'%(seed,kind))
    need(len(x.code)==len(b['code'])==43 and b['code']=={k:h(v) for k,v in x.code.items()})
    need(b['code']['launch/blindfit_launch.sh']=='ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22')
    need(d['manifest']==x.verified_code_manifest)
    need(r==dict(schema='cl449-release-v1',system=seed,binding_sha256=d['binding'],
                 code_manifest_sha256=d['manifest'],phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,d['binding'])))
    return attempt,args,h(x.outer)
