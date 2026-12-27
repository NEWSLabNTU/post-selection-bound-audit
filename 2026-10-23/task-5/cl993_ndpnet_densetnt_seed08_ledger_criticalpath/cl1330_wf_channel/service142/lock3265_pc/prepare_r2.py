"""Offline only. Parse exact sources and build a reviewable shell script. Never run the script."""
import ast, hashlib, io, json, re, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WF = HERE.parents[1]
T = WF.parents[1]
INS = T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1/install_pc01'
ACC = T/'cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/issue_WF142_SOFTWARE_ONLY/accepted.json'
SSH = T/'cl471_wayformer_training/remote/ssh142.py'
LOAD = ('split','census','receive','relay30','channel30','prior30','attach142','port30_142','endpoint142')
HEAD = """nvidia-smi --help >/dev/null || exit $?
set -euo pipefail
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=""
/home/thsxw/cl464/venv310/bin/python -IB - <<'WF142_IMPORT_ONLY'
"""
def need(x):
    if not x:
        raise ValueError('static mismatch')
def H(b):
    return hashlib.sha256(b).hexdigest()
def pack(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def checked(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def tree(b):
    return ast.parse(b,feature_version=(3,10))
def const(t,k):
    n,=[s.value for s in t.body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==k]
    return ast.literal_eval(n)
def no_active_calls(t):
    for node in t.body:
        if isinstance(node, (ast.ImportFrom,ast.Import,ast.FunctionDef,ast.ClassDef,ast.Expr,ast.Assign)):
            if isinstance(node,(ast.FunctionDef,ast.ClassDef)):
                continue
            for c in ast.walk(node):
                if isinstance(c,ast.Call):
                    need(ast.unparse(c.func) in ('dict','zip','Path','struct.Struct') or ast.unparse(c) in ('str(s)','range(1, 10)'))
        else:
            raise ValueError(type(node).__name__)
def make():
    accepted=json.loads(checked(ACC,'c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537'))
    need(accepted['n']==3265 and accepted['exit_code']==0)
    result=accepted['result']
    need(H(pack(result)+b'\n')==accepted['stdout_sha256'])
    need((result['host'],result['root'],result['uid'],result['dev'],result['ino'],result['status'])==
         ('arm-a100','/tmp3/thsxw_wf/wf1206',1000090,2080,151657405,'SOFTWARE_ONLY'))
    ticket=result['ticket']
    need(ticket['scope']==ticket['number']=='WF142_SOFTWARE_ONLY')
    done=pack({k:v for k,v in result.items() if k!='done'})
    reserved=pack(dict(ticket=ticket,started_ns=result['started_ns']))
    need(H(done)==result['done'] and H(reserved)==result['reservation'])
    install=tree(checked(INS/'r2/put142.py',ticket['program']))
    render=checked(INS/'r2/render142.py','dc4eb5300eb33cd2f3ef55ba4fd0e773a91cf30b2cd3ce40556d84e97bbb000e')
    need(HEAD.splitlines()[0] in render.decode())
    for name,key in [('ZIP','archive'),('MAN','manifest'),('PROPOSAL','proposal')]:
        need(const(install,name)==ticket[key])
    rows=checked(INS/'FILES29.tsv',ticket['manifest']).decode().splitlines()
    pins={}
    for row in rows:
        h,n,rel,_=row.split('\t')
        need(rel.startswith('code/') and '..' not in rel and rel not in pins)
        pins[rel]=(int(n),h)
    need(len(pins)==result['files']==29 and sum(n for n,h in pins.values())==result['logical_bytes'])
    with zipfile.ZipFile(io.BytesIO(checked(INS/'CODE29.zip',ticket['archive']))) as z:
        need(len(z.namelist())==29 and set(z.namelist())==set(pins))
        for i,name in enumerate(LOAD):
            rel='code/'+name+'.py'
            data=z.read(rel)
            need((len(data),H(data))==pins[rel])
            t=tree(data)
            no_active_calls(t)
            for n in t.body:
                if isinstance(n,(ast.ImportFrom,ast.Import)):
                    for k in ([n.module] if isinstance(n,ast.ImportFrom) else [a.name for a in n.names]):
                        need(k.split('.')[0] in set(LOAD[:i])|{'cryptography','hashlib','json','re','os','sys',
                            'bisect','math','sqlite3','collections','contextlib','pathlib','struct','stat','time','threading','resource'})
    dep=checked(WF/'service142/dependencies142.py','16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46')
    ends=checked(WF/'pc13/ends13.py','b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6')
    need(len(const(tree(dep),'PINS'))==11 and const(tree(dep),'PY_SHA')==const(install,'PY_SHA'))
    no_active_calls(tree(dep))
    no_active_calls(tree(ends))
    src=(HERE/'probe142.py.in').read_text(encoding='ascii')
    for tag,value in dict(FILES=repr(pins),LOAD=repr(LOAD),DONE=H(done),RESERVED=H(reserved),
                          DEP=H(dep),ENDS=H(ends),DEP_SRC=dep.decode('ascii'),ENDS_SRC=ends.decode('ascii'),
                          RES_LEN=str(len(reserved)),DONE_LEN=str(len(done)),PY_SHA=const(install,'PY_SHA')).items():
        need(src.count('@'+tag+'@')==1)
        src=src.replace('@'+tag+'@',value)
    t=tree(src)
    need(const(t,'PINS')==pins and const(t,'LOAD')==LOAD)
    for var,b in [('DEP_SRC',dep),('ENDS_SRC',ends)]:
        val,=[n.value for n in t.body if isinstance(n,ast.Assign) and n.targets[0].id==var]
        need(val.func.value.value.encode('ascii')==b)
    calls=[ast.unparse(n.func) for n in ast.walk(t) if isinstance(n,ast.Call)]
    need(calls.count('dep.bind')==1 and not any(c.split('.')[-1] in {
        'Offer','generate','open_once','exchange','enter142','run','send','connect','write','save',
        'mkdir','chmod','unlink','Popen','encrypt','decrypt','prepare','complete'} for c in calls))
    need('os.O_WRONLY' not in src and 'os.O_CREAT' not in src and 'os.O_RDWR' not in src)
    script=(HEAD+src.rstrip()+'\nWF142_IMPORT_ONLY\n').encode('ascii')
    wrapper=tree(checked(SSH,'03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'))
    for key in ('DENY','RM'):
        pattern,=[ast.literal_eval(n.value.args[0]) for n in wrapper.body if isinstance(n,ast.Assign)
                  and getattr(n.targets[0],'id',None)==key]
        need(not re.search(pattern,script.decode()))
    return script

if __name__=='__main__':
    need(sys.argv[1:] in ([],['--write-new']))
    data=make()
    out=HERE/'check3265.sh'
    if sys.argv[1:]:
        with out.open('xb') as f:
            need(f.write(data)==len(data))
    need(out.read_bytes()==data)
    print('PC_STATIC_ONLY 3265 canonical reservation+done, 29 pins, 9 transport sources, 2 sidecars, 11 system pins')
    print('3.10 AST, imports, bind once, wrapper guards, no site invocation, no runtime proof')
    for p in [HERE/'probe142.py.in',Path(__file__),out]:
        print(p.name,H(p.read_bytes()))
