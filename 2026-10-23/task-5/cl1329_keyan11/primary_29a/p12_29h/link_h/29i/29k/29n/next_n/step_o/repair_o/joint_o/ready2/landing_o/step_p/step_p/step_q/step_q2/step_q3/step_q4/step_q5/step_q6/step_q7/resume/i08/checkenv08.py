from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[23]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "5327": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "5328": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5329": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5331": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "5449": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "8005": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/side4.py",
  "dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0"
 ],
 "8414": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "8862": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o\\ready2\\issuance_o\\step_p\\step_q\\step_q2\\r2\\step_q3\\phase.py",
  "df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b"
 ],
 "9106": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o\\joint_o\\ready2\\landing_o\\step_p\\step_p\\step_q\\step_q2\\deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "9108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "9137": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/pack07.py",
  "08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da"
 ],
 "9138": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/foreground07.py",
  "48b550a0d598f6cf0e2e23961c0cf6b475e2241c4e893b996926868fe610db99"
 ],
 "9300": [
  "cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30I.md",
  "447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf"
 ],
 "9301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30I.txt",
  "3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e"
 ],
 "9302": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_ND_29Q08_30I_register.json",
  "eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7"
 ],
 "9314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/REVIEW_I.md",
  "051097366681fecf93a6db91831bd019a839c8bdad019b30aff2b754d1ba0c2a"
 ],
 "9315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/CLAIMS_REVIEW_I.txt",
  "4b4dcf0981e7aba018a76b40485a198edd2d2693821d402e6fca9777cc0c347c"
 ],
 "9317": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/SOFTWARE08.tsv",
  "c162c3c8447008a85d561a4fc1f5de10ae5012b6930e60db0b0fe94a87d2e5f0"
 ],
 "9326": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ],
 "9334": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/SW08_PINS.tsv",
  "1691070a9d14a1362f6a02a66513ea5dd884d99d02dd3f6112c22a34bd3c834f"
 ],
 "9336": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/envsrc08.txt",
  "f20d78baa746ba8bbb8901ea8c1961a0f5cdd8fba311ab476bb79f1df0684549"
 ],
 "9338": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/records/depend08.txt",
  "3cc3e003c87f0b1190c898367eb3b72b4bfad60d9e237252d2e3f64872a6855f"
 ],
 "9339": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/env08.py",
  "36cbb580c61a291e56f6c544e83e4865bbe4eff94d3bbd1c694802a460ee58a7"
 ],
 "9340": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/i08/numpy08.py",
  "908a6ca66dcc69450c5c259cfd22012a7de5e3c1e7f31c876a83adae27cd8dd1"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import ast, importlib.util, json, os, re, subprocess, sys, types
def h(b):return hashlib.sha256(b).hexdigest()
def src(i):
    path,pin=ref[str(i)]
    b=(T/path).read_bytes()
    ck('source '+str(i),h(b)==pin,True)
    return b
def eq(k,a,b):ck(k,a==b,True)
def key(i):return Path(ref[str(i)][0]).name
def field(b,name):
    t=next(n for n in ast.parse(b).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')==name)
    return ast.literal_eval(t.value)
def member(b,name):
    t=next(n for n in ast.parse(b).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')==name)
    return frozenset(ast.literal_eval(t.value.args[0]))
def denied(k,fn):
    try:fn()
    except ValueError:ck(k,'reject','reject')
    else:ck(k,'accept','reject')

verified(9300,9301)
verified(9314,9315)
ck('registered 08',json.loads(src(9302))['admitted_ns'],1798605573803999200)
sw=raw(9334)
rows=[l.split('\t') for l in sw[1:]]
prev={n:p for _,n,_,p in rows}
ck('all ordinary pins',len(prev),18)
new=raw(9317)
env08=types.ModuleType('env08')
exec(compile(src(9339),'env08.py','exec',dont_inherit=True),vars(env08))
cfg=src(9137)
front=src(9138)
entry=env08.launcher(cfg)
stage=env08.foreground(front)
for n,b in [('launcher',entry),('foreground',stage)]:
    compile(b,n,'exec',dont_inherit=True)
def head(b):return next(l for l in b.splitlines() if l.startswith(b'/usr/bin/env -i '))
patch=b' OPENBLAS_MAIN_FREE=1 GOTOBLAS_MAIN_FREE=1'
eq('E1 literal insertion only',entry.replace(patch,b''),cfg)
eq('E1 exact position',head(entry),head(cfg).replace(b' /usr/bin/taskset ',patch+b' /usr/bin/taskset '))
denied('E1 reject one thread edit',lambda:env08.launcher(cfg.replace(b'OPENBLAS_NUM_THREADS=1',b'OPENBLAS_NUM_THREADS=2')))
denied('E1 no duplicate',lambda:env08.launcher(entry))
ck('E1 single explicit pair',[head(entry).split().count(k+b'=1') for k in env08.PAIR],[1,1])
eq('E2 only foreground need added',stage.replace(b"\n    need("+env08.GUARD+b",'env')",b''),front)
# Establish only the three pre-environment pins from their authenticated predecessor locks.
prior={ref[str(i)][1]:prev[key(i)] for i in (9106,5328,7406,7308,1575,5327)}
prior[ref['7926'][1]]=ref['9317'][1]
def restore(i):
    v=re.sub(rb'[0-9a-f]{64}',lambda m:prior.get(m[0].decode(),m[0].decode()).encode(),src(i))
    ck('original projection '+key(i),h(v),prev[key(i)])
    return v
base={i:restore(i) for i in (5328,8005,8414)}
cur={5328:env08.service(base[5328])}
for i in (8005,8414):cur[i]=env08.issue(base[i],base[5328])
for i,b in cur.items():
    compile(b,key(i),'exec',dont_inherit=True)
    print('new public',key(i),len(b),h(b))
serv=cur[5328]
allow=member(serv,'ALLOWED_ENV')
eq('E2 allowed additions exactly',allow,member(base[5328],'ALLOWED_ENV')|{'OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE'})
ck('E2 old IPC whitelist retained',b"and set(env)==set(os.environ)|extra and" in serv and b"all(env[k]==v for k,v in os.environ.items())" in serv,True)
ck('E2 no worker change',h(src(5329)),prev['worker_q3.py'])
ck('E2 worker blocks both',{'os.putenv','os.unsetenv'}<=member(src(5329),'BLOCK'),True)
eq('E2 worker pin in service',field(serv,'GUARD'),prev['worker_q3.py'])
# Extract constant tests from installed source text, not a substitute business process.
def pair_terms(b,where):
    result=[]
    for n in ast.walk(ast.parse(b)):
        if isinstance(n,ast.Compare) and isinstance(n.left,ast.Call) and isinstance(n.left.func,ast.Attribute):
            if n.left.func.attr=='get' and ast.unparse(n.left.func.value)==where and n.left.args and isinstance(n.left.args[0],ast.Constant) and n.left.args[0].value in ('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE'):
                result.append(compile(ast.Expression(n),'<pair>','eval'))
    return result
good={'OPENBLAS_MAIN_FREE':'1','GOTOBLAS_MAIN_FREE':'1'}
for role,code,where in [('front',stage,'os.environ'),('parent',serv,'os.environ'),('spawn',serv,'env')]:
    terms=pair_terms(code,where)
    ck('E2 terms '+role,len(terms),2)
    for k,env,want in [('both',good,True)]+[(k+' missing',{n:v for n,v in good.items() if k!=n},False) for k in good]+[(k+' wrong',dict(good,**{k:'0'}),False) for k in good]:
        ck('E2 '+role+' '+k,all(eval(t,{'__builtins__':{},'os':types.SimpleNamespace(environ=env),'env':env}) for t in terms),want)
denied('E3 foreign source',lambda:env08.service(base[5328]+b' '))
denied('E3 old control',lambda:env08.issue(base[8414],base[5328]+b' '))
for i,k in ((8005,'service_q3.py'),(8414,'S')):
    eq('E3 one original signature '+str(i),cur[i].replace(h(serv).encode(),prev['service_q3.py'].encode()),base[i])
    ck('E3 new signature '+str(i),field(cur[i],'PINS')[k],h(serv))
    ck('E3 old signature incompatible '+str(i),field(base[i],'PINS')[k]==h(serv),False)
eq('E3 three side members',field(cur[8005],'PINS'),{n:(h(serv) if n=='service_q3.py' else prev[n]) for n in ('service_q3.py','worker_q3.py','deploy_q2.py')})
ck('E3 unchanged runtime row',prev['runtime_n.py'],new[48].split('\t')[3])
eq('E3 authenticated table',ref['9317'][1],prev['SOFTWARE08.tsv'])
# The only child is the local library import. No job or shell from the source templates runs.
probe=src(9340)
child={k:v for k,v in os.environ.items() if k.upper() in ('SYSTEMROOT','WINDIR','PATH')}
for arg in head(entry).split():
    if arg.split(b'=')[0] in env08.PAIR+env08.THREADS:
        k,v=arg.decode().split('=')
        child[k]=v
local=Path(importlib.util.find_spec('numpy').origin).parent
print('PC import in isolated interpreter; Windows loader only plus exact eight flags',flush=True)
probe_rc=subprocess.run([sys.executable,'-IB','-X','utf8',str(D/'numpy08.py'),str(local)],env=child,stdin=subprocess.DEVNULL,timeout=45)
ck('E4 isolated import',probe_rc.returncode,0)
eq('E4 probe unchanged',src(9340),probe)
src(9339)
# Exclusive new public source artifacts. No installation proof, receipt or live entry written.
dest=D/'env_i'
dest.mkdir()
for i,id in [(5328,9348),(8005,9349),(8414,9350)]:
    q=dest/key(i)
    with q.open('xb') as f:f.write(cur[i])
    eq('readback '+key(i),q.read_bytes(),cur[i])
    print('bind',id,q.relative_to(T).as_posix(),h(cur[i]))
adjust={key(i):(str(len(b)),h(b)) for i,b in cur.items()}
output=['\t'.join([g,n,*adjust.get(n,(size,p))]) for g,n,size,p in rows]
ck('E3 updated rows only',[n for n,(a,b) in enumerate(zip(sw[1:],output),2) if a!=b],[10,15,17])
q=R/'SW08_ENV.tsv'
data=('\n'.join([sw[0]]+output)+'\n').encode()
with q.open('xb') as f:f.write(data)
eq('new ordinary table readback',q.read_bytes(),data)
print('bind',9351,q.relative_to(T).as_posix(),h(data))
print('Public ordinary program updates only. No site package, execution or installation evidence.')
print('RESULT: PASS')
