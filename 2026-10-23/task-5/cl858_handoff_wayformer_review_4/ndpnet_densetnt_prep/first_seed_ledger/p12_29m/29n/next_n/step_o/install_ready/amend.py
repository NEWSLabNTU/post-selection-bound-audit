"""Evidence and adjacent-name correction under the existing holder. Never print private paths."""
import sys,json,difflib,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
old_dispatch='f6a3d5aef511e93700cbd474faf366b5e5c9b7c18519579e899ebfcaaaf8fb6a'
new_dispatch='cf38d2f25eca9c75a3271cf97a419c1714d9ba2e632f411c4a96e01a054d24c0'
old_auth='4721322059968da857da33aa989940f9ef45cb58da6da494169b1bfde76e7c8d'
new_auth='a5737f22ad01a88b5e7027003198f306ee52b7ff9d65f7c705bc92263ee79f09'
def h(b):return hashlib.sha256(b).hexdigest()
def need(x,k):
    if not x:raise ValueError(k)
def names(text):
    for a,b in [('ACCESS_ND.','ACCESS_ND_R2.'),('issuer_order.py','issuer_r2.py'),
                ('dispatch_live.ps1','dispatch_r2.ps1'),(old_dispatch,new_dispatch),(old_auth,new_auth)]:
        text=text.replace(a,b)
    return text
def compare():
    changes=[]
    for x,y,s,t in [('issuer_order.py','issuer_r2.py',old_auth,new_auth),('dispatch_live.ps1','dispatch_r2.ps1',old_dispatch,new_dispatch)]:
        a=(D/x).read_bytes()
        b=(D/y).read_bytes()
        need(h(a)==s and h(b)==t and names(a.decode()).encode()==b,'code')
        changes.extend(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),x,y))
    with (D/'records/software.diff').open('xb') as out:out.write(''.join(changes).encode())
    import issuer_r2 as r
    def piece(pin):
        body=('Action: run\nNDP_INSTALL_ONCE | ND29O-SW01 | ND29O-local | 1 | 241 | 180 | 10 | 20 | '+r.REQUEST+' | '+pin).encode()
        receipt=('commit_gate v6 on artificial\ndraft sha256 after fill: '+h(body)+'\nRESULT: PASS').encode()
        return r.binder(body,receipt,h(body),h(receipt),new_dispatch,15)
    need(piece(new_dispatch)==20,'new')
    try:piece(old_dispatch)
    except ValueError as exc:need(str(exc)=='scope','refusal')
    else:raise ValueError('old')
    print('two exact name/pin transformations observed=2 expected=2')
    print('new binding observed=20 expected=20 old binding observed=scope expected=scope')
    print('RESULT: PASS')
def correct(top):
    original=(top/'ACCESS_ND.md').read_bytes()
    old=(top/'CLAIMS_ACCESS_ND.txt').read_text(encoding='utf8').splitlines()
    need(old[-1]=='RESULT: REFUSE' and old[1]=='draft sha256 after fill: '+h(original),'first')
    ids=[int(m[1]) for s in old if (m:=re.match('line ([0-9]+): expectation without claim tag',s))]
    need(ids==[6,31,33,55],'reason')
    lines=original.decode('utf8').splitlines(keepends=True)
    out=[names(s) for s in lines]
    for n in (31,33,55):
        out[n-1]=out[n-1].rstrip('\n')+(' [C1][C12]' if n<55 else ' [C4][C5][C11]')+'\n'
    s=out[5]
    for token,tag in [('exit and index.',' [C1][C4][C7]'),('private worker modules.',' [C2][C8][C9][C10]'),('CPU settings.',' [C2]')]:
        need(s.count(token)==1,'sentence')
        s=s.replace(token,token[:-1]+tag+'.')
    out[5]=s
    # Preserve the original Taipei timestamp as history. The new gate fills a separate revision timestamp.
    out[3]='Revision {{NOW}} Taipei [C11][C12]. '+out[3]
    need(all('ACCESS_ND.' not in s and 'dispatch_live.ps1' not in s and 'issuer_order.py' not in s for s in out),'names')
    need(sum(s.startswith('C') and ' | exec | ' in s for s in out)==7,'roles')
    need(sum(' | pc | ' in s or ' | 241 | ' in s for s in out)==45,'access')
    patch=''.join(difflib.unified_diff(lines,out,'original','revision'))
    b=''.join(out).encode('utf8')
    for name,raw in [('private-r2.diff',patch.encode()),('ACCESS_ND_R2.md',b),('r2.pin',h(b).encode())]:
        with (top/name).open('xb') as f:f.write(raw)
if __name__=='__main__':
    if sys.argv[1:]==['compare']:
        sys.path.insert(0,str(D))
        compare()
    else:
        try:correct(Path(json.load(sys.stdin)[0]).parent)
        except BaseException:sys.exit(1)
