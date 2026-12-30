"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5032": [
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt",
  "4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "C5041": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C5042": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C5044": [
  "cl1332_mtr_nuplan_118/exec/site241/make_deploy_r2.py",
  "bfeb0086f8dbeca7a9a140b90976f000277a23437242ceb7659219506deeed56"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/verify_paths_i.txt').open('x',encoding='utf-8') as out:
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
    plan=(W/'PLAN_PATHS_29I.md').read_bytes()
    receipt=(W/'CLAIMS_PLAN_PATHS_29I.txt').read_bytes()
    eq('plan',sha(plan),sys.argv[2])
    eq('receipt',sha(receipt),sys.argv[3])
    proof=receipt.decode('utf-8-sig').splitlines()
    eq('recorded plan',proof[1],'draft sha256 after fill: '+sha(plan))
    eq('last',proof[-1],'RESULT: PASS')
    src={k:raw(k) for k in pins}
    d03=src['C5040'].splitlines()
    original=[line.decode('ascii').split('  ') for line in d03[1695:1720]]
    eq('d03 count',len(original),25)
    prefix='bundle_s06/candidate_01/'
    eq('d03 named only',all(len(pair)==2 and re.fullmatch('[0-9a-f]{64}',pair[0]) and
       re.fullmatch(re.escape(prefix)+r'(?:wfledger/)?[A-Za-z0-9_][-\w]*\.(py|md|json)',pair[1]) for pair in original),True)
    ledger=tuple((f[len(prefix):],h) for h,f in original)
    eq('d03 unique',len(dict(ledger)),25)
    spec=json.loads(src['C3206'])['spec_template']
    members=dict(ledger)
    manifest=members.pop('candidate_manifest.json')
    eq('d03 manifest',len(manifest),64)
    eq('same 24 as original spec',len(members)==24 and members==spec['members'],True)
    cfg=json.loads(src['C4807'])['branches']
    root=cfg['runtime_observed']['bundle']
    eq('bundle agreement',root,spec['bundle'])
    eq('d03 mkdir target',d03[5].decode('ascii'),'mkdir '+root.split('/bundle_s06/')[0])
    eq('PC26 deployed script pin',pins['C5040'][1] in src['C5043'].decode('utf-8-sig').splitlines()[87],True)
    for k,n,token in [('C5041',111,"root=SITE+'/dev0607_control/'+tag"),('C5041',150,'cd %s'),
                      ('C5041',152,'mkdir attempt'),('C5042',23,"m['resolved']==PARENTS[k]"),
                      ('C5043',44,'子目录保留给原入口新建'),('C5044',23,'mkdir %s'),
                      ('C4606',103,'except (FileNotFoundError, NotADirectoryError)')]:
        eq(k+' line '+str(n),token in src[k].decode('utf-8-sig').splitlines()[n-1],True)
    code=src['C5060'].decode('ascii')
    start="nvidia-smi --help >/dev/null 2>&1 || exit $?\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\nexec "+cfg['runtime_observed']['interpreter']+" -IBS -X utf8 -c '\n"
    eq('unissued envelope',code.startswith(start) and code.count("'")==2 and code.endswith("\n'\n") and '\r' not in code,True)
    body=code[len(start):-2]
    compile(body,'<candidate>','exec',dont_inherit=True)
    tree=ast.parse(body)
    fields={a.targets[0].id:ast.literal_eval(a.value) for a in tree.body if isinstance(a,ast.Assign)
            and getattr(a.targets[0],'id',None) in ('paths','bundle','expected')}
    route=dict(cfg['disks']['parents'],control=cfg['disks']['control'])
    eq('P1 fixed routes',fields['paths']==route and fields['bundle']==root,True)
    eq('P1 moved control',{**fields['paths'],'control':root}==route,False)
    eq('P2 exact ordered file and SHA pairs',fields['expected']==ledger,True)
    bad=list(fields['expected'])
    bad[0]=(bad[0][0],('a' if bad[0][1][0]!='a' else 'b')+bad[0][1][1:])
    eq('P2 changed member SHA',tuple(bad)==ledger,False)
    eq('P2 omit manifest',tuple(v for v in ledger if v[0]!='candidate_manifest.json')==fields['expected'],False)
    def readonly(text):
        parsed=ast.parse(text)
        calls=[ast.unparse(a.func) for a in ast.walk(parsed) if isinstance(a,ast.Call)]
        os_calls=set(a for a in calls if a.startswith('os.'))
        return (os_calls=={'os.fstat','os.stat','os.open','os.read','os.close','os.access'} and
                [a.name for a in ast.walk(parsed) if isinstance(a,ast.alias)]==['hashlib','json','os','stat','sys'] and
                text.count('follow_symlinks=False')==3 and text.count('os.O_NOFOLLOW')==2 and
                'os.O_RDONLY' in text and 'os.O_PATH' in text and 'stat.S_ISREG' in text and
                not any(v in text for v in ('O_RDWR','O_CREAT','O_WRONLY','json.load','exec(','eval(')))
    eq('P3 read only + no links',readonly(body),True)
    eq('P3 changed access',readonly(body.replace('O_RDONLY','O_RDWR',1)),False)
    eq('P3 follow link',readonly(body.replace('follow_symlinks=False','follow_symlinks=True',1)),False)
    def routing(text):
        expected='''results = {key:location(val) for key, val in paths.items()}
results["software"] = location(bundle, package)
frame = dict(kind="paths_manifest", origin="P06_29I_241_PATHS_MANIFEST_118", results=results)
sys.stdout.buffer.write((json.dumps(frame,sort_keys=True,separators=(",",":"),allow_nan=False)+"\\n").encode("utf-8"))
'''
        return ast.dump(ast.Module(body=ast.parse(text).body[-4:],type_ignores=[]))==ast.dump(ast.parse(expected))
    eq('P4 separate results',routing(body),True)
    eq('P4 changed software route',routing(body.replace('location(bundle, package)','location(bundle, None)',1)),False)
    # Use only the pure error classifier, no system or software calls.
    fn=next(f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='reason')
    space={}
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'<reason>','exec'),space)
    eq('P4 error separation',[space['reason'](e()) for e in (FileNotFoundError,NotADirectoryError,PermissionError,OSError)],
       ['MISSING','NOT_DIRECTORY','DENIED','HOLD'])
    raw('C5060')
    me()
    log('RESULT: PASS')
print('P06 paths and package, local incremental checks only')
