"""Offline only. Inspect the reviewed archives, not a host, work root or actual cache."""
from pathlib import Path
from hashlib import sha256
from io import BytesIO
import json,zipfile,ast,csv
HERE=Path(__file__).resolve().parent
PRE=HERE.parent
T=PRE.parents[3]
A=PRE.parent
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
ITEM=A/'issue13_r3'
U=W/'cl1330/split/pc22/sources/site241/first22_r2/PROJECT_ONLY.zip'
PINS={'cl131/__init__.py':'989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126',
      'cl131/common.py':'26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa',
      'cl131/native_rows.py':'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'}
def eq(name,actual,wanted):
    print(name,'expected',wanted,'observed',actual,flush=True)
    if actual!=wanted:raise ValueError(name)
def exact(p,expected):
    b=p.read_bytes()
    eq(p.relative_to(T).as_posix(),sha256(b).hexdigest(),expected)
    return b
def checkzip(data,pins):
    z=zipfile.ZipFile(BytesIO(data))
    eq('members',len(z.namelist()),len(pins))
    eq('exact names',set(z.namelist())==set(pins),True)
    result={}
    for k,v in pins.items():
        b=z.read(k)
        eq(k,sha256(b).hexdigest(),v)
        if k.endswith('.py'):ast.parse(b,filename=k)
        result[k]=b
    return result
def run():
    roles=json.loads(exact(ITEM/'ROLES13.json','edfdf4d57bc13a4468c6de0355e66ac055934dbea63f716f94a5462fb1e21d58'))
    tab=exact(ITEM/'SOURCES13.tsv','cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a')
    archive_sha='152e2c4becc83f8c8ec368fefa3b249dd99a04895d3410d0de3834c956b2bc8c'
    n=U.relative_to(T).as_posix()
    eq('evidence',roles['evidence'][n],archive_sha)
    rows=csv.DictReader(tab.decode('utf8').splitlines(),delimiter='\t')
    eq('reference',[(v['items'],v['sha256']) for v in rows if v['t5_relative']==n],[('9',archive_sha)])
    payload=checkzip(exact(U,archive_sha),PINS)
    for k,b in payload.items():
        eq(k+' source',b==exact(W/'fit241/code/frozen/cl131'/k,PINS[k]),True)
    pins=json.loads(exact(PRE/'install01/INSTALL71.json','02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95'))
    eq('installed list length',len(pins),71)
    code=checkzip(exact(PRE/'install01/INSTALL71.zip','dea62f66c96a35556edba8fdab0fb03a7455dbaac3769a1a68c24c3c60b10f79'),pins)
    inv=json.loads(exact(PRE/'install01/FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'))
    local,peer=inv['241'],inv['142']
    a=local['sources']
    b=peer['sources']
    eq('code count',(len(a),len(b),len(set(a)&set(b))),(54,24,21))
    eq('241 code',a=={k[5:]:h for k,h in pins.items() if k.startswith('code/')},True)
    eq('peer',local['peer']['sources']==b and all(a[k]==b[k] for k in set(a)&set(b)),True)
    eq('additional package not in either code set',bool(set(PINS)&(set(a)|set(b))),False)
    eq('projector base config',local['projector']['provenance_base_dataset']['sha256'],pins['writer/base_dataset_provenance_cl133.py'])
    eq('projector reader config',local['projector']['read_config']['sha256'],pins['writer/wayformer_read_config.json'])
    cfg=json.loads(code['writer/wayformer_read_config.json'])
    eq('history,slots,start',(cfg['past_len'],cfg['max_num_agents'],int(cfg['starting_frame'])),(21,32,0))
    tree=ast.parse(code['code/project_r2.py'])
    eq('import needed before projector construction',[(v.module,i.name) for v in ast.walk(tree) if isinstance(v,ast.ImportFrom) and v.module=='cl131' for i in v.names],[('cl131','native_rows')])
    eq('history on remote',('project_r2.py' in b,'phase.py' in b),(False,False))
    for name in ['phase.py','build142.py','forward142.py','project_r2.py','attach241.py','split.py','control04.py','prechecks_r2.py','wfledger/history.py']:
        for node in ast.parse(code['code/'+name]).body:
            if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in {'_run','check_chain','project','lock_controls','recheck_projection','NativeProjector','one_window','batch','history_offer','cache_members','project_pin','lock_orders','speed_rows','save_cache'}:
                print('static reference',name,node.name,node.lineno,node.end_lineno)
    print('PC only. The extra three are not deployed by the 71-file installer. No access, no site probe, no import of the candidate.')
if __name__=='__main__':run()
