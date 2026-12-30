"""Private access appendix for the original custodian. No launch."""
from pathlib import Path
from hashlib import sha256
import sys,time,types,json,re,traceback
X=Path(__file__).resolve().parent
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def load(file,pin):
    m=types.ModuleType('admin')
    m.__file__=str(X/file)
    b=Path(m.__file__).read_bytes()
    need(h(b)==pin)
    exec(compile(b,m.__file__,'exec',dont_inherit=True),vars(m))
    return m
def main():
    prep=load('pre08i.py',sys.argv[2])
    st=load('static08i2.py','6a9c5269b1b3818a802e6588d2af4a959f1d73677f1aefd6cbff92c95de65faf')
    e=load('assemble08i.py','38bd34869b5c29743245b486969ce3ddb8c19c0b24c4249f95cd1a3bde9367c1')
    p,md,ack,pins=prep.pre()
    top=Path(json.load(sys.stdin))
    get,rel=st.kept,st.rel
    doc=top/'ACCESS_ISSUE.md'
    receipt=top/'CLAIMS_ACCESS_ISSUE.txt'
    exact=top/'command.guard'
    getp=lambda k:get(*pins[k])
    need(not (top/'request.sh').exists() and not (top/'P12_ND_29Q08.consumed').exists())
    for tag in ('ACCESS_Q','ACCESS_Q8'):
        p.pair(get(top/(tag+'.md')),get(top/('CLAIMS_'+tag+'.txt')))
    j=p.bridge()
    resource=(*pins['C8564'],12873)
    need(resource[1]=='eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7')
    j.bind08(*resource)
    inv=j.inventory()
    q=j.module(inv,'issue')
    t=j.decode(json.loads(getp('C8595')))
    d=j.decode(json.loads(getp('C8594')))
    e.pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    a=j.decode(p.parse(get(top/'review_30i2.stage')))
    s=j.decode(p.parse(get(top/'keeper_30i2.stage')))
    need(s['approval']==h(get(top/'review_30i2.stage')) and s['order']==a['order']==h(getp('C8556')))
    need(s['program']==a['program']==p.JOIN and s['holder']['epoch']==a['epoch']==e.EPOCH)
    need(a['generation']==registered['generation'] and q.same(s['review']['trust'],a['trust']))
    need(q.same(s['desk']['quote'],registered) and q.same({k:list(v) for k,v in s['review']['rows'].items()},d['confirmed_charge']))
    paths=[prep.O,top/'holder.json',top/'review.json',top/'desk.json',exact,top/'registry.json']
    blobs={k:get(top/(k+'.json')) for k in p.SECTIONS}
    f=j.decode(p.header(p.decode(blobs)))
    need(q.same(f,{**s['holder'],**s['review'],**s['desk'],**t}))
    j.reviewed30(a['reviewed'],f['approved_fields'],f['issuer_pin'],f['epoch'],a['epoch'])
    reg=p.parse(get(paths[-1]))
    need(reg['index']==f['index'] and reg['epoch']==a['epoch'] and reg['generation']==a['generation'])
    need(q.same(j.decode(reg['reservation']),registered))
    proof=get(top/'two_original_29q06.json',a['source'])
    mapped=p.parse(get(top/'mapped_29q06.json',a['receipt']))
    need(reg['resource']==[str(resource[0].relative_to(prep.T)),resource[1],12873])
    cmd=p.render(blobs,mapped,proof,registered,resource=resource)
    need(h(cmd)==reg['command'])
    phase=sys.argv[1]
    need(phase in ('draft','readback'))
    text=get(top/'ACCESS_ISSUE.static').decode('utf8')
    rows=st.table(text,'access')
    claims=st.table(text,'claims')
    need(len(claims)==20 and len(rows)==len(set(map(st.canonical,rows))))
    for i,(k,new) in enumerate((('C3','C8236'),('C4','C8235')),2):
        cid,mode,old,pin=claims[i].split(' | ')
        need(cid==k and mode=='exec' and h(get(prep.T/old[3:]))==pin)
        path,digest=pins[new]
        claims[i]=' | '.join([k,mode,rel(path),digest])
        rows=[s.replace(old,rel(path)) for s in rows]
    for line in claims:
        cid,kind,path,pin=line.split(' | ')
        get(prep.T/path[3:],pin)
    need(claims[14].endswith(' | '+pins['C8564'][1]))
    base='/home/thsxw/P12_ND_29O01'
    rows=[s for s in rows if st.canonical(s)!='NOWRITE | 241 | '+base]
    seen=set(map(st.canonical,rows))
    def add(s):
        if st.canonical(s) not in seen:
            rows.append(s)
            seen.add(st.canonical(s))
    add('WRITE | 241 | '+base+' # Creation of the designated attempt directory and named leaves only [C31][C5]')
    add('NOWRITE | 241 | '+base+'/side_q4 # Installed service is read only [C31][C5]')
    add('WRITE | 241 | /dev/null # Help output discarded [C31][C4]')
    for line in j.access30():need(st.canonical(line) in seen)
    for line in j.role_rows30(f['trust'],f['observer']):need(st.canonical(line) in seen)
    listed=f['listed']
    names=[listed['reference'],listed['landing'],*(v['path'] for v in listed['files'].values())]
    st.check(rows,names,j.module(inv,'S').locations(f['trust']),f['observer'])
    from pathlib import PurePosixPath
    group1,group2=j.proposed08(inv)
    work=PurePosixPath(j.VIEW).parent
    side,support=work/'side_q4',work/'support_q3'
    create=[side,support,support/'parent']+[side/k for k in group1]+[support/k for k in group2]
    need(str(work)==base+'/P12_ND_29Q08' and st.table(text,'pending_install')==list(map(str,create)))
    need(len(set(create))==len(create)==15 and f['observer']==str(side/'service_q3.py'))
    need(not set(map(str,create)) & set(names+list(j.module(inv,'S').locations(f['trust']))))
    runtime=list(rows)
    ro='NOWRITE | 241 | '+f['observer']
    need(ro in seen)
    rows=[s for s in rows if st.canonical(s)!=ro]
    seen.remove(ro)
    for path in create:
        need(work in path.parents and '..' not in path.parts and 'READ | 241 | '+str(path) in seen)
        need('NOWRITE | 241 | '+str(path) not in seen and 'WRITE | 241 | '+str(path) not in seen)
        add('WRITE | 241 | '+str(path)+' # Exclusive creation and readback only. Immutable for all runtime roles [C31][C5]')
    need(len(rows)==len(runtime)+14)
    need(all(st.canonical(s) in seen for s in runtime if st.canonical(s)!=ro))
    add('NOWRITE | 241 | '+base+'/support_q3 # Preserve the original installation [C31][C5]')
    for path in (exact,top/'gateF.txt',top/'draftF.pin'):
        for m in ('READ','WRITE'):add(m+' | pc | '+rel(path))
    if phase=='draft':
        need(not any(v.exists() for v in (doc,receipt,top/'draftF.pin')))
    # Preserve and compare the original command guard.
    need(get(exact)==cmd)
    more=[top/n for n in ('ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt',
          'mapped_29q06.json','two_original_29q06.json')]+[prep.R,pins['C8595'][0],pins['C8594'][0],top/'ACCESS_ISSUE.static']
    for i,path in enumerate(more+paths,21):
        claims.append('C%d | sha | %s | %s'%(i,rel(path),h(get(path))))
        for m in ('READ','CHECK'):add(m+' | pc | '+rel(path))
    need(len(claims)==36)
    digests=[h(get(x)) for x in paths]
    machine='ND08_PRIVATE | '+' | '.join(digests)+' [C31][C32][C33][C34][C35][C36]'
    mark=chr(96)*3
    lines=['# NDPNet private execution attachment [C27][C31]',
           'Tier 1 - original custody, simulated targets [C13][C31]',
           'Action: run',
           '{{NOW}} Taipei. P12_ND_29Q08 P12_ND_29Q_AUDIT08 1 control-supervise [C10][C31].',
           machine,
           'Original holder and dedicated wrapper retain the request, audit streams, index and final readback [C1][C2][C3][C4][C10][C35].',
           'Only the dedicated launcher creates the named new parent and side software before verification [C5][C31][C38]. All roles use read-only software after verification. The runtime inventory remains unmodified [C5][C30][C31].',
           'The current execution order binds the foreground and the independent read-only observer. The two channels and journal are distinct [C5][C11][C13][C14][C31].',
           'Historical custody and inventory remain fixed. Original access pages and installation receipts are preserved [C6][C7][C8][C9][C12][C21][C22][C23][C24][C25][C26].',
           'The current registration, original reference and landing evidence, authenticated holder and reviewer, independent debit and registry bind this attempt [C15][C16][C17][C18][C19][C20][C28][C29][C30][C32][C33][C34][C36].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper with shared log forbidden [C1][C6][C31].',
           'SUPERSEDED-OK ACCESS_Q.md Original custody receipt retained alongside the supplemental inventory [C21][C22][C23][C24].',
           mark+'access',*rows,mark,mark+'claims',*claims,mark]
    witness=top/'role_binding.guard'
    raw=json.dumps(f['trust'],ensure_ascii=True,separators=(',',':')).encode('ascii')
    roles=list(j.role_rows30(f['trust'],f['observer']))
    need(len(roles)==5 and all('ndq3-'+h(raw)+'.' in line for line in roles))
    # Preserve and compare the original role witness.
    need(get(witness)==raw)
    claims.append('C37 | sha | '+rel(witness)+' | '+h(raw))
    claims.append('C38 | plan | ND30I.P1-P6')
    for i,line in enumerate(lines):
        if ' # ' in line:lines[i]+=' [C38]'
        if line in roles:lines[i]+=' # Original channel identity [C37][C11]'
    need(all(sum(st.canonical(s)==role for s in lines)==1 for role in roles))
    ac=lines.index(mark+'access')+1
    cut=lines.index(mark,ac)
    need(list(map(st.canonical,lines[ac:cut]))==list(map(st.canonical,rows)))
    lines[cut:cut]=[m+' | pc | '+rel(witness) for m in ('WRITE','READ','CHECK')]
    lines[-1:-1]=claims[-2:]
    need(p.cited_fields(lines,'ND08_PRIVATE',p.PRIVATE_REFS)==['ND08_PRIVATE']+digests)
    prev=get(top/'ACCESS_ISSUE.md.reject1').decode('utf8')
    old=prev.splitlines(keepends=True)
    old[3]=re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',old[3])
    need(h(''.join(old).encode())==get(top/'draftF.pin.reject1').decode('ascii'))
    need(old[6].count('before verification. All roles')==1)
    old[6]=old[6].replace('before verification. All roles','before verification [C5][C31][C38]. All roles')
    need(''.join(old)=='\n'.join(lines)+'\n')
    print('prior draft and isolated line 7 citation delta verified')
    if phase=='draft':
        e.save(doc,('\n'.join(lines)+'\n').encode())
        e.save(top/'draftF.pin',h(get(doc)).encode())
    else:
        b=get(doc)
        p.pair(b,get(receipt))
        actual=b.decode('utf8').splitlines()
        need(re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',actual[3])==lines[3])
        lines[3]=actual[3]
        need(actual==lines and p.cited_fields(actual,'ND08_PRIVATE',p.PRIVATE_REFS)==['ND08_PRIVATE']+digests)
    print(phase,'private links observed 6 expected 6, claims observed 38 expected 38, authenticated command match PASS')
if __name__=='__main__':
    try:main()
    except BaseException as ex:
        print('STOP',type(ex).__name__,[(t.name,t.lineno) for t in traceback.extract_tb(ex.__traceback__)])
        sys.exit(1)
