"""Install candidate for the new DT2 job. Replaces only the PC construction, never the live job. No service."""
import ast,hashlib,sys,io,contextlib,json,zlib,difflib,re
from pathlib import Path
D=Path(__file__).resolve().parent
P=D/'work'
T=D.parents[8]
OLD=D.parent/'step_30a'/'work'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(key,left,right):
    print(key,'observed',left,'expected',right,flush=True)
    if type(left)!=type(right) or left!=right:raise ValueError(key)
def read(p,h):
    if not (p.resolve()==p and p.is_file()):raise ValueError('location')
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError('source '+p.name)
    return b
def put(p,b):
    if p.suffix in ('.py','.in'):ast.parse(b,feature_version=(3,10))
    with p.open('xb') as f:
        if f.write(b)!=len(b):raise IOError('length')
    if read(p,sha(b))!=b:raise ValueError('write')
    return sha(b)
def wire(d):return json.dumps(d,sort_keys=True,ensure_ascii=True,separators=(',',':')).encode()
APP=OLD.parent/'dt2_application'
NEW=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/DT2/t5'
v=json.loads(read(OLD.parent/'records/software.json','fa7209c35fff632b422dd53c21d4ba31d365a531e0630a0f1363d01c039acdb4'))
c=json.loads(read(OLD.parent/'records/control.json','3ab356a269ae67ed9ee96981c7f42abf1a9d7f83744bb2c00cc1127080e8d93a'))
manifest=c['files']
def src(k):return old(k)
def old(k):
    rel,h=manifest[k]
    return read(OLD/rel,h)
def change(b,pairs):
    for x,y in pairs:
        a=x.encode()
        if x==y or a not in b:raise ValueError('unexpected base')
        b=b.replace(a,y.encode())
    return b
def once(b,x,y):
    if b.count(x.encode())!=1:raise ValueError('singularity')
    return change(b,[(x,y)])
def update(o,k,b):
    name=manifest[k][0]
    o[k]=[name,put(P/name,b)]
    return o[k][1]
def dep(o,k):return manifest[k][1],o[k][1]
def build():
    read(Path(__file__),sys.argv[1])
    eq('new isolated source area',P.exists(),False)
    eq('same PC depth',P.parents[9]==T and P.parents[5].name=='next_n',True)
    eq('29N original interpreter',sys.flags.isolated==sys.dont_write_bytecode==sys.flags.utf8_mode==1 and __debug__,True)
    before=old('SOFTWARE.tsv')
    parts=[l.split('\t') for l in before.decode('ascii').splitlines()]
    source={n:(int(t),h) for n,t,h in parts}
    eq('prior entries',len(source),56)
    a=read(APP/'F029_APP.tsv','8629688a990e8c95c2740e21a283467aa0a00dcd2d9c37c5142a7e1109d40567')
    fast=read(NEW.parent/'F029.tsv','195a81b14dd35c30ebfa2f89c315dc493b375718ae857b3191b1a84b8aacca44')
    def parse(data):
        lines=data.decode('ascii').splitlines()
        eq('header',lines.pop(0),'path\tbytes\tsha256')
        out={}
        for line in lines:
            k,n,h=line.split('\t')
            if k in out:raise ValueError('duplicate')
            out[k]=(int(n),h)
        return out
    app,fresh=parse(a),parse(fast)
    eq('application and changes',(len(app),len(fresh),len(set(fresh)&set(source))),(60,18,13))
    names={Path(n).name:n for n in source}
    launch=names['launch_dense.py']
    eq('DT2 complete',set(app)==(set(source)|set(fresh))-{launch} and all(app[k]==r for k,r in fresh.items()),True)
    changes={'launch_dense.py':read(D/'launch_31b.py.in','baa31c306a43e2386bfb775199eff04149e1d31474bd9a596f7a9c9911452f1a'),
             'read_joint.py':old('read_joint.py')}
    for k in ('basis.json','meter_r3.py','batch_n.py'):
        changes[k]=read(APP/k,app[names[k]][1])
        eq('launcher pin '+k,sha(changes[k]).encode() in changes['launch_dense.py'],True)
    eq('B4 read unchanged',app[names['read_joint.py']]==source[names['read_joint.py']],True)
    eq('binding changed only',set(k for k in app if k not in fresh and app[k]!=source[k]),
          {names[k] for k in ('batch_n.py','meter_r3.py','basis.json')})
    app[launch]=(len(changes['launch_dense.py']),sha(changes['launch_dense.py']))
    table=''.join(f'{k}\t{t}\t{h}\n' for k,(t,h) in sorted(app.items())).encode('ascii')
    rows=[l.split('\t') for l in table.decode('ascii').splitlines()]
    total=sum(int(t) for _,t,_ in rows)
    eq('installation scope',len(rows),61)
    dirs={'','t5'}
    for k in app:
        path='t5/'+k
        while '/' in path:
            path=path.rsplit('/',1)[0]
            dirs.add(path)
    eq('directories',len(dirs),65)
    P.mkdir()
    for n in ('variant','install_ready'):(P/n).mkdir()
    o={}
    for k,b in changes.items():o[k]=['variant/'+k,put(P/'variant'/k,b)]
    update(o,'SOFTWARE.tsv',table)
    def write(k,changes):return update(o,k,change(old(k),changes))
    pins=[dep(o,'SOFTWARE.tsv'),dep(o,'launch_dense.py')]
    size=(str(v['software']),str(total))
    root=('P12_DT_30A01','P12_DT_31B01')
    count=('(56,65,','(61,65,')
    write('tree_o.py',pins+[root,size,('len(out)==56','len(out)==61')])
    write('install_o.py.in',[size])
    map_new={names[k]:k for k in changes}
    prior=old('software_o.py').decode('utf8')
    select=prior[prior.index('        variants='):prior.index("        if p.resolve")]
    newer=("        variants="+repr(map_new)+"\n        overlay="+repr(tuple(sorted(fresh)))+
        "\n        p=D/'variant'/variants[path] if path in variants else (T/"+repr(NEW.relative_to(T).as_posix())+
        "/path if path in overlay else T/path)\n        if not(p.suffix=='.py' or (path=="+
        repr(names['basis.json'])+" and p==D/'variant'/'basis.json')):\n            raise ValueError('type')\n")
    write('software_o.py',pins+[size,(select,newer),(',56)',',61)'),(',55)',',60)'),('outside-56','outside-61'),('in 56','in 61')])
    write('pack_o.py',[dep(o,k) for k in ('tree_o.py','install_o.py.in','software_o.py')]+
          [('DT30A1_SOFTWARE','DT31B1_SOFTWARE'),('original 56','bound 61')])
    sys.path.insert(0,str(P))
    import pack_o
    eq('pack origin',Path(pack_o.__file__)==P/'pack_o.py',True)
    notes=io.StringIO()
    try:
        with contextlib.redirect_stdout(notes):request=pack_o.make()
    finally:
        put(D/'records/software_checks.txt',notes.getvalue().encode('utf8'))
    eq('first line',request.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    boundary='DT31B1_SOFTWARE'
    script=request.decode('ascii').split("<<'"+boundary+"'\n",1)[1].rsplit('\n'+boundary+'\n',1)[0]
    unit=ast.parse(script,feature_version=(3,10)).body
    eq('static wire',ast.unparse(unit[-2].targets[0]),'WIRE')
    eq('installation method',ast.unparse(unit[-1]),'raise SystemExit(main(WIRE))')
    blob=zlib.decompress(bytes.fromhex(ast.literal_eval(unit[-2].value)))
    prefix,sep,data=blob.partition(b'\0')
    eq('wire table',prefix==table and sep==b'\0',True)
    eq('wire size',len(data),total)
    offset=0
    for i,(n,t,h) in enumerate(rows,1):
        part=data[offset:offset+int(t)]
        offset+=int(t)
        exact=changes[map_new[n]] if n in map_new else read((NEW if n in fresh else T)/n,h)
        eq('wire '+str(i),part==exact and sha(part)==h and len(part)==int(t),True)
    eq('wire complete',offset==len(data) and len(rows)==61,True)
    g={'__name__':'validation_only'}
    exec(compile(read(P/'tree_o.py',o['tree_o.py'][1]),'<candidate-spec>','exec'),g)
    eq('new destination',g['NEW'],root[1])
    eq('members',len(g['spec'](table)),61)
    unit=4096
    need=sum((int(u)+unit-1)//unit*unit for _,u,h in rows)+2*65*unit
    idem=(v['request'],sha(request))
    length=(str(v['transport']),str(len(request)))
    dom=('P12_DT_30A_AUDIT01','P12_DT_31B_AUDIT01')
    attempt=('P12_DT_INSTALL_30A01','P12_DT_INSTALL_31B01')
    filename=('INSTALL_30A1.sh','INSTALL_31B1.sh')
    write('control_o.py.in',[size,idem,count])
    write('journal_o.py',[dom,idem,dep(o,'tree_o.py'),dep(o,'control_o.py.in')])
    write('seal_o.py',[filename,idem,length,dep(o,'pack_o.py')])
    write('private_o.py',[dom,filename,length,dep(o,'seal_o.py'),dep(o,'pack_o.py')])
    write('custody_o.py',[filename,dep(o,'private_o.py'),dep(o,'journal_o.py')])
    deps=['custody_o.py','journal_o.py','private_o.py','seal_o.py','tree_o.py','control_o.py.in']
    contact=write('contact_o.py',[dep(o,k) for k in deps]+[attempt,filename,length,size,('files=56','files=61')])
    issuer=write('issue_o_r2.py',[dep(o,'contact_o.py'),filename,dom,attempt,('DT30A1_SW_SLOT','DT31B1_SW_SLOT'),('DT30A1_r2','DT31B1_r2')])
    eq('isolation',dom[1] in (P/'private_o.py').read_text() and dom[0] not in (P/'private_o.py').read_text(),True)
    eq('new bindings',len(o),17)
    status=dict(files=o,software=total,transport=len(request),request=sha(request),domain=dom[1],attempt=attempt[1],
                software_nodes=65+61,forecast_at_4096=need,wrapper=v['wrapper'],issuer=issuer,contact=contact)
    put(D/'records/software.json',wire(status))
    print('NEW SOFTWARE ONLY',total,len(request),need,65+61)
    print('No transport, private instance, approval or reservation.')
if __name__=='__main__':build()
