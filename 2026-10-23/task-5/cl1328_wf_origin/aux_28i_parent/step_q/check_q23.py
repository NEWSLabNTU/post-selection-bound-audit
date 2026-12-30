"""PC generation only. Load definitions, never call an old receive or any native code."""
from pathlib import Path
import ast, json, sys, traceback
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
D = Path(__file__).resolve().parent
T = D.parents[2]
REFS = [
 [
  36,
  "cl1328_wf_origin/aux_28i_parent/parent28i.py",
  "f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3"
 ],
 [
  24,
  "cl1328_wf_origin/aux_parent_direct28/direct28_final.py",
  "2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273"
 ],
 [
  21,
  "cl1328_wf_origin/custody_pc41/supervisor41_final.py",
  "990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703"
 ],
 [
  22,
  "cl1328_wf_origin/custody_pc41/parent41_final.py",
  "57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070"
 ],
 [
  23,
  "cl1328_wf_origin/aux_parent_direct28/custody28.py",
  "affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c"
 ],
 [
  20,
  "cl1328_wf_origin/custody_probe39/handles39.py",
  "83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a"
 ],
 [
  44,
  "cl1328_wf_origin/aux_28i_parent/PUBLIC_SOURCES.json",
  "db63f73fe5ba152d0108557b7d11c6cca2d95865ac330da0ea46b54d960b5f19"
 ],
 [
  7198,
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A23_PARENT_28I.md",
  "fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059"
 ],
 [
  7411,
  "cl_mainline_coord_resume_20261226/takeover/AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md",
  "2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"
 ],
 [
  3113,
  "cl_mainline_coord_resume_20261226/takeover/READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md",
  "84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4"
 ],
 [
  3081,
  "cl_mainline_coord_resume_20261226/takeover/records/owner_wfsummary28.json",
  "765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292"
 ]
]
LOCK = 'e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449'

def ck(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x != y:
        raise AssertionError(label)

def const(src, name):
    v, = [j.value for j in ast.parse(src).body if isinstance(j,ast.Assign)
          and len(j.targets)==1 and isinstance(j.targets[0],ast.Name)
          and j.targets[0].id==name]
    return ast.literal_eval(v)

def run():
    code={}
    for i,path,h in REFS:
        b=(T/path).read_bytes()
        ck('C'+str(i)+' program',sha256(b).hexdigest(),h)
        code[i]=b
    ck('original six-source manifest',
       sorted(json.loads(code[44])['code']) == sorted([p,h] for _,p,h in REFS[:6]),True)
    for i,k,r in ((36,'_DIRECTIVE',7198),(24,'DIRECTIVE',7411),(24,'ORDER',3113),(21,'PURPOSE',3081)):
        ck(k+' reference C'+str(r), const(code[i],k)==sha256(code[r]).hexdigest(),True)
    src=(D/'loader_q.py').read_bytes()
    ck('loader',sha256(src).hexdigest(),LOCK)
    ns=dict(__name__='q23_definition_check',__file__=str(D/'loader_q.py'))
    exec(compile(src,'<new local definitions>','exec',dont_inherit=True),ns)
    ck('no launch context',ns['_ORIGIN'] is None,True)
    # No decision, custody, credential, command, file handle or ticket is made.
    # INVALID strings are intentional: no valid authority data even in memory.
    invalid='not-a-digest'
    outer='l'*64
    runtime='r'*64
    public=('order-test','WF241_EXISTING_AM28_C',1,'binding-test',invalid,
            REFS[0][2],outer,runtime)
    local=(invalid,'order-test','binding-test',invalid,(),None,0,0)
    measured=(outer,runtime,9)
    sources=tuple(code[i] for i,_,_ in REFS[:6])
    origin=(public,local,measured,sources)
    parent,preserved=ns['_load'](origin)
    ck('unexecuted original function',parent.__name__,'receive')
    ck('program bytes retained',all(p is q for p,q in zip(preserved,sources[1:])),True)
    gl=parent.__globals__
    ck('prebound layout',gl['_LOAD']==(public,local,(REFS[0][2],outer,runtime,9)),True)
    ck('no parent call',gl['_TAKEN'],False)
    node,=[j for j in ast.walk(ast.parse(src)) if isinstance(j,ast.Call)
           and isinstance(j.func,ast.Name) and j.func.id=='accept']
    f,=[j for j in ast.parse(code[36]).body if isinstance(j,ast.FunctionDef) and j.name=='receive']
    ck('actual keyword mapping', [(k.arg,k.value.id) for k in node.keywords],
       [(k.arg,k.arg) for k in f.args.kwonlyargs])
    def reject(name,ix,j,value):
        z=list(origin)
        a=list(z[ix])
        a[j]=value
        z[ix]=tuple(a)
        try:
            ns['_bind'](tuple(z))
        except PermissionError as exc:
            result=str(exc)
        else:
            result='unexpected acceptance'
        ck(name,result,'HOLD')
    reject('parent byte',3,0,sources[0]+b' ')
    reject('loader measure',2,0,'x'*64)
    reject('runtime measure',2,1,'x'*64)
    reject('custody link',1,2,'different')
    ck('loader after',sha256((D/'loader_q.py').read_bytes()).hexdigest(),LOCK)
    print('PASS PC LOADER JOIN ONLY')

if __name__=='__main__':
    with (D/'records'/'check_q23.txt').open('x',encoding='utf-8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try: run()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
