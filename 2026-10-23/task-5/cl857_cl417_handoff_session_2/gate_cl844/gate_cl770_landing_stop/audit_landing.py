import ast, base64, hashlib, json, re, zipfile
from pathlib import Path
T=Path(__file__).resolve().parents[3]
P=T/'cl770_cl417_eval_implementation/cl770_recovery_stage1_generation_01'
G=Path(__file__).parent
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(p.read_bytes())
checks={}
def check(k,v):
    checks[k]=bool(v)
    assert v,k
report=(P/'DELIVERY_CL770_STAGE1_LANDING_STOP.md').read_text(encoding='utf-8')
for key,name,pin in re.findall(r'^(C\d+) \| sha \| (.*?) \| ([a-f0-9]{64})$',report,re.M): check(key,sha((T/name).read_bytes())==pin)
freeze=read(P/'records/execution_freeze.json')
for name,pin in freeze['files'].items(): check('freeze:'+name,sha((P/name).read_bytes())==pin)
manifest=(T/'cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/TARGET_PACKAGE_ENV_FIX_01.sha256').read_bytes()
expected={n:h for h,n in (x.split('  ') for x in manifest.decode().splitlines())}
with zipfile.ZipFile(P/'stage1_payload_73.zip') as z:
 check('zip_names',len(z.namelist())==73 and set(z.namelist())==set(expected)|{'TARGET_PACKAGE_ENV_FIX_01.sha256'})
 check('zip_bytes',all(sha(z.read(n))==h for n,h in expected.items()) and z.read('TARGET_PACKAGE_ENV_FIX_01.sha256')==manifest)
code=(P/'site_stage1.py').read_text(encoding='utf-8')
requests=read(P/'records/requests.json')['requests']
for role,entry in requests.items():
 text=(P/entry['filename']).read_text(encoding='utf-8')
 check('embedded:'+role,text.endswith(code+'\nCL770_STAGE1_PYTHON\n'))
 # Parse the binding prelude without executing any remote code.
 pre=text.split("<<'CL770_STAGE1_PYTHON'\n",1)[1].split(code,1)[0]
 bindings={node.targets[0].id:ast.literal_eval(node.value) for node in ast.parse(pre).body}
 check('bindings:'+role,bindings['EXPECTED_MANIFEST']==sha(manifest) and bindings['EXPECTED_LAUNCHER']==expected['run_generated_target.sh'])
 if role=='land': check('embedded_zip',base64.b64decode(bindings['ZIP_PAYLOAD'])==(P/'stage1_payload_73.zip').read_bytes())
streams={}
legacy=re.compile(rb'^\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)$',re.M)
for role,num in [('land',5210),('failure',5211)]:
 d=T/f'cl131_post_seed2_tools/phase_b/ssh_log/{num}_10.4.42.241'
 m=read(d/'meta.json'); b=(P/f'records/{role}_wrapper.stdout.txt').read_bytes()
 check('request:'+role,sha((d/'request.txt').read_text(encoding='utf-8').encode())==m['request_sha256']==requests[role]['sha256'])
 for channel in ['stdout','stderr']:check(channel+':'+role,sha((d/f'{channel}.txt').read_bytes())==m[channel+'_sha256'])
 check('rc:'+role,m['rc']==0 and m['host']=='10.4.42.241' and m['n']==num)
 check('crlf_bug:'+role,not legacy.findall(b) and legacy.findall(b.replace(b'\r\n',b'\n'))==[(str(num).encode(),b'0')])
 streams[role]=(d/'stdout.txt').read_text(encoding='utf-8')
def rows(role,label):return [json.loads(x[len(label)+1:]) for x in streams[role].splitlines() if x.startswith(label+' ')]
site,=rows('land','SITE_BEFORE');ident,=rows('land','IDENTITY')
check('environment',ident['observed']==ident['expected'])
check('space_absence',site['scratch_free']>=536870912 and all(site['roots_absent'].values()))
for role,land,state in zip(['healthy','fault'],rows('land','LANDED'),rows('failure','FAILURE_READBACK')):
 check('land:'+role,land['role']==state['role']==role and land['package']['files']==expected and land['package']['manifest_sha256']==sha(manifest))
 check('ungenerated:'+role,not state['absent'] and not any(state['named_outputs'].values()) and not state['saved_outputs'] and set(state['markers'])=={'stage1_landing_started.json','stage1_landing_closed.json'})
 for name,record in state['markers'].items():
  b=base64.b64decode(record['raw_base64']); obj=json.loads(b)
  check('marker:'+role+name,sha(b)==record['sha256'] and (P/'readback_landing'/role/name).read_bytes()==b)
  if 'started' in name:check('writer_exited:'+role,record['recorded_identities_live']=={'writer':False})
  else:check('closed:'+role,obj['package']==land['package'])
check('calls',read(P/'records/stage1_outcome.json')['calls']==['land','failure'])
out={'checks':checks,'count':len(checks),'status':'PASS','limits':'saved original evidence only; no network; no production or generation execution'}
(G/'AUDIT_LANDING.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'count':len(checks),'status':'PASS','audit_sha256':sha((G/'AUDIT_LANDING.json').read_bytes())}))
