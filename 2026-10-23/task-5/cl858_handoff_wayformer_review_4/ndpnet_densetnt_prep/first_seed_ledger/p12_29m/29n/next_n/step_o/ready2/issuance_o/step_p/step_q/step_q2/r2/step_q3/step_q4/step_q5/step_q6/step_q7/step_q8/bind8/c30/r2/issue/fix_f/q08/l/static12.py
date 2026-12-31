"""Held administrative draft only. No executable request, grant, debit or signature."""
from pathlib import Path,PurePosixPath
from hashlib import sha256
import sys,json,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'v12'
D=W.parent
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def need(b):
    if not b:raise ValueError('static')
def h(b):return sha256(b).hexdigest()
def rel(p):return 'T5\\'+str(p.relative_to(T))
def kept(p,pin=None):
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b=p.read_bytes()
    need(pin is None or h(b)==pin)
    return b
def table(s,label):
    mark=chr(96)*3
    a,b=s.split(mark+label+'\n')
    return b.split('\n'+mark,1)[0].splitlines()
def canonical(s):return s.split(' # ',1)[0].strip()
def check(rows,protected,channels,observer):
    values=set(map(canonical,rows))
    protected=set(protected)|{observer}
    for path in protected:
        need('READ | 241 | '+path in values and 'NOWRITE | 241 | '+path in values)
        need('WRITE | 241 | '+path not in values)
    need(not protected.intersection(channels) and len(set(channels))==15)
    for path in channels:need('WRITE | 241 | '+path in values)
    for path in channels[:-1]:need('READ | 241 | '+path in values)
def main():
    if sys.argv[1]=='test':
        rows=[m+' | 241 | '+p for p in ('/source','/parent') for m in ('READ','NOWRITE')]
        rows+=['WRITE | 241 | '+p for p in ('/a','/b','/j')]+['READ | 241 | '+p for p in ('/a','/b')]
        check(rows,['/source'],['/a','/b','/j'],'/parent')
        try:check(rows+['WRITE | 241 | /parent'],['/source'],['/a','/b','/j'],'/parent')
        except ValueError:print('readonly accepted and observer write refused')
        else:raise AssertionError
        return
    need(sys.argv[1]=='stage')
    top=Path(json.load(sys.stdin))
    draft=top/'ACCESS_ISSUE.static'
    need(not any((top/n).exists() for n in ('ACCESS_ISSUE.static','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','request.sh')))
    c=A/'ND_AUTHORITY_30C.md'
    order=kept(c,'380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d')
    pins={k:(T/path[3:],pin) for k,_,path,pin in (r.split(' | ') for r in table(order.decode('utf-8-sig'),'claims') if r.startswith('C'))}
    def item(key):return kept(*pins[key])
    c=A/'ND_AUTHORITY_31A.md'
    cr=A/'CLAIMS_ND_AUTHORITY_31A.txt'
    order=kept(c,'13e20a6cb1381a961e885d07c2d33b9fea2d9b8d303d14f262955aae8336ace6')
    reg=A/'records/P12_ND_29Q12_31A_register.json'
    pins['C8166']=reg,'6f8a42775ca0f086bdb3d863c81f71940fb3d41f4e402bf5ef4e47d63fa04555'
    public=kept(F/'manifest.txt','c3d5082f684b8e6bb4cc2ef6e5eb9e5128fc00920045be81ab690400c5262a49').decode()
    labels=[r.split() for r in public.splitlines()]
    need([r[0] for r in labels]==['dispatch12.ps1','pack12.py','foreground12.py','image12.json','join12.py'])
    for n,(file,pin) in zip((8236,8235,8237,8238,8234),labels):
        pins['C'+str(n)]=F/file,pin
    p=types.ModuleType('static')
    p.__file__=str(F/'pack12.py')
    exec(compile(item('C8235'),p.__file__,'exec',dont_inherit=True),vars(p))
    p.pair(order,kept(cr,'51414acd14b86c7fbaa97d418fe94c708e1e7c2b1fe783edecb53ac7ecd79f6d'))
    j=p.bridge()
    j.bind12(*pins['C8166'],12873)
    inv=j.inventory()
    previous={}
    for k in ('ACCESS_Q','ACCESS_Q8'):
        doc,ack=top/(k+'.md'),top/('CLAIMS_'+k+'.txt')
        p.pair(kept(doc),kept(ack))
        previous[k]=kept(doc).decode('utf8')
    base=previous['ACCESS_Q8']
    oldrows=table(base,'access')
    oldclaims=table(base,'claims')
    need(len(oldrows)==238 and len(oldclaims)==12)
    review=kept(top/'review_31a.stage')
    a=j.decode(p.parse(kept(top/'keeper_31a.stage')))
    need(a['approval']==h(review) and a['order']==h(order) and a['program']==p.JOIN)
    holder,desk,rev=a['holder'],a['desk'],a['review']
    v=holder['listed']
    trust=rev['trust']
    observer=desk['observer']
    need(trust[1]==h(desk['grant_bytes']) and trust[2]==holder['epoch']==v['epoch']=='P12_ND_29Q12_E31A')
    need(v['observer']==observer==str(PurePosixPath(j.module(inv,'side').SIDE.as_posix())/'service_q3.py'))
    need(set(desk)=={'grant_bytes','paths','quote','observer'} and j.compare30(desk['quote']))
    pins['C8160']=T/inv['issue'][0],inv['issue'][1]
    names=[v['reference'],v['landing'],*(q['path'] for q in v['files'].values())]
    need(len(set(names))==11)
    access=list(j.access30())
    need({s.split(' | ')[2] for s in access}==set(names))
    channels=j.module(inv,'S').locations(trust)
    changes={'C5':'C8237','C3':'C8236','C4':'C8235','C8':'C8238','C11':'C8234'}
    claims=[]
    swapped={}
    prior=str(Path(oldclaims[0].split(' | ')[2]).parent)
    need(prior!=rel(top) and oldclaims[0].split(' | ')[2]==prior+chr(92)+'ssh_log.py')
    def current(row):
        return row.replace(prior,rel(top)).replace('P12_ND_29Q06','P12_ND_29Q12')
    for line in oldclaims:
        line=current(line)
        k,mode,path,pin=line.split(' | ')
        if k=='C10':
            need(path==rel(top/'scope.txt'))
            data=kept(top/'scope.txt')
            need(data=='|'.join(('NDPNet','control-supervise',p.PREFIX[1],p.PREFIX[2],'1')).encode())
            pin=h(data)
        if k in changes:
            new,expected=pins[changes[k]]
            kept(new,expected)
            swapped[path]=rel(new)
            path,pin=rel(new),expected
        else:kept(T/path[3:],pin)
        claims.append(' | '.join([k,mode,path,pin]))
    prev=json.loads(kept(D/'ordinary8.json','f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1'))
    swapped[rel(T/prev['issue'][0])]=rel(T/inv['issue'][0])
    rows={}
    def add(s):
        rows.setdefault(canonical(s),s)
    stale={rel(top/n) for n in ('ACCESS_Q8.md','ACCESS_Q8.md.nowfill','CLAIMS_ACCESS_Q8.txt','gate8.txt','draft8.pin')}
    origin='/home/thsxw/P12_ND_29O01/t5'
    dest=str(PurePosixPath(j.VIEW).parent/'t5')
    need(dest!=origin)
    for s in oldrows:
        s=current(s)
        if canonical(s).split(' | ')[2].startswith(origin+'/'):continue
        m,host,path=canonical(s).split(' | ')
        if m=='WRITE' and path in stale:continue
        if path in swapped:s=' | '.join([m,host,swapped[path]])
        add(s)
    bill=j.source(inv,'bill')
    oldfile,oldpin=p.parse(kept(F/'image12.json',p.MAP))['old_bill']
    prior_soft={r.split(chr(9))[2] for r in kept(T/oldfile,oldpin).decode('ascii').splitlines() if r.startswith('software'+chr(9))}
    current_soft={r.split(chr(9))[2] for r in bill.decode('ascii').splitlines() if r.startswith('software'+chr(9))}
    need(len(prior_soft)==55 and len(current_soft)==60 and prior_soft<current_soft)
    folders=set()
    for record in bill.decode('ascii').splitlines():
        lane,_,name,_=record.split(chr(9))
        need(lane in ('software','private'))
        if lane=='software' and name in prior_soft:add('READ | 241 | '+origin+'/'+name)
        for mode in ('READ','WRITE'):add(mode+' | 241 | '+dest+'/'+name)
        for part in PurePosixPath(name).parents:folders.add(part)
    need(len(folders)==57)
    for part in sorted(folders):
        add('READ | 241 | '+str(PurePosixPath(origin)/part))
        for mode in ('READ','WRITE'):add(mode+' | 241 | '+str(PurePosixPath(dest)/part))
    add('NOWRITE | 241 | '+origin+' # Preserve the installed software tree [C5][C13]')
    for line in access+list(j.role_rows30(trust,observer)):add(line)
    add('NOWRITE | 241 | '+observer+' # Original read-only parent identity [C13][C11]')
    for n in names:
        for parent in PurePosixPath(n).parents:add('READ | 241 | '+str(parent))
    for n in ('ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_31a.stage','keeper_31a.stage','ACCESS_ISSUE.static'):
        add('READ | pc | '+rel(top/n))
    for n in ('holder.json','desk.json','review.json','registry.json','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','ACCESS_ISSUE.md.nowfill'):
        add('WRITE | pc | '+rel(top/n))
    for i,source in enumerate((c,cr,pins['C8166'][0],pins['C8160'][0],T/'cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh',
                                      (T/inv['landing'][0]).with_name('ARRIVAL.tsv'),top/'review_31a.stage',top/'keeper_31a.stage'),13):
        claims.append('C%d | sha | %s | %s'%(i,rel(source),h(kept(source))))
        add('CHECK | pc | '+rel(source))
        add('READ | pc | '+rel(source))
    # Static runtime rows only. Explicit separate installation inventory for the issuing authority.
    group1,group2=j.proposed12(inv)
    work=PurePosixPath(j.VIEW).parent
    side=work/'side_q4'
    support=work/'support_q3'
    create=[side,support,support/'parent']+[side/k for k in group1]+[support/k for k in group2]
    need(len(set(create))==len(create)==15 and observer==str(side/'service_q3.py'))
    need(not set(map(str,create)) & set(names+list(channels)))
    for path in create:
        need(work in path.parents and '..' not in path.parts)
        add('READ | 241 | '+str(path))
    for path in (F/'local12.json',F/'ordinary12.json',F/'manifest.txt',F/'side/worker_q3.py',F/'side/deploy_q2.py',
                 T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/CONFIRM_31A.md',T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/l10/CLAIMS_CONFIRM_31A.txt',T/inv['A'][0],T/inv['keeper'][0],T/inv['bridge'][0]):
        add('READ | pc | '+rel(path))
    for n,pin in p.parse(kept(F/'image12.json',p.MAP)).values():
        kept(T/n,pin)
        add('READ | pc | '+rel(T/n))
    for path in (top/'projection_31a.stage',A/'ND_RUN_31A.md',A/'CLAIMS_ND_RUN_31A.txt',T/'cl131_post_seed2_tools/phase_b/ssh_log.py'):
        add('READ | pc | '+rel(path))
    check(rows,names,channels,observer)
    need(not any(prior in r or 'P12_ND_29Q06' in r or r.startswith('WRITE | 241 | '+origin) for r in rows))
    need(sum(r.startswith('WRITE | 241 | '+dest) for r in rows)==122)
    need(not any(r.startswith('READ | 241 | '+origin+'/'+line.split(chr(9))[2]) for r in rows for line in bill.decode().splitlines() if line.startswith('private'+chr(9))))
    need(all(not any(old in r for old in swapped) for r in rows))
    mark=chr(96)*3
    lines=['# NDPNet original custody. Static access part only [C13][C14]',
           'Tier 1 - dedicated administrative execution boundary [C6][C13]',
           'Action: none',
           'Historical custody remains fixed. The current inventory is separately bound [C1][C2][C6][C7][C8][C9][C10][C12].',
           'The dedicated entry uses the approved holder, parent, binder and registered input locations [C3][C4][C5][C11][C17][C18].',
           'The parent software is read only. The fourteen channels and journal are separate from all inputs [C11][C13][C14].',
           'The confirmed stages stay under the same custody. The reservation is not a debit [C15][C16][C19][C20].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper. Shared audit forbidden [C1][C6].',
           'Proposed exclusive installation before read-only use requires the final order [C5][C13].',
           mark+'pending_install',*[str(path) for path in create],mark,
           mark+'access',*rows.values(),mark,mark+'claims',*claims,mark]
    out=('\n'.join(lines)+'\n').encode()
    need(b'ND12_PRIVATE' not in out and len(claims)==20)
    with draft.open('xb') as f:need(f.write(out)==len(out))
    need(kept(draft)==out)
    print('static readback PASS, independent observer readonly, no operational row')
if __name__=='__main__':
    try:main()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
