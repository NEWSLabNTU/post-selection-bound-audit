"""29N2 tests. Only artificial bytes are placed under records/lab.
No command execution, original payload collection or real host access.
"""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
from pathlib import Path
from types import FunctionType, SimpleNamespace as NS
import io
import json
import ast
import posixpath
import stat
import traceback

D = Path(__file__).resolve().parent
R = D/'records'
LAB = R/'lab'


def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if a!=b:
        raise AssertionError(name)


def deny(name, run, reason):
    try:
        run()
    except RuntimeError as e:
        eq(name,str(e),reason)
    else:
        raise AssertionError(name)


def load(path, pin):
    raw = path.read_bytes()
    eq(path.name,sha256(raw).hexdigest(),pin)
    state = dict(__file__=str(path),__name__='manual')
    exec(compile(raw,str(path),'exec'),state)
    return NS(**state)


def simulated(m,mode='ok'):
    # Fictitious stat and executable. This function cannot call the OS.
    root = m.PARENT
    buf = b'manual interpreter'
    paths = []
    meta = NS(st_dev=3,st_ino=77,st_mode=stat.S_IFREG|0o755,st_size=len(buf),st_mtime_ns=40)
    class Stream(io.BytesIO):
        def fileno(self):
            return 8
    def op(p,how):
        if p!=m.PY or how!='rb':
            raise AssertionError('unexpected open')
        paths.append('open interpreter')
        return Stream(buf)
    def ls(p):
        if p==root:
            paths.append('parent')
            return NS(st_dev=2,st_ino=51,st_mode=stat.S_IFDIR|0o700,st_uid=1)
        if p==posixpath.join(root,m.NAME):
            paths.append('one candidate')
            if mode=='occupied':
                return object()
            raise FileNotFoundError(p)
        raise AssertionError('unexpected path')
    machine=NS(path=NS(join=posixpath.join, realpath=lambda x:x),W_OK=2,X_OK=1,lstat=ls,
               stat=lambda x:meta if x==m.PY else None,geteuid=lambda:1,
               access=lambda p,x:mode!='parent',fstat=lambda f:meta if f==8 else None)
    runtime=NS(platform='linux',executable=m.PY if mode!='interpreter' else 'wrong',
               flags=NS(isolated=1,no_site=1),dont_write_bytecode=True,version_info=(3,10,22))
    observer=FunctionType(m.observe.__code__,dict(vars(m),os=machine,sys=runtime,open=op))
    raw=observer()
    eq('minimal observations',paths,['parent','one candidate','open interpreter'])
    return raw


def acceptance():
    m=load(D/'init29n2.py','acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926')
    sh=(D/'parent29n2.sh').read_bytes()
    eq('shell sha',sha256(sh).hexdigest(),'788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75')
    parts=sh.decode('ascii').splitlines()
    eq('first statement',parts[0],'nvidia-smi --help >/dev/null 2>&1 || exit 70')
    eq('bound interpreter',parts[1],"exec "+m.PY+" -IBS -X utf8 - <<'P09_PARENT_29N2'")
    eq('heredoc',parts[-1],'P09_PARENT_29N2')
    body='\n'.join(parts[2:-1])
    tree=ast.parse(body)
    fragment=body[:body.index('\ntry:\n')].rstrip()+'\n'
    code=(D/'init29n2.py').read_text(encoding='utf-8')
    eq('same observation code',fragment in code,True)
    eq('no writes',[(x.func.id,[ast.literal_eval(v) for v in x.args[1:]]) for x in ast.walk(tree)
                   if isinstance(x,ast.Call) and isinstance(x.func,ast.Name)
                   and x.func.id=='open'],[('open',['rb'])])
    obs=simulated(m)
    eq('observed only',json.loads(obs)['state'],'OBSERVED_ONLY')
    eq('fresh matching parent',m._confirm(obs,m.digest(obs),lambda:obs),[2,51])
    deny('access',lambda:simulated(m,'parent'),'parent')
    deny('executable',lambda:simulated(m,'interpreter'),'interpreter')
    deny('slot',lambda:simulated(m,'occupied'),'occupied')
    deny('authority',lambda:m._confirm(obs,'0'*64,lambda:obs),'unbound observation')
    changed=m.encoded(dict(json.loads(obs),parent=[2,52]))
    deny('drift',lambda:m._confirm(obs,m.digest(obs),lambda:changed),'parent or interpreter drift')
    plan=(D/'SOFTWARE56.json').read_bytes()
    rows=m._rows(plan)
    render=load(D.parent/'29n/render29n.py','4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e')
    inv=render.inventory()
    eq('56 distinct independent pins',({r['key']:r['sha256'] for r in rows}==inv,len(inv)),(True,56))
    eq('all destinations',all(r['relative']=='software/'+r['key'] for r in rows),True)
    damaged=json.loads(plan)
    damaged['entries'][0]['sha256']='0'*64
    bad=(json.dumps(damaged,sort_keys=True,indent=2)+'\n').encode('ascii')
    deny('plan digest',lambda:m._rows(bad),'plan identity')
    # Actual paths are never substituted into the installer or contacted.
    # Exercise the same internal placement routine with private local roots and made-up bytes.
    LAB.mkdir()
    meta=LAB.stat()
    location=[meta.st_dev,meta.st_ino]
    fakes={r['key']:('artificial-'+str(i)).encode('ascii') for i,r in enumerate(rows)}
    fixture=[dict(r,sha256=m.digest(fakes[r['key']])) for r in rows]
    blob=dict(fakes)
    blob[rows[0]['key']]=b'changed'
    deny('member drift',lambda:m._place(LAB,location,fixture,blob),'software changed')
    deny('missing member',lambda:m._place(LAB,location,fixture,dict(list(fakes.items())[1:])),'payload count')
    deny('parent drift',lambda:m._place(LAB,[location[0],location[1]+77],fixture,fakes),'directory replacement')
    base=LAB/m.NAME
    eq('precheck creates nothing',base.exists(),False)
    layout,ev=m._place(LAB,location,fixture,fakes)
    reply=json.loads(layout)
    eq('handoff', (ev['state'],ev['layout_sha256']==m.digest(layout),set(reply)=={'host','roots','software'}),
       ('SOFTWARE_ONLY',True,True))
    eq('unique receipts',len({tuple(r['location'][1:]) for r in ev['entries']}),56)
    eq('pinned root',ev['root']==m._identity(base,True),True)
    eq('pinned store',ev['store']==m._identity(base/'admin',True),True)
    eq('anchors',reply['roots']==dict(
       source=m._identity(base/'source',True),objects=m._identity(base/'objects',True),
       mutex=m._identity(base/'admin/mutex',False)),True)
    eq('lock bytes',(base/'admin/mutex').read_bytes()==b'\0',True)
    eq('no business artifacts',(list((base/'source').iterdir()),list((base/'objects').iterdir()),
       [p.name for p in (base/'admin').iterdir()]),([],[],['mutex']))
    eq('all payloads exact',all(Path(reply['software'][k]).read_bytes()==v for k,v in fakes.items()),True)
    # Translate only the PC lab prefix to a fictitious POSIX prefix, no command executed.
    logical=dict(host=reply['host'],software={k:'/manual/new/'+Path(v).relative_to(base).as_posix()
            for k,v in reply['software'].items()},roots={k:['/manual/new/'+Path(v[0]).relative_to(base).as_posix(),*v[1:]]
            for k,v in reply['roots'].items()})
    raw=m.encoded(logical)
    proposal=render.render(raw,m.digest(raw))
    eq('render path contract',proposal.startswith(b'nvidia-smi --help '),True)
    try:
        m._place(LAB,location,fixture,fakes)
    except FileExistsError as exc:
        eq('existing root unchanged',Path(exc.filename)==base and m._identity(base,True)==ev['root'],True)
    else:
        raise AssertionError('second root accepted')
    eq('old software unchanged',all(Path(reply['software'][k]).read_bytes()==v for k,v in fakes.items()),True)
    print('PASS PC only, virtual observer and 56 synthetic files; no live credentials or deployment')


if __name__=='__main__':
    with (R/'first_29n2.txt').open('x',encoding='utf-8',newline='\n') as out:
        with redirect_stdout(out), redirect_stderr(out):
            try:
                acceptance()
            except BaseException:
                traceback.print_exc()
                raise
