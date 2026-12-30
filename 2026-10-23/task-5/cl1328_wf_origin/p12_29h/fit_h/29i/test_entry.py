"""Delta only. No approval or real release. Virtual labels and synthetic constants."""
import ast, copy, hashlib, importlib, sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
def ck(k,want,got):
    ok=got==want
    print(k,'expected',want,'observed',got,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def reject(k,want,fn):
    s='NO_REFUSAL'
    try:fn()
    except ValueError as e:s=str(e)
    ck(k,want,s)
def source(f,h):
    b=f.read_bytes()
    ck(f.name,h,hashlib.sha256(b).hexdigest())
    return b
def run():
    for name,h in [["port_i.py","327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"],["entry_i.py","fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0"],["origins_i.py","1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"],["custody_i.py","771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"]]:
        source(D/name,h)
    for name,h in [["cl1328_wf_origin/p12_29h/wf29h.py","9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"],["cl1328_wf_origin/p12_29h/wire29h.py","b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"],["cl1328_wf_origin/p12_29h/fit_h/kernels.py","2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"],["cl1328_wf_origin/p12_29h/fit_h/prepare_h.py","bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"],["cl1328_wf_origin/p12_29h/fit_h/choose_h.py","e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"]]:
        source(T/name,h)
    common=source(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py','78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae')
    sys.path.insert(0,str(D.parents[2]))
    e=importlib.import_module('p12_29h.fit_h.29i.entry_i')
    ck('origin',True,Path(e.__file__).resolve()==D/'entry_i.py')
    # Substitute symbolic input roots and a symbolic code lock. No filesystem.
    e.w.CODE_LOCK='test-lock'
    e.c.SCOPE='isolated-test'
    e.c.R=dict(manifest_pin='manifest',build='build',
               code=dict(history='h',ledger='l',storage='s',adapter='a'),
               fixed=dict(stage='/x/a',excluded='/x/b',cache='/x/c/INDEX.json',F='/x/f'),
               pins=dict(stage='1'*64,excluded='2'*64,cache='3'*64,F='4'*64),
               roots={s:'/x/'+s+'/ledger' for s in e.w.SEEDS})
    hist=('3'*64,'h','s')
    ledger=('4'*64,'3'*64,'l','s','a')
    role_map={'stage':('1'*64,'build'),'excluded':('2'*64,'build'),'history-index':hist,
              'history':hist,'configuration':('4'*64,'manifest'),'ledger-header':ledger,
              'ledger-index':ledger,'trajectory':ledger}
    data=dict(scope='isolated-test',pid=37,executable='toy',lock='test-lock',manifest='manifest',
              build='build',complete_no_label=role_map)
    args=('isolated-test',37,'toy','test-lock','manifest','build',e.c.ROLES)
    a=e.Keeper(lambda:data)
    ck('in-memory only',True,a.take_scope(*args))
    reject('duplicate','WF_HANDOVER',lambda:a.take_scope(*args))
    for field,v in (('pid',38),('manifest','changed'),('build','other')):
        d=dict(data)
        d[field]=v
        reject(field,'WF_CURRENT',lambda:e.Keeper(lambda:d).take_scope(*args))
    for role in role_map:
        d=copy.deepcopy(data)
        del d['complete_no_label'][role]
        reject('missing '+role,'WF_SCOPE_ROLES',lambda:e.Keeper(lambda:d).take_scope(*args))
    d=copy.deepcopy(data)
    d['complete_no_label']['history']=ledger
    reject('wrong ancestry','WF_SCOPE_SOURCE',lambda:e.Keeper(lambda:d).take_scope(*args))
    def allow(role,key,h,path):
        return a.prove_whole(args[0],role,key,h,path)
    reject('unbound stage','WF_FIXED',lambda:allow('stage','stage','4'*64,'/x/a'))
    for role,key,n,path in [('stage','stage',1,'/x/a'),('excluded','excluded',2,'/x/b'),
        ('configuration','F.json',4,'/x/f'),('history-index','cache/INDEX.json',3,'/x/c/INDEX.json')]:
        ck(role,True,allow(role,key,str(n)*64,path))
    leaf='6'*64+'.npz'
    ck('history',True,allow('history','cache/'+leaf,'a'*64,'/x/c/'+leaf))
    for seed in ('20261006','20261007','20261008'):
        for role,name in [('ledger-header','HEADER.json'),('ledger-index','INDEX.json'),('trajectory',leaf)]:
            key=seed+'/ledger/'+name
            ck(seed+' '+role,True,allow(role,key,'b'*64,'/x/'+key))
    reject('unlisted path','WF_TRAJECTORY',lambda:allow('trajectory','20261006/ledger/..','a'*64,'/x'))
    reject('nested name','WF_LEDGER_ID',lambda:allow('trajectory','20261006/ledger/y/'+leaf,'a'*64,'/x'))
    reject('repeat member','WF_ROLE',lambda:allow('stage','stage','1'*64,'/x/a'))
    # Inspect the new connection only, with a meter-bound synthetic read and no generation.
    events=[]
    def consume():events.append('take');return data
    inputs=e.Inputs(consume)
    ck('no early read',[],events)
    class Stub:
        def four(self,read,view,gen,fit,combine,down,report):
            ck('same view',True,view is inputs.view and read.__self__ is inputs.view)
            ck('same fit',True,fit is inputs.fit)
            ck('other ports',('G','C','R',{}),(gen,combine,down,report))
            return 8
    ck('composition',8,inputs.run(Stub(),'G','C','R',{}))
    ck('no issuer action',[],events)
    # Only the pinned AST is inspected; the common runtime was not invoked.
    four,=[z for z in ast.parse(common).body if isinstance(z,ast.FunctionDef) and z.name=='four']
    blocks=[z for z in ast.walk(four) if isinstance(z,ast.With)]
    ck('nested read under measurement',True,any(ast.unparse(z.items[0].context_expr)=='meter.measure(report)'
       and any(isinstance(b,ast.With) and ast.unparse(b.items[0].context_expr)=="meter.stage('read')"
       and 'project(read_cell())' in ast.unparse(b) for b in z.body) for z in blocks))
    print('RESULT: PASS',file=o)
with (D/'records/entry.txt').open('x',encoding='utf8',newline='\n') as o:run()
