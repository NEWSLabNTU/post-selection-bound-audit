"""PC static delta. No imports of workflow modules."""
import ast,hashlib,json,re,zipfile
from pathlib import Path as P
D=P(__file__).resolve().parent
T=D.parent
inputs={}
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
 print(k,'observed',a,'expected',b,flush=True)
 if a!=b:raise ValueError(k)
def orig(name,h):
 raw=(T/name).read_bytes()
 eq(name,sha(raw),h)
 inputs[name]=h
 return raw
def save(n,x):
 with (D/n).open('xb') as f:f.write((json.dumps(x,sort_keys=True,indent=1,ensure_ascii=False)+'\n').encode())
def wire(x):return (json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()
K='cl_mainline_next_after1316_20261217/'
claims=orig(K+'CLAIMS_NEXT_KEYAN10_AFTER_CL1316_r2.txt','a625232e45e499ed1e52c1af86c2ea346af908fe97a7c9a408598cfc8b859801').decode().splitlines()
eq('claims',claims[-1],'RESULT: PASS')
eq('receipt binding',sha(orig(K+'NEXT_KEYAN10_AFTER_CL1316_r2.md','6d381a6729ec5acb3b76f911656cdd6953e10417c44f3d099bd522a47a89b37f')),claims[1].split()[-1])
A='cl1316_wf_main/'
B='cl1318_wf_main/'
C='cl1316_keyan10/'
orig(C+'work/rv16b.txt','6964dc1826bb83a060a43802a00ca5c8f9f2e9c95a1dac7c6c381b032c47a9c6')
orig(C+'SUMMARY_CL1316_r2.md','83dc1706ab028fa70a06602b911534504f4f45b5452c7d8568e66e870b93c038')
prior=json.loads(orig(A+'CHAIN.json','4c6904838cb8df268b10d0524a2ce9399be60cc0a3c325c703e36cdba6ccf862'))
boot=orig(A+'bootstrap.py','f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c')
eq('unchanged external bootstrap',sha(boot),prior['files']['bootstrap.py'])
orig(B+'SCOPE18.txt','f985163ca133bafa2113cfd8ef711cf6477bfe4fcdcb16da9621f6f2cde8bf9e')
orig(B+'DELTA.diff','98cff5ee2a91602b4e59f2d30175d75dc1e831d48a95574007dccb6537df4476')
old=orig(A+'supervisor.py',prior['files']['supervisor.py'])
new=orig(B+'supervisor.py','ad60d96ded2501ea736e719e91542e22cd2a8d40db66b55e5e13f46544292579')
prev=orig(C+'wf/LAYOUT.tsv','b5978e57804682fe8ac268ae8d6d4b293501f5bcca6d1b6387ad2c3791e1779d')
layout=orig(B+'LAYOUT.tsv','841150c31cfe20a06413b4f1ce2f878332baf3c2fb348e5f394aad2df8df4119')
row=lambda raw,folder:(sha(raw)+'\twf16/supervisor.py\t'+folder+'supervisor.py').encode()
eq('one old mapping',prev.count(row(old,A)),1)
eq('delta only',sha(prev.replace(row(old,A),row(new,B))),sha(layout))
items=[l.split('\t') for l in layout.decode('utf-8-sig').splitlines()]
code={n:h for h,n,_ in items if n.startswith('wf16/')}
eq('total runtime review-only',(len(items),len(code),sum(n.startswith('review_only/') for _,n,_ in items)),(83,76,7))
admin={P(k).name:(k,v) for k,v in prior['inputs'].items() if P(k).name in ('ADMIN39.tsv','custody.json','RECEIPT_WF9_9654.json')}
eq('inherited admin pins only',len(admin),3)
code.update({'admin/'+n:h for n,(_,h) in admin.items()})
eq('independent',code['wf16/readers39/independent.py'],'df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9')
eq('external release source',code['wf16/original_release.py'],prior['files']['original_release.py'])
for marker in (b'SEAL=fcntl.',b'class Streams:'):
 a=old.split(marker)[0] if marker.startswith(b'SEAL') else old.split(marker)[1]
 z=new.split(b'# 241 unitraj')[0] if marker.startswith(b'SEAL') else new.split(marker)[1]
 eq('outside delta '+str(marker),sha(z),sha(a))
tree=ast.parse(new,feature_version=(3,10))
constants={}
for n in tree.body:
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Tuple):
  constants.update(zip([x.id for x in n.targets[0].elts],ast.literal_eval(n.value)))
eq('explicit ABI count',len(constants),8)
eq('old missing lookups in new body',[x for x in ('os.memfd_create','fcntl.F_','os.MFD_') if x.encode() in new],[])
eq('preserved seal mask',sum(v for k,v in constants.items() if k.startswith('F_SEAL_')),15)
eq('both exact seal checks',new.count(b'fcntl.fcntl(fd,F_GET_SEALS)==SEAL'),2)
eq('single guarded allocation',new.count(b"fd=create(b'wf-private',MFD_ALLOW_SEALING|MFD_CLOEXEC)"),1)
def observation(n,fn,pin):
 prefix=f'cl131_post_seed2_tools/phase_b/ssh_log/{n}_10.4.42.241/'
 m=json.loads(orig(prefix+'meta.json',pin))
 eq('SSH result',(m['host'],m['n'],m['rc'],m['stderr_sha256']),('10.4.42.241',n,0,sha(b'')))
 orig(B+fn,m['request_sha256'])
 return orig(prefix+'stdout.txt',m['stdout_sha256']).decode()
site=observation(9665,'site18.sh','513ce4bd163dc5645d1f629784da8d100e213d54f95c8b2de5ccc55bc72ff74c')
abi=observation(9666,'abi18.sh','46411190fc5cc3211c8f648a25789a982e66dbb489d1bfcbbcf3b6a6b86c26ff')
eq('first incompatibility preserved','sealing_API observed (False, False, False)' in site,True)
eq('symbol observation','libc symbol, fcntl, pread, inheritable True True True True' in abi,True)
for k,v in constants.items():eq(k,int(re.search('^'+k+r' observed (\d+)',abi,re.M)[1]),v)
eq('matched observed items',sum(x.split(' observed ',1)[1].split(' expected ')[0]==x.split(' expected ')[-1] for x in site.splitlines() if ' observed ' in x and ' expected ' in x and 'unused expected unused' in x),14)
avail=int(re.search(r'memavailable_bytes observed (\d+)',site)[1])
space,ino=map(int,re.search(r'home_available_bytes_inodes observed \((\d+), (\d+)\)',site).groups())
eq('home gross O floor',(space>=10*2**30,ino>=18000),(True,True))
costs=dict(available=avail,hp=74987715475,wf=7144328420,combo_increment=42229316,
 strict_remaining=avail-74987715475-7144328420-42229316-1,order_buffers=3*(148468*30*2*8+5858*4),
 draw=20000*5858*8,draw_reference=2000*5858*8,home=space,inodes=ino)
print('planning only, do not double charge overlapping buffers; CPU stagger if necessary',costs)
save('PREPARED.json',dict(authority=False,issued=False,release=False,operator='01a27483-73bf-7a93-9cc9-e91ebdeb2a23',
 host='newslab-server-241',uid=1000090,code_root='/home/thsxw/WF-MAIN-CL1313-a01.entry',layout=sha(layout),
 historical_reads_only=prior['inputs']['cl1315_keyan10/wf2/READS.tsv'],bootstrap_external=sha(boot),
 code=code,code_sha_as_in_original_release=sha(wire(code)),inherited_admin=admin,observation=costs))
log=next((P.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
print('current thread tool strings, no eval expansion, until audit18 invocation',log.name)
for i,line in enumerate(log.open(encoding='utf8'),1):
 if not on and '核清还是否有阻止先O' in line:on=True;print('from',i)
 if not on:continue
 q=json.loads(line).get('payload',{})
 if q.get('type') not in ('custom_tool_call','function_call'):continue
 s=str(q.get('input',q.get('arguments','')))
 print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expect [] except account and scanner strings')
files={k:sha((D/k).read_bytes()) for k in ('supervisor.py','DELTA.diff','LAYOUT.tsv','DELTA_SCOPE.txt','site18.sh','abi18.sh','records/site18.txt','records/abi18.txt','make_delta.py','SCOPE18.txt','audit18.py','PREPARED.json')}
save('CHAIN.json',dict(status='ONE_FILE_PC_DELTA_REVIEW_REQUIRED',inputs=inputs,files=files))
with zipfile.ZipFile(D/'REVIEW.zip','x',zipfile.ZIP_DEFLATED) as z:
 for name in ['CHAIN.json',*files]:z.write(D/name,name)
with zipfile.ZipFile(D/'REVIEW.zip') as z:
 for n,v in files.items():eq(n,h0:=sha(z.read(n)),v)
for k in ('PREPARED.json','CHAIN.json','REVIEW.zip'):print(k,sha((D/k).read_bytes()))
