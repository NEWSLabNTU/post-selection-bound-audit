from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
folder=T/'cl_mainline_coord_resume_20261226/takeover'
name='DENSE_EIGHT_CITATIONS_ONLY_20261228'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'cc3d6e5aa913bba54423351b3db8cf738a5adb7f55536ffb734171754bfa198e').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='15f60e9c0b41bf2b52c4291535aa7eeaced3dacaed7238e903383623e49aeac5'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (10,10))
ck('coverage',receipt[2],'claims: 10 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('Scope confirmed. Eight punctuation positions only, no new tests or launch.')

import difflib
prev_doc='DENSE_LINKS_1228_r2.md'
new_doc='DENSE_LINKS_1228_r3.md'
orig=(work/prev_doc).read_bytes()
issues=(work/'CLAIMS_DENSE_LINKS_1228_r2.txt').read_text(encoding='utf8').splitlines()
ck('prior refusal',issues[-1],'RESULT: REFUSE')
ck('flags',[int(m.group(1)) for row in issues if (m:=re.match('line ([0-9]+): expectation without claim tag:',row))],list(range(48,56)))
v=orig.decode('utf8').splitlines(keepends=True)
out=v.copy()
for i,cid in zip(range(47,55),[4012,4013,4014,4015,4205,4206,4207,4208]):
    end='。 [C'+str(cid)+']'
    ck('existing exact tag '+str(i+1),v[i].startswith('SUPERSEDED-OK ') and v[i].rstrip().endswith(end),True)
    out[i]=v[i].replace(end,end[1:]+'。')
    ck('reverse '+str(i+1),out[i].replace(end[1:]+'。',end)==v[i],True)
ck('exact line changes',[i+1 for i,(x,y) in enumerate(zip(v,out)) if x!=y],list(range(48,56)))
b=''.join(out).encode('utf8')
ck('same byte count',len(b),len(orig))
ck('untouched claims',b.split(b'```claims')[1]==orig.split(b'```claims')[1],True)
delta=''.join(difflib.unified_diff(v,out,fromfile=prev_doc,tofile=new_doc)).encode('utf8')
with (work/'records'/'eight_only.diff').open('xb') as fd:fd.write(delta)
with (work/new_doc).open('xb') as fd:fd.write(b)
print('diff',sha(delta))
print('r3',sha(b))
