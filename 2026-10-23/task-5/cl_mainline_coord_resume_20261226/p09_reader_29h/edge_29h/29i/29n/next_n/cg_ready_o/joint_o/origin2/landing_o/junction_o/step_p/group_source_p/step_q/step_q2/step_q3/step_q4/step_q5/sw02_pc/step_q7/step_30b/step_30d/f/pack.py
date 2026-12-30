"""Offline packaging and incremental checks. Never load service or role code."""
import ast, hashlib, io, json, re, types, zipfile
from pathlib import Path
here = Path(__file__).resolve().parent
rec = here/'records'
sha = lambda b:hashlib.sha256(b).hexdigest()
with (rec/'run').open('x',encoding='utf8') as log:
    def check(label, seen, expected):
        print(label,'observed',seen,'expected',expected,file=log,flush=True)
        if seen!=expected:
            raise ValueError(label)
    rows=(rec/'i').read_text(encoding='utf8').splitlines()
    raw, pins = {}, {}
    for row in rows[:33]:
        n,kind,h,path=row.split(' ',3)
        n=int(n)
        raw[n]=Path(path).read_bytes()
        pins[n]=h
        check(n,sha(raw[n]),h)
        if n in (2,8,10,12,14,16,18,20):
            lines=raw[n].decode('utf-8-sig').splitlines()
            check(('receipt',n),lines[1],'draft sha256 after fill: '+pins[n-1])
            check(('result',n),lines[-1],'RESULT: PASS')
    m=types.ModuleType('candidate')
    exec(compile(raw[32],'once06.py','exec'),m.__dict__)
    members={'once06.py':raw[32],'watch30d.py':raw[23],'services30b.py':raw[21]}
    host=json.loads(raw[30])
    check('member',host['member'],m.SEED)
    check('host and delta',(m.HOST,m.DELTA),(pins[29],pins[30]))
    check('services',(m.WATCH,m.SERVICE),(pins[23],pins[21]))
    check('independent_only',host['independent_only']['services30b.py']['sha256'],m.SERVICE)
    check('host entry',host['host']['entry']['sha256'],m.HOST)
    check('host collision',sorted(set(members)&set(host['host']['software'])),[])
    check('release candidate',host['status'],'candidate-only')
    def exact(images):
        return set(images)==set(members) and all(images[k]==v for k,v in members.items())
    check('intended set',exact(members),True)
    check('added host file',exact(dict(members,**{'release06.py':raw[29]})),False)
    check('changed service',exact({**members,'services30b.py':raw[21]+b' '}),False)
    def slot(role,seed):
        try:
            return m._name(role,seed)
        except ValueError:
            return None
    names=[slot(k,20261006) for k in ('dispatch','control','observer','vault')]
    check('unique fixed names',len(set(names)-{None}),4)
    check('wrong member',slot('control',20261007),None)
    check('wrong role',slot('holder',20261006),None)
    tree=ast.parse(raw[32])
    fn={node.name:node for node in ast.walk(tree) if isinstance(node,ast.FunctionDef)}
    for name,guard in [('begin','self.original.begin'),('arm','self.original.arm')]:
        calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(fn[name])
                     if isinstance(n,ast.Call) and ast.unparse(n.func) in (guard,'self.spend'))
        check(name,[s for _,s in calls],[guard,'self.spend'])
    check('stable key parameters',[a.arg for a in fn['_name'].args.args],['role','seed'])
    trial=rec/'t'
    m._create(trial,b'ordinary scratch')
    check('first write',trial.read_bytes(),b'ordinary scratch')
    try:
        m._create(trial,b'different ordinary scratch')
    except FileExistsError:
        outcome='exclusive refusal'
    else:
        outcome='duplicate'
    check('second write',outcome,'exclusive refusal')
    check('original survives',trial.read_bytes(),b'ordinary scratch')
    for row in rows:
        if row.startswith('>'):
            check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
    for key,source in [('adapter',raw[32]),('packer',Path(__file__).read_bytes())]:
        calls=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(source)) if isinstance(n,ast.Call)})
        print(key,'direct',calls,file=log)
        check(key+' destructive primitives',[s for s in calls if re.search(
              r'\b(unlink|rmtree|rename|remove|replace|kill|terminate|chmod|chown|truncate)\b',s)],[])
    out=here/'P09F.zip'
    with zipfile.ZipFile(out,'x') as z:
        for k,v in members.items():
            z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(io.BytesIO(out.read_bytes()),'r') as z:
        check('ordered members',z.namelist(),list(members))
        check('all bytes',exact({k:z.read(k) for k in z.namelist()}),True)
    print('raw bytes',sum(map(len,members.values())),'archive bytes',out.stat().st_size,
          'archive sha256',sha(out.read_bytes()),file=log)
    print('No protected directory, peer, launch or original acceptance exercised.',file=log)
