import json,hashlib,ast,pathlib
P=pathlib.Path
z=P(__file__).resolve().parent
a=z.parent/'fit241'
base='/home/thsxw/cl788/wf1206/'
env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def need(v):
 if not v:raise ValueError('local binding conflict')
s=j(a/'sign.json')
assertions={'sign.json':'9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9','launch241.py':s['launcher']}
code={}
rows={}
def add(path,ref,expected,kind):
 if path in rows:
  need(rows[path][1]==expected)
  return
 rows[path]=[str(ref),expected,kind]
src=ast.parse((a/'code/cl449/codefiles.py').read_bytes())
order=ast.literal_eval(next(n.value for n in src.body if isinstance(n,ast.Assign) and n.targets[0].id=='CODE_FILES'))
for k,d in s['systems'].items():
 n=k+'.json'
 need(h(a/n)==d['binding'])
 assertions[n]=d['binding']
 assertions['plan.md']=d['plan']
 b=j(a/n)
 if code:need(b['code']==code)
 code=b['code']
 need(set(code)==set(order) and len(order)==43 and code['launch/blindfit_launch.sh']==s['shell'])
 need(hashlib.sha256(''.join('%s  %s\n'%(code[i],i) for i in order).encode()).hexdigest()==d['manifest'])
 x=b['inputs'];lab=b['labels']
 for field,sub,key in [('features_dir','MANIFEST.json','features_manifest_sha256'),('folds_csv','','folds_csv_sha256'),('ledger_dir','INDEX.json','ledger_index_sha256'),('ledger_dir','HEADER.json','ledger_header_sha256'),('cache_dir','INDEX.json','cache_index_sha256'),('eval_window_list','','eval_window_list_sha256')]:
  add(x[field]+('/'+sub if sub else ''),a/n,x[key],'deferred')
 for file,dig in x['features_files'].items():add(x['features_dir']+'/'+file,a/n,dig,'deferred')
 for f in ['h5','groups','unlock','release']:add(lab[f+'_path'],a/n,lab.get(f+'_sha256',d.get(f)),'deferred')
 add(base+'authority/'+k+'.owner.json',a/'launch241.py',None,'deferred')
 add(x['ledger_dir']+'/<members from protected index>',a/n,None,'deferred')
 add('identity-only:'+x['run_id']+' checkpoint (not opened by fit)',a/n,x['checkpoint_sha256'],'deferred')
for rel,digest in [*assertions.items(),*(('code/'+r,code[r]) for r in order)]:
 need('..' not in rel and not rel.startswith('/') and h(a/rel)==digest)
 add(base+rel,a/rel,digest,'project')
need(s['python'][0]==env+'/bin/python')
add(s['python'][0],a/'sign.json',s['python'][2],'interpreter')
obj=dict(rows=rows,order=order,manifest=d['manifest'],packages=s['packages'],python=s['python'])
with (z/'expected.json').open('x') as f:json.dump(obj,f,indent=1)
project=[p for p,r in rows.items() if r[2]=='project']
text=(z/'readonly.template').read_text().replace('@@PATHS@@',repr(project)).replace('@@EXE@@',s['python'][2])
with (z/'readonly.sh').open('x',newline='\n') as f:f.write(text)
print(len(project),len(s['packages']),len(rows)-len(project)-1,d['manifest'])
print('expected',h(z/'expected.json'),'request',h(z/'readonly.sh'))
