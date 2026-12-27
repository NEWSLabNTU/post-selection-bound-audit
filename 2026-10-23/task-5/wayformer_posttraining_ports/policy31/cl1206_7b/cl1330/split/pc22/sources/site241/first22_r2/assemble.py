"""Rebuild a separate unbound 241 candidate, with no study materials."""
import hashlib,io,json,csv,zipfile
from pathlib import Path
P=Path(__file__).resolve().parent
A=P.parent
T=P.parents[8]
F=A/'first22'
AP=T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc'
C=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
def need(ok):
    if not ok:raise ValueError('identity')
def H(b):return hashlib.sha256(b).hexdigest()
def raw(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def doc(obj):return (json.dumps(obj,sort_keys=True,indent=2)+'\n').encode()
def put(n,b):
    with (P/n).open('xb') as f:f.write(b)
    need((P/n).read_bytes()==b)
    print(n,H(b))
cfg=json.loads(raw(F/'RECIPE.json','cd11277a8b242308a4216da0806d19997f6fbb52ad828cc4dcb951561782f70b'))
base=raw(F/'COLD.tsv','8e36938c5fc4cc664dd1cfd7a40d29ac36890147bf42633994ff7b91537ea05c').decode()
with zipfile.ZipFile(io.BytesIO(raw(F/'COLD.zip','22840e443ccc961eb727284f1ff27177b794735097328ed74d4924293bbfc561'))) as z:
    assets={n:z.read(n) for n in z.namelist()}
need(base==''.join(H(b)+'\t'+n+'\n' for n,b in sorted(assets.items())))
table=raw(A/'close_r2/SOURCES.tsv','a7603159aa9b2188246a8c604c8932f35e9b9dfae6f905d2da1c946e2e956062')
sources={r['relative_to_code']:Path(r['candidate_on_PC']) for r in csv.DictReader(io.StringIO(table.decode('utf-8-sig')),delimiter='\t')}
def add(path,h):
    key='code/'+path.name
    assets[key]=raw(path,h)
    sources[path.name]=path
add(C/'phase.py','0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa')
add(C/'bind241_r4.py','6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e')
add(C/'channel30.py','4b9b956f6ebc5313631515b3c19ef7305b3f6567ef20f871867c0ce0ab6b2a87')
add(C/'prior30.py','ba718851af19bcb148a6c0180ef2d00db0e0ae116cbce8b1825ea65ccbaa7d88')
add(C/'relay30.py','93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e')
add(F/'port241.py','222b86ee903766f73702dcfeb372571d4d75cc498b3dcc7dfd51c7d476870566')
add(AP/'ref22/actions.py','84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2')
add(AP/'ref22/bridge.py','40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d')
need(len(sources)==54)
for n,src in sources.items():
    b=assets['code/'+n]
    need(b==src.read_bytes())
    compile(b,n,'exec')
cfg['sources']={n:H(assets['code/'+n]) for n in sorted(sources)}
table2='relative_to_code\tsha256\tcandidate_on_PC\n'+''.join(n+'\t'+h+'\t'+str(sources[n])+'\n' for n,h in cfg['sources'].items())
identity=raw(L/'10436_10.4.42.241/stdout.txt','d131e556fee52b64d4cbbbc7ae6f4754fe153127ba5a0257b37801a5cf8a6669').decode().splitlines()
cpu=raw(L/'10437_10.4.42.241/stdout.txt','3140d89af389239a5acb4a94184583edc050c36c01f52762bf9cf08d953d53d2').decode().splitlines()
host=json.loads(identity[2].removeprefix('identity '))
info=json.loads(identity[7].removeprefix('env '))
pkg=json.loads(raw(P.parents[5]/'fit241/sign.json','9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9'))['packages']
need(len(pkg)==info['count']==166 and H(json.dumps(pkg,sort_keys=True,separators=(',',':')).encode())==info['recordset'])
need(host['exe']==cfg['python'] and host['host']==cfg['host'] and host['uid']==1000090 and host['boot'] in cpu[2])
need(cpu[1]==cfg['root']+' absent' and cpu[5].startswith('Model name:'))
deps=json.loads(raw(AP/'RUNTIME_FILES_10437.json','d4d0de647130e0cd1348542270a72a4a761ae1cb07dd1117e6df0fc4ea7ba9e1'))
w=cfg['writer_static']
roots=[w['unitraj_root']+'/unitraj',w['source_roots'][1]+'/scenarionet',w['source_roots'][0]+'/metadrive']
need([sum(t['path'].startswith(r+'/') for t in deps) for r in roots]==[5,76,708])
need(len(deps)==len({x['path'] for x in deps})==789)
need(all(set(t)=={'path','sha256'} and len(bytes.fromhex(t['sha256']))==32 for t in deps))
need(all(any(t==dict(path=w['unitraj_root']+'/'+n,sha256=h) for t in deps) for n,h in w['unitraj_source_sha256'].items()))
deps.extend(dict(path=w['e_dir']+'/'+n,sha256=h) for n,h in sorted(w['e_sha256'].items()))
need(len(deps)==796)
env=dict(python=host['python'],arch=host['machine'],uname=host['kernel'],exe_sha256=host['sha'],
         cpu_model=cpu[5].split(':',1)[1].strip(),runtime_files=deps,recordset=info['recordset'],count=166)
assets['config/environment.json']=doc(env)
cfg['environment']=dict(path=cfg['root']+'/config/environment.json',sha256=H(doc(env)))
directory='/home/thsxw/cl999_ho7b_decision/transfer'
cfg['selected_csv']['path']=directory+'/list_ho7b.csv'
need(H((cfg['selected_csv']['sha256']+'\n').encode())=='a0a89a0db687c37831abf33880bf7079ebce01c0766d7ca6d3f803aafd0ffc9b')
cfg['input_roots']=[cfg['origin']+'/scenes',directory,w['e_dir']]+roots
need(cfg['state']=='UNBOUND' and 'roster' not in cfg and w['limit_bytes'] is None)
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as z:
    for n,b in sorted(assets.items()):z.writestr(zipfile.ZipInfo(n),b)
with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as z:
    need(len(z.namelist())==64 and all(z.read(n)==b for n,b in assets.items()))
put('COLD.zip',buf.getvalue())
put('COLD.tsv',''.join(H(b)+'\t'+n+'\n' for n,b in sorted(assets.items())).encode())
put('SOURCES.tsv',table2.encode())
put('RECIPE.json',doc(cfg))
put('environment.json',doc(env))
