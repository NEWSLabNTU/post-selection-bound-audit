"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C5012": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C5013": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh",
  "752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_i.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast
    me()
    plan=(W/'PLAN_P06_29I.md').read_bytes()
    proof=(W/'CLAIMS_PLAN_P06_29I.txt').read_bytes()
    eq('filled plan',sha(plan),sys.argv[2])
    eq('plan receipt',sha(proof),sys.argv[3])
    receipt=proof.decode('utf-8-sig').splitlines()
    eq('receipt end',receipt[-1],'RESULT: PASS')
    eq('recorded plan',[v for v in receipt if v.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+sha(plan)])
    data={k:raw(k) for k in pins}
    disk,soft=[data[k].decode('ascii') for k in ('C5012','C5013')]
    branches=json.loads(data['C4807'])['branches']
    def literal(code,key):
        return next(ast.literal_eval(a.value) for a in ast.parse(code).body
                    if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)==key)
    python=literal(data['C4607'],'PYTHON')
    eq('original interpreter',python,branches['runtime_observed']['interpreter'])
    def extract(script,other=False):
        start="nvidia-smi --help >/dev/null 2>&1 || exit $?\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\n"
        if other:start+="export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\n"
        start+="exec "+python+" -IBS -X utf8 -c '\n"
        if not(script.startswith(start) and script.endswith("\n'\n") and script.count("'")==2 and '\r' not in script):
            return None
        body=script[len(start):-2]
        compile(body,'<static candidate>','exec',dont_inherit=True)
        return body
    d=extract(disk)
    s=extract(soft,True)
    eq('I1 both exact envelopes',[d is not None,s is not None],[True,True])
    eq('I1 changed help',extract(disk.replace('--help','--query',1)),None)
    eq('I1 cache enabled',extract(soft.replace('BYTECODE=1','BYTECODE=0',1),True),None)
    tree=ast.parse(d)
    parts=tree.body[1].value
    eq('I2 literal source count',len(parts.keys),4)
    loaded={}
    for k,v in zip(parts.keys,parts.values):
        name=ast.literal_eval(k)
        eq('I2 utf8 literal '+name,(v.func.attr,ast.literal_eval(v.args[0]),len(v.args),len(v.keywords)),('encode','utf-8',1,0))
        loaded[name]=ast.literal_eval(v.func.value).encode('utf-8')
    originals={Path(pins[k][0]).name:data[k] for k in ('C4807','C4810','C4407','C4606')}
    eq('I2 exact original names',sorted(loaded),sorted(originals))
    for name in originals:
        eq('I2 '+name,sha(loaded[name]),sha(originals[name]))
        if name.endswith('.py'):compile(loaded[name],name,'exec',dont_inherit=True)
    eq('I2 payload identical',loaded==originals,True)
    eq('I2 change a byte',{**loaded,'disks06.py':b'!'+loaded['disks06.py'][1:]}==originals,False)
    eq('I2 parents as registered',branches['disks']['parents'],literal(data['C4606'],'PARENTS'))
    eq('I2 control as registered',branches['disks']['control'],literal(data['C4606'],'CONTROL'))
    eq('I2 planned rounds',branches['disks']['rounds'],2)
    expected='''import hashlib, sys, types
files = {}
source = files.pop("request_h_r2.py")
if hashlib.sha256(source).hexdigest() != "PIN":
    raise SystemExit(9)
request = types.ModuleType("request_h_r2")
exec(compile(source,"request_h_r2.py","exec",dont_inherit=True),request.__dict__)
frame = request.collect_disks(files.pop("P06_ENV_29H.in.json"),files,"P06_29I_241_DISKS_118",interval_s=1,io=None)
sys.stdout.buffer.write(frame)
'''.replace('PIN',pins['C4810'][1])
    def wired(body):
        body_tree=ast.parse(body)
        body_tree.body[1].value=ast.Dict(keys=[],values=[])
        return ast.dump(body_tree)==ast.dump(ast.parse(expected))
    eq('I3 one direct call and original frame',wired(d),True)
    eq('I3 change interval',wired(d.replace('interval_s=1, io=None)','interval_s=2, io=None)')),False)
    eq('I3 change response',wired(d.replace('write(frame)','write(b"")')),False)
    names=literal(data['C4607'],'INNER')
    known=tuple('wfledger/__init__.py' if x=='wfledger' else x.replace('.','/')+'.py' for x in names)
    root=branches['runtime_observed']['bundle']
    eq('I4 declared root',root,literal(data['C4607'],'BUNDLE'))
    def positions(code):
        return (literal(code,'bundle')==root and literal(code,'members')==known and
                'os.O_NOFOLLOW' in code and 'follow_symlinks=False' in code and
                all(v in code for v in ('POSITIONS_ONLY','PACKAGE_INCOMPLETE','BUNDLE_MISSING','HOLD')))
    eq('I4 known positions',len(known),15)
    eq('I4 named locations only',positions(s),True)
    eq('I4 replace bundle',positions(s.replace(root,root+'_alt',1)),False)
    eq('I4 replace member',positions(s.replace('order_gate.py','new.py',1)),False)
    def software(code):
        parsed=ast.parse(code)
        loops=[ast.literal_eval(n.iter) for n in parsed.body if isinstance(n,ast.For)]
        calls=[ast.unparse(n.func) for n in ast.walk(parsed) if isinstance(n,ast.Call)]
        imports=[n.name for n in ast.walk(parsed) if isinstance(n,ast.alias)]
        return (literal(code,'python')==python and loops==[('numpy','h5py')] and
                imports==['hashlib','importlib','json','os','stat','sys','sysconfig','Path'] and
                calls.count('importlib.import_module')==1 and calls.count('identity')==2 and
                calls.count('sys.stdout.buffer.write')==1 and 'kind="software_status"' in code and
                not any(x in code for x in ('deployed=', 'measure(', 'collect_runtime(', 'runtime_observed',
                                             'listdir(', 'scandir(', 'glob(', 'walk(', 'subprocess')))
    eq('I5 library names from witness',b"for name in ('numpy','h5py'):" in data['C3201'],True)
    eq('I5 independent software status',software(s),True)
    eq('I5 changed library',software(s.replace('"h5py"','"other"',1)),False)
    eq('I5 wrong lane',software(s.replace('kind="software_status"','kind="runtime_observed"',1)),False)
    for k in ('C5012','C5013'):raw(k)
    me()
    log('RESULT: PASS')
print('PC static I1-I5 only; no request executed')
