"""No candidate imports, data access or live requests. Only static delta and transcript."""
from pathlib import Path as P
import ast,hashlib,json,zipfile,re
D=P(__file__).resolve().parent
T=D.parent
inputs={}
pins={}
def h(b):return hashlib.sha256(b).hexdigest()
def eq(n,x,y):
 print(n,'observed',x,'expected',y,flush=True)
 if x!=y:raise ValueError(n)
def orig(n,d):
 b=(T/n).read_bytes()
 eq(n,h(b),d)
 inputs[n]=d
 return b
n='cl_mainline_next_after1315_20261217/'
r=orig(n+'CLAIMS_NEXT_KEYAN10_AFTER_CL1315_r3.txt','1c330bcb808e59985fbd5569a56d2a18898e23c01be8c277ac1499663a9ba55b').decode().splitlines()
eq('claim',r[-1],'RESULT: PASS')
eq('bound',r[1].split()[-1],h(orig(n+'NEXT_KEYAN10_AFTER_CL1315_r3.md','4beef19cd963e7143df066746afe76fb41d43602fda7c0d788a8b0c252592148')))
orig('cl1315_keyan10/wf2/READS.tsv','9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712')
orig('cl1304_keyan10_execution/wayformer/ADMIN39.tsv','43e386983d1903321143ff33bb1ec913ab37adec7745a00c7fde7a5f3584409c')
orig('cl1312_wf_a_site/WF-A-CL1312-a01/custody.json','eda757a31d2501e7a98d7293603bd4e11374cbd85f4686a163792cfee88c35a9')
orig('cl1314_wf9_parent/RECEIPT_WF9_9654.json','7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5')
orig('cl1314_wfo/entry/FILES.json','1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f')
u='cl131_post_seed2_tools/phase_b/ssh_log/9660_10.4.42.241/'
meta=json.loads(orig(u+'meta.json','b8cb0ec7a3ad04aea21cde6016720a820e2b05351a5c6945a82075122aee6bf2'))
eq('site',(meta['host'],meta['rc'],meta['n']),('10.4.42.241',0,9660))
out=orig(u+'stdout.txt',meta['stdout_sha256']).decode().splitlines()
eq('GPU0',out[0].split(', ')[:2],['0','GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'])
eq('identity',out[3:6],['newslab-server-241','thsxw','1000090'])
eq('runtime and P5',[v.split()[0] for v in out[-3:-1]],out[-4].split()[1:])
print('occupancy observed',out[7:out.index(next(x for x in out if x.startswith('MemTotal')))],'expected observation only')
layout=orig('cl1316_keyan10/wf/LAYOUT.tsv','b5978e57804682fe8ac268ae8d6d4b293501f5bcca6d1b6387ad2c3791e1779d')
defs={}
for line in layout.decode('utf-8-sig').splitlines():
 d,rel,n=line.split('\t')
 if not (n.startswith('cl1316_wf_main/') or n.startswith('cl1316_keyan10/wf/')):continue
 b=orig(n,d)
 if n.startswith('cl1316_wf_main/'):pins[P(n).name]=d
 tree=ast.parse(b,filename=n,feature_version=(3,10))
 eq(n+' syntax',isinstance(tree,ast.Module),True)
 for node in ast.walk(tree):
  if isinstance(node,ast.FunctionDef):
   args=node.args.args
   defs[node.name]=len(args)-int(bool(args) and args[0].arg=='self')
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='BOOT' for t in node.targets):
   eq('child syntax',isinstance(ast.parse(node.value.value),ast.Module),True)
eq('operator modules',sorted(pins),['bound.py','operator_main.py','original_release.py','supervisor.py'])
for k,v in dict(authenticate=1,verify_original=5,execute=3,supervise=2,dispatch=1,bind_threshold=4,
 verified_pair_threshold=3,bind_private_exit_member=3,verified_stage_exit=2,bind_aggregate_member=2,
 verified_private_aggregate_root=0,private_stage=1,claim_annotations_once=3,authenticated_pair=2,
 authenticate_originals=2,authenticated_reservation=2,verify_bound_job_once=2,original_metadata_once=0,
 record_private_qualification=2,authenticated_nonlabel_snapshot=4,commit_nonlabel_member=5,
 reserve_or_join_exact_unit=2,verify_claim_context=6,keep_private_reference_deltas=3).items():
 eq(k+' arity',defs[k],v)
for n,d in {'site.sh':meta['request_sha256'],'INTERFACE.txt':'04417b09c34ee37293b5615e0a819a540abfa379b0a28ffc004242ceb403272b',
'bootstrap.py':'f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c',
'ADMISSION.txt':'a5614d0dda008ff58569d064852d341a3896bf164d867516163f9633f9d785b7',
'SCOPE.txt':'14626732f8b88ac115f2965a3843e9f96d02d5c21ac7c5415c9d0a2855f217a7'}.items():
 eq(n,h((D/n).read_bytes()),d)
 pins[n]=d
eq('bootstrap syntax',isinstance(ast.parse((D/'bootstrap.py').read_bytes()),ast.Module),True)
for n in ('audit.py','records/site.txt'):pins[n]=h((D/n).read_bytes())
log=next((P.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
print('own transcript',log.name,'CL1316 dispatch through invocation, literal tool text only; limitations SCOPE')
for i,line in enumerate(log.open(encoding='utf8'),1):
 if not on and 'As WF original operator implement' in line:on=True;print('from',i)
 if not on:continue
 q=json.loads(line).get('payload',{})
 if q.get('type') not in ('custom_tool_call','function_call'):continue
 s=str(q.get('input',q.get('arguments','')))
 print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expected [] except scanner literals or observer paths')
body=dict(status='PC_STATIC_ONLY_GPU0_OCCUPIED',authorized=False,files=pins,inputs=inputs,entry='bootstrap.enter',release=False)
with (D/'CHAIN.json').open('xb') as f:f.write((json.dumps(body,indent=1,sort_keys=True)+'\n').encode())
with zipfile.ZipFile(D/'REVIEW.zip','x',zipfile.ZIP_DEFLATED) as z:
 for n in ['CHAIN.json',*pins]:z.write(D/n,n)
with zipfile.ZipFile(D/'REVIEW.zip') as z:
 for n,d in pins.items():eq(n+' archive',h(z.read(n)),d)
for n in ('audit.py','CHAIN.json','REVIEW.zip'):print(n,h((D/n).read_bytes()))
