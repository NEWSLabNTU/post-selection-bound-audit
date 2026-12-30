from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3710": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "3730": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "3731": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "3732": [
  "cl1329_keyan11/four_tables_28g/pack_g_r2.py",
  "df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4"
 ],
 "3733": [
  "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "3734": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "3739": [
  "cl1329_keyan11/aux_29l_site/site_nd.py",
  "cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,sys,re
for i in ref:raw(i)
def src(i):return (T/ref[str(i)][0]).read_bytes()
def put(name,data):
    with (D/name).open('xb') as f:ck('length '+name,f.write(data),len(data))
    ck('readback '+name,(D/name).read_bytes()==data,True)
    print('artifact',name,hashlib.sha256(data).hexdigest())
def value(i,key):
    found,=[a.value for a in ast.parse(src(i)).body if isinstance(a,ast.Assign)
           and isinstance(a.targets[0],ast.Name) and a.targets[0].id==key]
    return found
prior=ast.literal_eval(value(3730,'ROOT'))
root=ast.literal_eval(value(3730,'NDP_ROOT'))
out=prior.rsplit('/',1)[0]+'/AUX29L-ND01'
ck('new sibling',out!=prior and root!=prior and root!=out,True)
old=src(3731).decode('utf-8-sig')
functions=[x for x in ast.parse(old).body if isinstance(x,ast.FunctionDef) and x.name in ('sha_bytes','build_matrix','matrix_digest')]
ck('draw-only',[x.name for x in functions],['sha_bytes','build_matrix','matrix_digest'])
snippet='import hashlib\nimport numpy as np\n'+next(s for s in old.splitlines() if s.startswith('MATRIX_SEED,'))+'\n'+'\n'.join(ast.get_source_segment(old,x) for x in functions)+'\n'
ast.parse(snippet)
put('old_draw.py',snippet.encode())
packed=[]
def module(name,b):
    ast.parse(b)
    packed.append((name,b,hashlib.sha256(b).hexdigest()))
for i in (1641,1714,5125,1939,5124,5123,3709,3710,3734):
    module(Path(ref[str(i)][0]).stem,src(i))
module('old_draw',snippet.encode())
module('site_nd',src(3739))
boot="""import sys,hashlib,types
def load():
    table={}
    for name,b,pin in modules:
        if name in sys.modules or hashlib.sha256(b).hexdigest()!=pin:raise RuntimeError('code')
        m=types.ModuleType(name)
        m.__file__=name+'.py'
        sys.modules[name]=m
        exec(compile(b,m.__file__,'exec'),m.__dict__)
        table[m.__file__]=b
    return m,{k:table[k] for k in m.request.CORE}
if __name__=='__main__':
    try:
        worker,core=load()
        if worker.execute(root,prior,out,core)!='STORED':raise RuntimeError('state')
        print('STORED',flush=True)
    except BaseException:
        print('HOLD',flush=True)
        raise SystemExit(2)
"""
job='modules='+ascii(packed)+'\nroot,prior,out='+ascii((root,prior,out))+'\n'+boot
ast.parse(job)
body=job.encode('ascii')
digest=hashlib.sha256(body).hexdigest()
# Take just the fixed environment and command envelope, never the former payload.
expr=value(3732,'sh')
head=ast.literal_eval(expr.left.left)
# In the pinned expression, replace() is bound to the rightmost literal.
tail=ast.literal_eval(expr.right.func.value)
ck('old destination once',head.count('S='+prior+'\n'),1)
head=head.replace('S='+prior+'\n','S='+out+'\n').replace('END_28G_PY','END_29L_ND')
tail=tail.split('if [ "$rc" != 0 ]')[0].replace('END_28G_PY','END_29L_ND').replace('@SHA@',digest)
ck('fixed shell beginning',head.splitlines()[:2],['set -eu','nvidia-smi --help >/dev/null'])
ck('worker invocation',tail.count('"$S/worker.py"'),1)
tail+="""if [ "$rc" != 0 ] || [ -s worker.stderr ]; then echo 'AUX29L-ND01 HOLD'; exit 3; fi
test -s summary.json && test -s receipt.json || exit 4
if printf 'STORED\\n' | cmp -s - worker.stdout; then
  echo 'AUX29L-ND01 STORED'
else
  echo 'AUX29L-ND01 HOLD'
  exit 5
fi
"""
shell=(head+job+tail).encode('ascii')
ck('marker count',shell.splitlines().count(b'END_29L_ND'),1)
ck('no CR',b'\r' in shell,False)
for x in ('ACTION_IDENTITIES','old_columns.sha','audit.jsonl','action_ade','top1_mode','REDUCED.bin','history.json','/label','/truth','overall.json','additional.json'):
    ck('exclude '+x,x.encode() in shell,False)
put('request_nd_site.sh',shell)
print('worker SHA256',digest)
print('modules',[(k,h) for k,b,h in packed])
receiver=src(3733).decode('utf-8-sig')
receiver=receiver.replace('28G private-domain','29L NDPNet private-domain').replace('request28g_wf.sh','request_nd_site.sh')
receiver=receiver.replace(ast.literal_eval(value(3733,'PIN')),hashlib.sha256(shell).hexdigest())
receiver=receiver.replace('W28G-01','AUX29L-ND01').replace('g_resume.json','nd_site.json')
receiver=receiver[:receiver.index('RESULTS=')]+"RESULTS={b'AUX29L-ND01 STORED\\n':'STORED'}\n"+receiver[receiver.index('def need'):]
receiver=receiver.replace('OVERALL OK EXTRA (?:STORED|MISSING)','STORED')
receiver=receiver.replace("overall='IN_DOMAIN_READBACK',additional=RESULTS[so]","state=RESULTS[so]")
receiver=receiver.replace("print(json.dumps(result,sort_keys=True))","print('AUX29L-ND01 STORED',result['n'],result['end'])")
ck('wrapper identity',ast.literal_eval(value(3733,'WRAP')) in receiver,True)
ck('once',receiver.count('subprocess.run('),1)
ck('no old extra','OVERALL' in receiver,False)
ast.parse(receiver)
put('receive_nd_site.py',receiver.encode('utf-8'))
for i in ref:raw(i)
print('RESULT: PASS')
