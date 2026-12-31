"""Install candidate for the new DT2 job. Replaces only the PC construction, never the live job. No service."""
import ast,hashlib,sys,io,contextlib,json,zlib,difflib,re
from pathlib import Path
D=Path(__file__).resolve().parent
P=D/'work'
T=D.parents[8]
OLD=D.parent/'step_31b02'/'work'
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
COLD=P/'variant'
NEW=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/DT2/t5'
v=json.loads(read(OLD.parent/'records/software.json','68e91d0baf925983004fcea33d8ecea08feb229720116b2ca23af5704ea7b7a9'))
c=json.loads(read(OLD.parent/'records/control.json','2a91adb1926020737c44ab43f701c2b9cf053bcb647f840fd20703965ad01ae8'))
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
    eq('selected local candidate, no install area',COLD.is_dir() and not (P/'install_ready').exists(),True)
    eq('same PC depth',P.parents[9]==T and P.parents[5].name=='next_n',True)
    eq('29N original interpreter',sys.flags.isolated==sys.dont_write_bytecode==sys.flags.utf8_mode==1 and __debug__,True)
    before=old('SOFTWARE.tsv')
    parts=[l.split('\t') for l in before.decode('ascii').splitlines()]
    source={n:(int(t),h) for n,t,h in parts}
    eq('prior entries',len(source),61)
    eq('original order',list(source)==sorted(source),True)
    fast=read(NEW.parent/'F029.tsv','195a81b14dd35c30ebfa2f89c315dc493b375718ae857b3191b1a84b8aacca44')
    fresh={k:(int(t),h) for k,t,h in (row.split('\t') for row in fast.decode('ascii').splitlines()[1:])}
    eq('w6 unchanged',len(fresh)==18 and all(source[k]==val for k,val in fresh.items()),True)
    names={Path(n).name:n for n in source}
    # Keep the selected manifest immutable. Only the DT gate, first fault
    # vocabulary and their dependent software pins differ from 31B02.
    table=read(COLD/'SOFTWARE.tsv','e359d91a6491a771987715943f253edc68b5ed003fb8068a581c2a4d552a1df1')
    rows=[l.split('\t') for l in table.decode('ascii').splitlines()]
    app={n:(int(t),h) for n,t,h in rows}
    eq('same 61 paths and order',[n for n,t,h in rows],list(source))
    affected='fit_n_r3.py f029.py job29r2.py link_n.py basis.json meter_r3.py batch_n.py launch_dense.py'.split()
    eq('scoped delta',sorted(k for k in app if source[k]!=app[k]),sorted(names[k] for k in affected))
    changes={k:read(COLD/k,app[names[k]][1]) for k in affected+['read_joint.py']}
    for k,b in changes.items():
        eq('selected '+k,(len(b),sha(b)),app[names[k]])
        if k.endswith('.py'):ast.parse(b,feature_version=(3,10))
    for parent,children in [('job29r2.py',['f029.py']),('link_n.py',['f029.py','job29r2.py']),
                            ('basis.json',affected[:4]),('meter_r3.py',['basis.json']),
                            ('batch_n.py',['meter_r3.py']),('launch_dense.py',affected[4:7])]:
        for k in children:
            eq('binding '+parent+' -> '+k,sha(changes[k]).encode() in changes[parent],True)
    total=sum(int(t) for _,t,_ in rows)
    eq('installation scope',len(rows),61)
    dirs={'','t5'}
    for k in app:
        path='t5/'+k
        while '/' in path:
            path=path.rsplit('/',1)[0]
            dirs.add(path)
    eq('directories',len(dirs),65)
    (P/'install_ready').mkdir()
    o={k:['variant/'+k,sha(b)] for k,b in changes.items()}
    o['SOFTWARE.tsv']=['variant/SOFTWARE.tsv',sha(table)]
    def write(k,changes):return update(o,k,change(old(k),changes))
    pins=[dep(o,'SOFTWARE.tsv'),dep(o,'launch_dense.py')]
    size=(str(v['software']),str(total))
    root=('P12_DT_31B02','P12_DT_31B03')
    write('tree_o.py',pins+[root,size])
    write('install_o.py.in',[size])
    map_new={names[k]:k for k in changes}
    k='software_o.py'
    o[k]=[k,sha(read(P/k,'9e24d348241d9cc8447fad02e2b06782f14046972eba7a7014149daf9ff0a6b1'))]
    write('pack_o.py',[dep(o,k) for k in ('tree_o.py','install_o.py.in','software_o.py')]+
          [('DT31B2_SOFTWARE','DT31B3_SOFTWARE')])
    sys.path.insert(0,str(P))
    import pack_o
    eq('pack origin',Path(pack_o.__file__)==P/'pack_o.py',True)
    notes=io.StringIO()
    try:
        with contextlib.redirect_stdout(notes):request=pack_o.make()
    finally:
        put(D/'records/software_checks.txt',notes.getvalue().encode('utf8'))
    eq('first line',request.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    boundary='DT31B3_SOFTWARE'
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
    dom=('P12_DT_31B_AUDIT02','P12_DT_31B_AUDIT03')
    attempt=('P12_DT_INSTALL_31B02','P12_DT_INSTALL_31B03')
    filename=('INSTALL_31B2.sh','INSTALL_31B3.sh')
    write('control_o.py.in',[size,idem])
    write('journal_o.py',[dom,idem,dep(o,'tree_o.py'),dep(o,'control_o.py.in')])
    write('seal_o.py',[filename,idem,length,dep(o,'pack_o.py')])
    write('private_o.py',[dom,filename,length,dep(o,'seal_o.py'),dep(o,'pack_o.py')])
    write('custody_o.py',[filename,dep(o,'private_o.py'),dep(o,'journal_o.py')])
    deps=['custody_o.py','journal_o.py','private_o.py','seal_o.py','tree_o.py','control_o.py.in']
    contact=write('contact_o.py',[dep(o,k) for k in deps]+[attempt,filename,length,size])
    issuer=write('issue_o_r2.py',[dep(o,'contact_o.py'),filename,dom,attempt,('DT31B2_SW_SLOT','DT31B3_SW_SLOT'),('DT31B2_r2','DT31B3_r2')])
    eq('isolation',dom[1] in (P/'private_o.py').read_text() and dom[0] not in (P/'private_o.py').read_text(),True)
    eq('new bindings',len(o),21)
    status=dict(files=o,software=total,transport=len(request),request=sha(request),domain=dom[1],attempt=attempt[1],
                software_nodes=65+61,forecast_at_4096=need,wrapper=v['wrapper'],issuer=issuer,contact=contact)
    put(D/'records/software.json',wire(status))
    print('NEW SOFTWARE ONLY',total,len(request),need,65+61)
    print('No transport, private instance, approval or reservation.')
if __name__=='__main__':build()
