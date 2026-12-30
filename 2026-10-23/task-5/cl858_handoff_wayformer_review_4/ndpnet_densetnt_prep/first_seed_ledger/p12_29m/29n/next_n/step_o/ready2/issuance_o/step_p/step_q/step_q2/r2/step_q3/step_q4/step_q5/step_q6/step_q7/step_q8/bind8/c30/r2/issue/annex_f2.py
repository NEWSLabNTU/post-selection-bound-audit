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
    prep=load('pre_f.py','33740876ce67259ace542e7679031874a0b8a6091c45d4fcea0ab455e0ec99fe')
    st=load('static.py','09d8bd3b370a25db4921b07f37df1808c52b85de853f3144062fed7891863d2f')
    e=load('join_e.py','5e5577678f10f41cc8ff912760b94620f79e521dfeee1a5d9b6da12f473ba964')
    p,md,ack,pins=prep.pre()
    top=Path(json.load(sys.stdin))
    get,rel=st.kept,st.rel
    doc=top/'ACCESS_ISSUE.md'
    receipt=top/'CLAIMS_ACCESS_ISSUE.txt'
    exact=top/'command.guard'
    getp=lambda k:get(*pins[k])
    need(not (top/'request.sh').exists() and not (top/'P12_ND_29Q06.consumed').exists())
    for tag in ('ACCESS_Q','ACCESS_Q8'):
        p.pair(get(top/(tag+'.md')),get(top/('CLAIMS_'+tag+'.txt')))
    j=p.bridge()
    inv=j.inventory()
    q=j.module(inv,'issue')
    t=j.decode(json.loads(getp('C8431')))
    d=j.decode(json.loads(getp('C8430')))
    e.pair_input(q,t,d)
    registered=j.compare30(t['quote'])
    j.fresh(registered,time.time_ns())
    a=j.decode(p.parse(get(top/'review_30c.stage')))
    s=j.decode(p.parse(get(top/'keeper_30c.stage')))
    need(s['approval']==h(get(top/'review_30c.stage')) and s['order']==a['order']==h(getp('C8254')))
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
    cmd=p.render(blobs,mapped,proof,registered)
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
    need(claims[14].endswith(' | '+pins['C8166'][1]))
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
    for path in (exact,top/'gateF.txt',top/'draftF.pin'):
        for m in ('READ','WRITE'):add(m+' | pc | '+rel(path))
    if phase=='draft':
        need(not any(v.exists() for v in (doc,receipt,top/'draftF.pin')))
    need(get(exact)==cmd)
    more=[top/n for n in ('ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt',
          'mapped_29q06.json','two_original_29q06.json')]+[prep.R,pins['C8431'][0],pins['C8430'][0],top/'ACCESS_ISSUE.static']
    for i,path in enumerate(more+paths,21):
        claims.append('C%d | sha | %s | %s'%(i,rel(path),h(get(path))))
        for m in ('READ','CHECK'):add(m+' | pc | '+rel(path))
    need(len(claims)==36)
    digests=[h(get(x)) for x in paths]
    machine='ND06_PRIVATE | '+' | '.join(digests)+' [C31][C32][C33][C34][C35][C36]'
    mark=chr(96)*3
    lines=['# NDPNet private execution attachment [C27][C31]',
           'Tier 1 - original custody, simulated targets [C13][C31]',
           'Action: run',
           '{{NOW}} Taipei. P12_ND_29Q06 P12_ND_29Q_AUDIT06 1 control-supervise [C10][C31].',
           machine,
           'Original holder and dedicated wrapper retain the request, audit streams, index and final readback [C1][C2][C3][C4][C10][C35].',
           'The original execution order binds the foreground and the independent read-only observer. The two channels and journal are distinct [C5][C11][C13][C14][C31].',
           'Historical custody and inventory remain fixed. Original access pages and installation receipts are preserved [C6][C7][C8][C9][C12][C21][C22][C23][C24][C25][C26].',
           'The current registration, original reference and landing evidence, authenticated holder and reviewer, independent debit and registry bind this attempt [C15][C16][C17][C18][C19][C20][C28][C29][C30][C32][C33][C34][C36].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper with shared log forbidden [C1][C6][C31].',
           'SUPERSEDED-OK ACCESS_Q.md Original custody receipt retained alongside the supplemental inventory [C21][C22][C23][C24].',
           mark+'access',*rows,mark,mark+'claims',*claims,mark]
    # The original exact command copy must be reused. Verify a replay of the original page
    # before adding evidence to comments only. Keep every pre-existing access field intact.
    prior=get(top/'ACCESS_ISSUE.md.reject1')
    prior_ack=get(top/'CLAIMS_ACCESS_ISSUE.txt.reject1').decode('utf-8-sig').splitlines()
    need(prior_ack[1]=='draft sha256 after fill: '+h(prior) and prior_ack[-1]=='RESULT: REFUSE')
    old=prior.decode().splitlines()
    old[3]=re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',old[3])
    need(lines==old and h(('\n'.join(old)+'\n').encode())==get(top/'draftF.pin.reject1').decode().strip())
    witness=top/'role_binding.guard'
    raw=json.dumps(f['trust'],ensure_ascii=True,separators=(',',':')).encode('ascii')
    roles=list(j.role_rows30(f['trust'],f['observer']))
    need(len(roles)==5 and all('ndq3-'+h(raw)+'.' in line for line in roles))
    if phase=='draft':e.save(witness,raw)
    need(get(witness)==raw)
    claims.append('C37 | sha | '+rel(witness)+' | '+h(raw))
    claims.append('C38 | plan | ND30F.P1-P6')
    for n in (14,16,70,72,293,294):
        need(' # ' in lines[n-1])
        lines[n-1]+=' [C38]'
    for n,role in zip(range(247,252),roles):
        need(st.canonical(lines[n-1])==role)
        lines[n-1]+=' # Original channel identity [C37][C11]'
    ac=lines.index(mark+'access')+1
    cut=lines.index(mark,ac)
    need(list(map(st.canonical,lines[ac:cut]))==list(map(st.canonical,rows)))
    lines[cut:cut]=[m+' | pc | '+rel(witness) for m in ('WRITE','READ','CHECK')]
    lines[-1:-1]=claims[-2:]
    need(p.cited_fields(lines,'ND06_PRIVATE',p.PRIVATE_REFS)==['ND06_PRIVATE']+digests)
    if phase=='draft':
        e.save(doc,('\n'.join(lines)+'\n').encode())
        e.save(top/'draftF.pin',h(get(doc)).encode())
    else:
        b=get(doc)
        p.pair(b,get(receipt))
        actual=b.decode('utf8').splitlines()
        need(re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',actual[3])==lines[3])
        lines[3]=actual[3]
        need(actual==lines and p.cited_fields(actual,'ND06_PRIVATE',p.PRIVATE_REFS)==['ND06_PRIVATE']+digests)
    print(phase,'private links observed 6 expected 6, claims observed 38 expected 38, authenticated command match PASS')
if __name__=='__main__':
    try:main()
    except BaseException as ex:
        print('STOP',type(ex).__name__,[(t.name,t.lineno) for t in traceback.extract_tb(ex.__traceback__)])
        sys.exit(1)
