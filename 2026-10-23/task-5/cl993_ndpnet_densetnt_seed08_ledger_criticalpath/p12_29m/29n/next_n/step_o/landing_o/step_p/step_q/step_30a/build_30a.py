"""Local source substitution, manifest binding and reversible transmission check. No service."""
import ast,hashlib,sys,io,contextlib,json,zlib,difflib,re
from pathlib import Path
D=Path(__file__).resolve().parent
P=D/'work'
T=D.parents[8]
OLD=D.parent/'step_q5'/'work'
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
s=json.loads(read(D/'sources_30a.json','10aec91304ace3e1e1da2ec0b0480dd4f6f9efa1b1812778c346c15ef7aa079f'))
s.update(json.loads(read(D/'delta_inputs.json','8155f198b63b8149c2455234a9569e8c19cb69d344857302bad11a1d16ade60a')))
def src(k):return read(T/s[k][0],s[k][1])
for key in ('trace','change'):src(key)
manifest=json.loads(src('C7790'))['files']
v=json.loads(src('C7763'))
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
    before=src('SOFTWARE')
    eq('old catalogue',before==old('SOFTWARE.tsv') and src('C7856')==old('launch_dense.py'),True)
    parts=[l.split('\t') for l in before.decode('ascii').splitlines()]
    eq('56 and unique',len(set(n for n,_,_ in parts))==len(parts)==56,True)
    m={Path(n).name:(n,int(t),h) for n,t,h in parts}
    ref=s['orig_bridge/reader.py'][1]
    prior=s['bReader'][1]
    raw=src('rAB.sha256')
    q=json.loads(src('KIT24.json'))
    eq('source evidence',q['code/bridge/reader.py']==ref and q['AB.sha256']==sha(raw)
           and (ref+'  bridge/reader.py') in raw.decode().splitlines() and sha(raw).encode() in src('rAB_inputs22.py'),True)
    eq('generation code distinct',ref!=prior and src('orig_bridge/reader.py')!=src('bReader'),True)
    eq('T1 identity preserved',prior.encode() in src('anchor_n.py') and m['anchor_n.py'][2]==s['anchor_n.py'][1],True)
    changes={}
    old_inputs={'launch_dense.py':src('C7856')}
    for n in ('read_joint.py','meter_r3.py','batch_n.py'):old_inputs[n]=src(n)
    for n,b in old_inputs.items():eq('base '+n,(len(b),sha(b))==m[n][1:],True)
    old_select="REFERENCE=a.T1_SOFTWARE['bridge/reader.py']"
    new_select="REFERENCE='"+ref+"'"
    edits={'read_joint.py':[(old_select,new_select)]}
    for n,deps in (('read_joint.py',()),('meter_r3.py',('read_joint.py',)),('batch_n.py',('meter_r3.py',)),
                   ('launch_dense.py',('meter_r3.py','batch_n.py'))):
        if deps:edits[n]=[(m[a][2],sha(changes[a])) for a in deps]
        b=old_inputs[n]
        for x,y in edits[n]:b=once(b,x,y)
        changes[n]=b
        for x,y in reversed(edits[n]):b=once(b,y,x)
        eq('reverse exact '+n,b==old_inputs[n],True)
    delta=''.join(''.join(difflib.unified_diff(old_inputs[k].decode().splitlines(True),b.decode().splitlines(True),
                 fromfile='previous/'+k,tofile='variant/'+k,n=0)) for k,b in changes.items())
    put(D/'records/source.diff',re.sub(r'[0-9a-f]{64}',lambda r:'<'+('B4-source' if r.group()==ref else 'old-pin' if r.group() in {x[2] for x in m.values()} else 'new-pin')+'>',delta).encode())
    table=before
    for k,b in changes.items():
        n,t,h=m[k]
        table=once(table,f'{n}\t{t}\t{h}',f'{n}\t{len(b)}\t{sha(b)}')
    rows=[l.split('\t') for l in table.decode('ascii').splitlines()]
    total=sum(int(u) for n,u,h in rows)
    eq('same logical paths',[f[0] for f in rows]==[f[0] for f in parts],True)
    eq('changed rows',sum(x!=y for x,y in zip(parts,rows,strict=True)),4)
    eq('unchanged software',sum(x==y for x,y in zip(parts,rows,strict=True)),52)
    eq('original totals',sum(int(t) for _,t,_ in parts)==v['software']==422679,True)
    eq('original journal bytes',v['transport']==296381 and v['request'].encode() in old('journal_o.py'),True)
    eq('wrapper unchanged',v['wrapper']==sha(src('wrapper')),True)
    P.mkdir()
    for n in ('variant','install_ready'):(P/n).mkdir()
    o={}
    for k,b in changes.items():o[k]=['variant/'+k,put(P/'variant'/k,b)]
    update(o,'SOFTWARE.tsv',table)
    def write(k,changes):return update(o,k,change(old(k),changes))
    pins=[dep(o,'SOFTWARE.tsv'),dep(o,'launch_dense.py')]
    size=(str(v['software']),str(total))
    root=('P12_DT_29Q05','P12_DT_30A01')
    write('tree_o.py',pins+[root,size])
    write('install_o.py.in',[size])
    map_new={m[k][0]:k for k in changes}
    before_select="        p=D/'variant'/'launch_dense.py' if path==STEM+'/launch_dense.py' else T/path"
    new_select="        variants="+repr(map_new)+"\n        p=D/'variant'/variants[path] if path in variants else T/path"
    write('software_o.py',pins+[size,(before_select,new_select)])
    write('pack_o.py',[dep(o,k) for k in ('tree_o.py','install_o.py.in','software_o.py')]+[('DT29Q5_SOFTWARE','DT30A1_SOFTWARE')])
    sys.path.insert(0,str(P))
    import pack_o
    eq('pack origin',Path(pack_o.__file__)==P/'pack_o.py',True)
    notes=io.StringIO()
    try:
        with contextlib.redirect_stdout(notes):request=pack_o.make()
    finally:
        put(D/'records/software_checks.txt',notes.getvalue().encode('utf8'))
    eq('first line',request.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    boundary='DT30A1_SOFTWARE'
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
        exact=changes[map_new[n]] if n in map_new else read(T/n,h)
        eq('wire '+str(i),part==exact and sha(part)==h and len(part)==int(t),True)
    eq('wire complete',offset==len(data) and len(rows)==56,True)
    g={'__name__':'validation_only'}
    exec(compile(read(P/'tree_o.py',o['tree_o.py'][1]),'<candidate-spec>','exec'),g)
    eq('new destination',g['NEW'],root[1])
    eq('members',len(g['spec'](table)),56)
    for k,tab in [('one-bit',bytes([table[0]^1])+table[1:]),('old',before)]:
        try:g['spec'](tab)
        except g['Hold'] as e:bad=str(e)
        else:bad=None
        eq('refusal '+k,bad,'manifest')
    unit=4096
    need=sum((int(u)+unit-1)//unit*unit for _,u,h in rows)+2*65*unit
    idem=(v['request'],sha(request))
    length=(str(v['transport']),str(len(request)))
    dom=('P12_DT_29Q_AUDIT05','P12_DT_30A_AUDIT01')
    attempt=('P12_DT_INSTALL_29Q05','P12_DT_INSTALL_30A01')
    filename=('INSTALL_29Q5.sh','INSTALL_30A1.sh')
    write('control_o.py.in',[size,idem])
    write('journal_o.py',[dom,idem,dep(o,'tree_o.py'),dep(o,'control_o.py.in')])
    write('seal_o.py',[filename,idem,length,dep(o,'pack_o.py')])
    write('private_o.py',[dom,filename,length,dep(o,'seal_o.py'),dep(o,'pack_o.py')])
    write('custody_o.py',[filename,dep(o,'private_o.py'),dep(o,'journal_o.py')])
    deps=['custody_o.py','journal_o.py','private_o.py','seal_o.py','tree_o.py','control_o.py.in']
    contact=write('contact_o.py',[dep(o,k) for k in deps]+[attempt,filename,length,size])
    issuer=write('issue_o_r2.py',[dep(o,'contact_o.py'),filename,dom,attempt,('DT29Q5_SW_SLOT','DT30A1_SW_SLOT'),('DT29Q5_r2','DT30A1_r2')])
    eq('isolation',dom[1] in (P/'private_o.py').read_text() and dom[0] not in (P/'private_o.py').read_text(),True)
    eq('new bindings',len(o),16)
    status=dict(files=o,software=total,transport=len(request),request=sha(request),domain=dom[1],attempt=attempt[1],
                software_nodes=65+56,forecast_at_4096=need,wrapper=v['wrapper'],issuer=issuer,contact=contact)
    put(D/'records/software.json',wire(status))
    print('NEW SOFTWARE ONLY',total,len(request),need,65+56)
    print('No transport, private instance, approval or reservation.')
if __name__=='__main__':build()
