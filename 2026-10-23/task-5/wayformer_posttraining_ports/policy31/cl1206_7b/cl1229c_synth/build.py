"""Offline CL1229C exact script and inventory construction. No study imports."""
import ast,hashlib,json,pathlib,difflib,zlib,base64,re
P=pathlib.Path
z=P(__file__).resolve().parent
old=z.parent/'cl1229_rehearsal'
p=old/'package'
o=z.parent/'cl1229b_offline'
root='/home/thsxw/cl788/cl1229c_synth'
previous='/home/thsxw/cl788/cl1229_synth_r2'
def h(b):return hashlib.sha256(b).hexdigest()
def j(path):return json.loads(path.read_bytes())
def js(v):return (json.dumps(v,sort_keys=True)+'\n').encode()
def change(s,x,y):
    assert s.count(x)==1,x
    return s.replace(x,y)
def write(name,data):
    dest=z/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:f.write(data)
    assert dest.read_bytes()==data
    return h(data)
prior=j(old/'deployment.json')
assert len(prior['rows'])==48
for row in prior['rows']:
    assert row['expected']==row['before_run']==row['landed']==h(P(row['local']).read_bytes())
assert h((old/'remote.py.in').read_bytes())=='e8668f1e7e305ea0db75437ead8b908fb8065b85150df2b6e8b5c40d4a9bbaee'
assert h((old/'remote.template').read_bytes())=='4950632d6599e85bacac58c0a901fe8100cc7cd806db7640351b1f868e288fd7'
cand=o/'supervisor.py'
c=cand.read_bytes().decode()
assert h(c.encode())=='9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8'
docs=[];table={};diffs=[];objects={}
def add(name,source,data=None):
    before=source.read_bytes()
    if data is None:data=before
    assert not any(t in data for t in (previous.encode(),b'/home/thsxw/cl788/wf1206'))
    if name.endswith('.py'):ast.parse(data)
    if before!=data:
        diffs.extend(difflib.unified_diff(before.decode().splitlines(True),data.decode().splitlines(True),str(source),root+'/'+name))
    assert name not in objects
    objects[name]=data
    table[name]=h(data)
    docs.append(dict(source=str(source),source_sha256=h(before),local=str(z/'package'/name),expected=h(data),target=root+'/'+name))
def supervisor(system):
    s=change(c,"if b['mode'] not in ('standin', 'real'):",f"if b['mode']!='standin' or system!={system} or b.get('fixture') is not None:")
    key="    pub = os.path.join(run_root, 'public', launch_id)"
    if system==20261229:
        guard=f"""    if run_root not in ('{root}/runs/trial_A','{root}/runs/trial_B') or binding_path!='{root}/20261229.json':
        return 2
"""
    else:
        guard=f"""    if launch_id not in ('nf','unknown','bad') or run_root!='{root}/cases/'+launch_id or binding_path!=run_root+'/mock_binding.json':
        return 2
"""
    s=change(s,key,guard+key)
    assert s[s.index('def _run('):]==c[c.index('def _run('):]
    return s.encode()
order=j(o/'impact.json')['standin']['order']
main=supervisor(20261229)
assert h(main.replace(root.encode(),previous.encode()))==j(o/'impact.json')['standin']['supervisor_proposed']
for name in order:
    n='code/'+name
    if name=='cl449/supervisor.py':add(n,cand,main)
    else:add(n,p/n,(p/n).read_bytes().replace(previous.encode(),root.encode()))
for n in ['simulate.py','exercise.py','code/tests/standin_data.py']:
    add(n,p/n,(p/n).read_bytes().replace(previous.encode(),root.encode()))
for n in ['branch_check.py','sequence.py']:add(n,z/n)
branch=tuple('cl449/'+n+'.py' for n in ['__init__','codefiles','receipt','wire','supervisor','worker','realbind'])
for name in branch:
    n='branch/'+name
    f=p/'code'/name
    if name=='cl449/supervisor.py':add(n,cand,supervisor(20261230))
    elif name=='cl449/worker.py':add(n,z/'record_worker.py')
    elif name=='cl449/codefiles.py':
        raw=f.read_bytes().decode()
        add(n,f,(raw[:raw.index('CODE_FILES =')]+ 'CODE_FILES = '+repr(branch)+raw[raw.index('\n\n\ndef sha256_file'):]).encode())
    else:add(n,f)
def manifest(prefix,order):
    return ''.join('%s  %s\n'%(table[prefix+'/'+n],n) for n in order).encode()
m=manifest('code',order);q=manifest('branch',branch)
platform=j(p/'platform.json')
platform.update(manifest=h(m),branch_manifest=h(q))
add('platform.json',p/'platform.json',js(platform))
count=len(table)
add('files.json',z/'build.py',js(table))
ft=table['files.json']
assert count==56 and len(objects)==57
payload=base64.b64encode(zlib.compress(js({k:base64.b64encode(v).decode() for k,v in objects.items()}),9)).decode()
scripts={}
for cmd in ('place','run','collect'):
    py=(old/'remote.py.in').read_bytes().decode().replace(previous,root).replace('@@MODE@@',cmd).replace('@@SHA@@',ft).replace('@@PLATFORM@@',json.dumps(platform) if cmd!='collect' else 'None')
    py=py.replace('len(items)==47','len(items)==56').replace('z/"result.json"','z/"summary.json"').replace('z/"exercise.py"','z/"sequence.py"').replace('cl1229_synthetic','cl1229c_evidence').replace('"ONCE.json",','"cases","summary.json","ONCE.json",')
    py=change(py,'  print("CHECK",n,sha(raw))','  need(stat.S_IMODE((z/n).stat().st_mode)==0o600)\n  print("CHECK",n,sha(raw),"0600")')
    py=change(py,' private()\n statfs=', ' private()\n print("PRIVATE",z,"0700",z.stat().st_uid)\n statfs=')
    py=change(py,'  pk.append([d.metadata["Name"],d.version,sha(r.read_bytes())])','  pk.append([d.metadata["Name"],d.version,sha(r.read_bytes())])\n  print("PACKAGE",str(r),pk[-1][2])')
    py=change(py,' print("RUNTIME",len(pk),sha(json.dumps(pk).encode()))',' print("EXE",sys.executable,sha(P(sys.executable).read_bytes()))\n print("RUNTIME",len(pk),sha(json.dumps(pk).encode()))')
    assert "'" not in py
    compile(py,cmd,'exec')
    text=(old/'remote.template').read_bytes().decode().replace(previous,root).replace('@@CODE@@',py).replace('@@EXE@@',platform['python'][2]).replace('@@PAYLOAD@@',payload if cmd=='place' else '')
    assert previous not in text and '@@' not in text
    scripts[cmd+'.sh']=text.encode()
for name,data in objects.items():write('package/'+name,data)
for name,data in {'success.manifest.sha256':m,'branch.manifest.sha256':q,'landing.json':js(docs),'changes.diff':''.join(diffs).encode(),**scripts}.items():
    print(name,write(name,data))
print('files',count+1,'exec_table',ft)
print('corrected _run identical',h(c[c.index('def _run('):].encode()))
