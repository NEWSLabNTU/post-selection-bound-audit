"""Build the local software candidate from explicitly bound ordinary code only.
No order or private log is consumed. No execution of the generated installer."""
import ast,contextlib,hashlib,io,json,sys,zlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
O=D.parents[3]
N=O.parent
P=D/'work'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed=',x,'expected=',y,flush=True)
    if type(x)!=type(y) or x!=y:raise ValueError(k)
def load(p,digest):
    b=p.read_bytes()
    eq('literal '+p.name,p.resolve()==p and sha(b)==digest,True)
    return b
def put(p,b):
    if p.suffix in ('.py','.in'):ast.parse(b,feature_version=(3,10))
    with p.open('xb') as f:
        if f.write(b)!=len(b):raise IOError('short')
    eq('readback '+p.name,p.resolve()==p and p.read_bytes()==b,True)
    return sha(b)
def packed(v):return json.dumps(v,sort_keys=True,ensure_ascii=True,separators=(',',':')).encode()
src=json.loads(load(D/'SOURCES_Q5.json','ffb8873896921a4b8e1fe644f46588a3729e498cb6fbc4dc93439f339b89c8f6'))
def key(name):return src[name][1]
def old(name):
    path,h=src[name]
    return load(T/path,h)
def change(b,terms):
    s=b.decode('utf8')
    for before,after in terms:
        if before not in s or before==after:raise ValueError('missing substitution in approved base')
        s=s.replace(before,after)
    return s.encode('utf8')
def derive(name,relative,changes,built):
    b=old(name)
    result=change(b,changes)
    built[name]=[relative,put(P/relative,result)]
    return built[name][1]
def generate():
    eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('new root',P.exists(),False)
    eq('layout',P.parents[9]==T and P.parents[5]==N and P.parents[4]==O,True)
    load(D/'patch_q5.py','98d180010c1ead5f87fe1481f16fe5916b0ff91e35c9ad5a5b5762fa716dbf52')
    sys.path.insert(0,str(D))
    import patch_q5 as patch
    eq('patch source',Path(patch.__file__)==D/'patch_q5.py',True)
    base=old('launch_dense.py')
    new=patch.new(base)
    eq('non-diagnostic bytes',patch.restore(new)==base,True)
    before=old('SOFTWARE.tsv')
    stem=N.relative_to(T).as_posix()+'/launch_dense.py'
    line=stem+'\t'+str(len(base))+'\t'+sha(base)
    eq('exact entry',before.decode('ascii').splitlines().count(line),1)
    table=change(before,[(line,stem+'\t'+str(len(new))+'\t'+sha(new))])
    total=418877+len(new)-len(base)
    eq('changed manifest rows',sum(a!=b for a,b in zip(table.splitlines(),before.splitlines(),strict=True)),1)
    eq('paths preserved',[x.partition(b'\t')[0] for x in table.splitlines()]==[x.partition(b'\t')[0] for x in before.splitlines()],True)
    P.mkdir()
    (P/'variant').mkdir()
    (P/'install_ready').mkdir()
    out={}
    def write(k,items,p=''):
        return derive(k,p+k,items,out)
    for k,b in [('launch_dense.py',new),('SOFTWARE.tsv',table)]:
        out[k]=['variant/'+k,put(P/'variant'/k,b)]
    pins=[(sha(before),sha(table)),(sha(base),sha(new))]
    size=('418877',str(total))
    depth=('T=D.parents[4]','T=D.parents[9]')
    tab=("D.parent/'SOFTWARE.tsv'","D/'variant'/'SOFTWARE.tsv'")
    root=('P12_DT_29O01','P12_DT_29Q05')
    tree=write('tree_o.py',pins+[root,size])
    install=write('install_o.py.in',[size])
    software=write('software_o.py',pins+[depth,tab,size,
        ('STEM=D.parent.relative_to(T)','STEM=D.parents[5].relative_to(T)'),
        ('        p=T/path',"        p=D/'variant'/'launch_dense.py' if path==STEM+'/launch_dense.py' else T/path"),
        ("D.parent.parent/'joint_n/fit_r3/basis.json'","D.parents[6]/'joint_n/fit_r3/basis.json'"),
        ("D/'order.json'","D.parents[4]/'order.json'")])
    pack=write('pack_o.py',[depth,tab,(key('tree_o.py'),tree),(key('install_o.py.in'),install),
                              (key('software_o.py'),software),('DT29O_SOFTWARE','DT29Q5_SOFTWARE')])
    sys.path.insert(0,str(P))
    import pack_o
    eq('origin',Path(pack_o.__file__)==P/'pack_o.py',True)
    notes=io.StringIO()
    try:
        with contextlib.redirect_stdout(notes):request=pack_o.make()
    finally:
        put(D/'records/software_checks.txt',notes.getvalue().encode())
    boundary='DT29Q5_SOFTWARE'
    code=request.decode('ascii').split("<<'"+boundary+"'\n",1)[1].rsplit('\n'+boundary+'\n',1)[0]
    body=ast.parse(code,feature_version=(3,10)).body
    eq('only static wire',ast.unparse(body[-2].targets[0]),'WIRE')
    eq('final instruction',ast.unparse(body[-1]),'raise SystemExit(main(WIRE))')
    blob=zlib.decompress(bytes.fromhex(ast.literal_eval(body[-2].value)))
    prefix,sep,data=blob.partition(b'\0')
    eq('transport table',prefix==table and sep==b'\0',True)
    eq('wire size',len(data),total)
    rows=table.decode('ascii').splitlines()
    offset=0
    for i,r in enumerate(rows,1):
        path,n,h=r.split('\t')
        part=data[offset:offset+int(n)]
        offset+=int(n)
        eq('wire member %d'%i,sha(part)==h and len(part)==int(n),True)
        if path==stem:eq('entry round trip',part==new,True)
    eq('wire complete',offset==len(data) and len(rows)==56,True)
    # Exercise the exact installed source verifier on a synthetic table mutation only.
    g={'__name__':'validation_only'}
    exec(compile((P/'tree_o.py').read_bytes(),'<candidate-spec>','exec'),g)
    eq('fresh',g['NEW'],'P12_DT_29Q05')
    eq('members',len(g['spec'](table)),56)
    try:g['spec'](bytes([table[0]^1])+table[1:])
    except g['Hold'] as e:bad=str(e)
    else:bad=None
    eq('mutant',bad,'manifest')
    unit=4096
    need=sum((int(x.split('\t')[1])+unit-1)//unit*unit for x in rows)+2*65*unit
    newpin=sha(request)
    oldinst='5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b'
    idem=(oldinst,newpin)
    length=('294172',str(len(request)))
    dom=('P12_DT_29O_AUDIT01','P12_DT_29Q_AUDIT05')
    attempt=('P12_DT_INSTALL_29O01','P12_DT_INSTALL_29Q05')
    filename=('INSTALL_29O.sh','INSTALL_29Q5.sh')
    ctrl=write('control_o.py.in',[size,idem])
    j=write('journal_o.py',[dom,idem,(key('tree_o.py'),tree),(key('control_o.py.in'),ctrl)])
    seal=write('seal_o.py',[filename,idem,length,(key('pack_o.py'),pack)])
    priv=write('private_o.py',[depth,dom,filename,length,(key('seal_o.py'),seal),(key('pack_o.py'),pack)])
    cust=write('custody_o.py',[filename,(key('private_o.py'),priv),(key('journal_o.py'),j)])
    deps=['custody_o.py','journal_o.py','private_o.py','seal_o.py','tree_o.py','control_o.py.in']
    contact=write('contact_o.py',[(key(k),out[k][1]) for k in deps]+[attempt,filename,length,size,
         ('e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca','6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce')],'install_ready/')
    issuer=write('issue_o_r2.py',[(key('contact_o.py'),contact),filename,dom,attempt,
          ('DT29O_SLOT','DT29Q5_SW_SLOT'),('DT29O_r2','DT29Q5_r2'),
          ('T=D.parents[5]','T=D.parents[10]')],'install_ready/')
    eq('new roots',dom[1] in (P/'private_o.py').read_text() and dom[0] not in (P/'private_o.py').read_text(),True)
    eq('entry count',len(out),13)
    status=dict(files=out,software=total,transport=len(request),request=newpin,domain=dom[1],attempt=attempt[1],
                software_nodes=65+56,forecast_at_4096=need,wrapper=key('ssh_log.py'),issuer=issuer,contact=contact)
    note=put(D/'records/software.json',packed(status))
    print('LOCAL-SOFTWARE',note,total,len(request),need)
    print('No protected location, transport, grant or reservation invoked.')
if __name__=='__main__':generate()