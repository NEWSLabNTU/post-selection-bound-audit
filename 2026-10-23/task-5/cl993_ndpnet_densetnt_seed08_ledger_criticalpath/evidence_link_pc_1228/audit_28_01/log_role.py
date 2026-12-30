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
name='DENSE_LOG_ROLE_20261228'
claims=folder/('CLAIMS_'+name+'.txt')
ck('adjacent receipt exists',claims.is_file(),True)
receipt=pinned(claims,'1d044fe12fdc283a73bd0460427fe01ff159c3f19201df65bea8379af248a4d0').decode('utf-8-sig').splitlines()
ck('receipt verdict',receipt[-1],'RESULT: PASS')
H='c511426d8b3f966fdf8ce96dfec90fd86a635e88895a8aae4cbee31f91c7763a'
ck('receipt target',receipt[1],'draft sha256 after fill: '+H)
doc=pinned(folder/(name+'.md'),H).decode('utf-8-sig')
lines=doc.splitlines()
pins=[x.split(' | ') for x in lines if re.match(r'C\d+ \| sha \| ',x)]
ck('total distinct', (len(pins),len(set(r[0] for r in pins))), (10,10))
ck('coverage',receipt[2],'claims: 10 (deferred to executor: 0)')
for cid,_,name,h in pins:
    ck(cid+' recorded',sum(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in receipt),1)
    if cid in ('C3266','C3267'): continue  # Dispatch receipt only for other operator's transport logs.
    p=T/Path(name).relative_to('T5')
    ck(cid+' actual',sha(p.read_bytes()),h)
print('Scope confirmed. One historical line only. Ten receipt entries and eight own/shared sources. No communications log opened.')

import difflib
old='DENSE_LINKS_1228_r3.md'
new='DENSE_LINKS_1228_r4.md'
orig=(work/old).read_bytes()
risk=(work/'records'/'gate28_r3.log').read_text(encoding='utf8').splitlines()
ck('previous refusal',risk[2],'REFUSE C4413 gate28.log has newer siblings: gate28_r2.log')
cited=[x for x in orig.decode().splitlines() if x.startswith('C4413 | sha | ')]
ck('one original log citation',len(cited),1)
ck('original history binding',cited[0].split(' | ')[-1],sha((work/'records'/'gate28.log').read_bytes()))
anchor=b'\n\n```claims\n'
ck('single insertion point',orig.count(anchor),1)
extra='SUPERSEDED-OK gate28.log 首次拒绝日志仅作历史定位 [C4413]。'.encode('utf8')
body=orig.replace(anchor,b'\n'+extra+anchor)
ck('unchanged bytes after removing just the new line',body.replace(b'\n'+extra,b'')==orig,True)
ck('same claims',body.split(anchor)[1]==orig.split(anchor)[1],True)
delta=''.join(difflib.unified_diff(orig.decode().splitlines(True),body.decode().splitlines(True),fromfile=old,tofile=new))
ck('one addition',[s for s in delta.splitlines() if s[:1] in ['+','-'] and not s.startswith(('+++','---'))],['+'+extra.decode()])
with (work/'records'/'log_role_only.diff').open('xb') as fd:fd.write(delta.encode())
with (work/new).open('xb') as fd:fd.write(body)
print('diff',sha(delta.encode()))
print('r4',sha(body))
