from context7 import *
import ast,hashlib,json,zipfile
def field(p,key):
 return ast.literal_eval(next(n.value for n in ast.parse(p.read_text('utf8')).body if isinstance(n,ast.Assign) and any(getattr(v,'id',None)==key for v in n.targets)))
st=R/'wft'
paths={'submit.py':st/'submit.py','ROOTS.tsv':identify('OB44'),'TRAIN_SHARDS_v1.txt':identify('ZW08'),'ref_xy30.py':identify('OB23')}
for k in ['ZW00','ZW01']:
 p=identify(k);paths['bound_origin/'+p.name]=p
for p in (R6/'wayformer').glob('*.py'):paths['wayformer/'+p.name]=p
for p in identify('WW52').parent.glob('*.py'):paths['wfledger/'+p.name]=p
for p in identify('WW57').parent.glob('*core.py'):paths[p.name]=p
for f in ['__init__','common','native_rows','semantics','cache_build']:
 paths['cl131/'+f+'.py']=T/'cl131_post_seed2_tools/tools/cl131'/(f+'.py')
code=field(identify('ZW00'),'CODE')
for k,h in code.items():
 assert sha(paths[k.replace('.','/')+('/__init__'if k=='wfledger'else '')+'.py'])==h
assert sha(identify('ZW08'))==field(identify('ZW01'),'SHARDS')
assert sha(identify('OB44'))==field(identify('ZX32'),'ROOTS_SHA')
assert sha(identify('OB05'))==field(identify('ZW00'),'V2')
assert sha(identify('OB06'))==field(identify('ZW00'),'BASIS')
assert sha(identify('ZW00')) in identify('ZW02').read_text('utf8') and sha(identify('ZW01')) in identify('ZW02').read_text('utf8')
sizes={}
for l in doc('ZW07'):
 m=re.match(r'ROOT (\S+) h5_bytes=(\d+) fl_bytes=(\d+) done_lzf_sha256=([0-9a-f]{64}) done_lzf=(\{.*\})',l)
 if m:sizes[m[1]]=(int(m[2]),m[4],json.loads(m[5]))
meta={}
roots=readtsv(identify('OB44'))
assert len(roots)==len(sizes)==100
assert [v['root_id'][9:] for v in roots]==[l for l in doc('ZW08') if l and not l.startswith('#')]
for v,r in zip(roots,json.loads(identify('OB05').read_bytes())['roots']):
 n,h,d=sizes[v['h5_dir']]
 assert d['h5_sha256']==v['artifact_sha256']==r['artifact_sha256'] and v['root_id']==r['root_id']
 assert int(v['h_count'])==r['h_count'] and v['identity_path'].endswith('/'+d['shard']+'/raw_identity.jsonl')
 meta[v['root_id']]=dict(bytes=n,done_sha=h,id_sha=v['identity_original_sha256'])
print('P10 size',sum(o['bytes']for o in meta.values()))
orig=field(identify('ZX32'),'ORIGINS'); pins=field(identify('ZX31'),'PINS')
for i,s in enumerate(sorted(orig)):
 p=identify('OB'+str(17+i))
 paths['P6_%d.json'%s]=p
 sources=json.loads(p.read_bytes())['files']
 loc={u['source']:u['sha256'] for u in sources}
 assert orig[s]['sha']==sha(p)
 for label,f in [('checkpoint','model'),('config','config')]:assert loc[orig[s][f]]==pins[s][label]
 assert all(row['source']==orig[s]['source']+'/'+row['name'][7:] for row in sources if row['name'].startswith('source/'))
 assert len([u for u in sources if u['name'].startswith('source/')])==17
p=st/'roots.json';p.write_bytes(json.dumps(meta,sort_keys=True).encode());paths[p.name]=p
for t,p in paths.items():
 if t.endswith('.py'):compile(p.read_bytes(),str(t),'exec',dont_inherit=True)
files={k:sha(v) for k,v in sorted(paths.items())}
p=st/'FILES.json';p.write_bytes(json.dumps(files,indent=1,sort_keys=True).encode());paths[p.name]=p
idx=st/'WFT_STAGED_INPUTS.tsv'
idx.write_bytes(('member\tsha256\tPC_path\n'+''.join(k+'\t'+sha(v)+'\t'+str(v)+'\n'for k,v in sorted(paths.items()))).encode())
z=W/'WFT_ENTRY_LOCAL.zip'
with zipfile.ZipFile(z,'w') as outzip:
 for k,v in sorted(paths.items()):outzip.writestr(zipfile.ZipInfo(k),v.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(z) as a:
 assert a.testzip()==None and all(a.read(k)==v.read_bytes() for k,v in paths.items())
b=st/'BUILD.sha256'
b.write_bytes(''.join(sha(x)+'  '+x.name+'\n'for x in [z,st/'FILES.json',idx,st/'submit.py']).encode())
print(len(paths),b.read_text('utf8'))
