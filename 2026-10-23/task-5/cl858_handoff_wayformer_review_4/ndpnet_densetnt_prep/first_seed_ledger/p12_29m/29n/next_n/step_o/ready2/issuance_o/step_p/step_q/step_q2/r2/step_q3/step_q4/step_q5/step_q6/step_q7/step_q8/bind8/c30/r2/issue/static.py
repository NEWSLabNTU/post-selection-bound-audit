"""Held administrative draft only. No executable request, grant, debit or signature."""
from pathlib import Path,PurePosixPath
from hashlib import sha256
import sys,json,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[2]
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
    need(not protected.intersection(channels) and len(set(channels))==3)
    for path in channels:need('WRITE | 241 | '+path in values)
    for path in channels[:2]:need('READ | 241 | '+path in values)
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
    p=types.ModuleType('static')
    p.__file__=str(W/'pack_live.py')
    exec(compile(item('C8235'),p.__file__,'exec',dont_inherit=True),vars(p))
    cr=A/'CLAIMS_ND_AUTHORITY_30C.txt'
    p.pair(order,kept(cr,'6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa'))
    j=p.bridge()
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
    review=kept(top/'review_30c.stage')
    a=j.decode(p.parse(kept(top/'keeper_30c.stage')))
    need(a['approval']==h(review) and a['order']==h(order) and a['program']==p.JOIN)
    holder,desk,rev=a['holder'],a['desk'],a['review']
    v=holder['listed']
    trust=rev['trust']
    observer=desk['observer']
    need(trust[1]==h(desk['grant_bytes']) and trust[2]==holder['epoch']==v['epoch']=='P12_ND_29Q06_E30C')
    need(v['observer']==observer==str(PurePosixPath(j.module(inv,'side').SIDE.as_posix())/'service_q3.py'))
    need(set(desk)=={'grant_bytes','paths','quote','observer'} and j.compare30(desk['quote']))
    names=[v['reference'],v['landing'],*(q['path'] for q in v['files'].values())]
    need(len(set(names))==11)
    access=list(j.access30())
    need({s.split(' | ')[2] for s in access}==set(names))
    channels=j.module(inv,'S').locations(trust)
    changes={'C3':'C8236','C4':'C8235','C8':'C8238','C11':'C8234'}
    claims=[]
    swapped={}
    for line in oldclaims:
        k,mode,path,pin=line.split(' | ')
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
    for s in oldrows:
        m,host,path=canonical(s).split(' | ')
        if m=='WRITE' and path in stale:continue
        if path in swapped:s=' | '.join([m,host,swapped[path]])
        add(s)
    for line in access+list(j.role_rows30(trust,observer)):add(line)
    add('NOWRITE | 241 | '+observer+' # Original read-only parent identity [C13][C11]')
    for n in names:
        for parent in PurePosixPath(n).parents:add('READ | 241 | '+str(parent))
    for n in ('ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt','review_30c.stage','keeper_30c.stage','ACCESS_ISSUE.static'):
        add('READ | pc | '+rel(top/n))
    for n in ('holder.json','desk.json','review.json','registry.json','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','ACCESS_ISSUE.md.nowfill'):
        add('WRITE | pc | '+rel(top/n))
    for i,source in enumerate((c,cr,pins['C8166'][0],pins['C8160'][0],T/'cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh',
                                      (T/inv['landing'][0]).with_name('ARRIVAL.tsv'),top/'review_30c.stage',top/'keeper_30c.stage'),13):
        claims.append('C%d | sha | %s | %s'%(i,rel(source),h(kept(source))))
        add('CHECK | pc | '+rel(source))
        add('READ | pc | '+rel(source))
    check(rows,names,channels,observer)
    need(all(not any(old in r for old in swapped) for r in rows))
    mark=chr(96)*3
    lines=['# NDPNet original custody. Static access part only [C13][C14]',
           'Tier 1 - dedicated administrative execution boundary [C6][C13]',
           'Action: none',
           'Historical custody remains fixed. The current inventory is separately bound [C1][C2][C6][C7][C8][C9][C10][C12].',
           'The dedicated entry uses the approved holder, parent, binder and registered input locations [C3][C4][C5][C11][C17][C18].',
           'The parent software is read only. The two channels and journal are separate from all inputs [C11][C13][C14].',
           'The confirmed stages stay under the same custody. The reservation is not a debit [C15][C16][C19][C20].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper. Shared audit forbidden [C1][C6].',
           mark+'access',*rows.values(),mark,mark+'claims',*claims,mark]
    out=('\n'.join(lines)+'\n').encode()
    need(b'ND06_PRIVATE' not in out and len(claims)==20)
    with draft.open('xb') as f:need(f.write(out)==len(out))
    need(kept(draft)==out)
    print('static readback PASS, independent observer readonly, no operational row')
if __name__=='__main__':
    try:main()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
