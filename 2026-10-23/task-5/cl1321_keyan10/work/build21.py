from c21 import *
import ast,difflib
root=P/'candidate'
root.mkdir()
def put(name,z):
 f=root/name
 f.parent.mkdir(parents=True,exist_ok=True)
 if name.endswith('.py'):ast.parse(z)
 with f.open('x',encoding='utf8',newline='\n') as out:out.write(z)
 return f
def change(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def diff(a,b,name):
 return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'base/'+name,'selected/'+name))
# Build a single table module using only the imports needed for the deployed role.
table=t(work/'tables21.py')
common=table[:table.index('def wf(')]
def part(a,b=None):
 return table[table.index('def '+a+'('):(table.index('def '+b+'(') if b else None)]
def compose(z):
 return common+z
gfile=put('common/gain20.py',t(q(11)))
assert h(gfile)==h(q(11))
arm=t(w20/'arm20.py')
updated=change(change(arm,'def aggregate(buffers):','def aggregate(buffers,d):\n    require(type(d) is dict and not d)'),'        pooled.append(points)','        d[seed]=points[2]\n        pooled.append(points)')
put('arm/arm20.py',updated)
put('arm/arm.diff',diff(arm,updated,'arm20.py'))
put('arm/tables21.py',compose(part('arm','q6')))
put('q6/tables21.py',compose(part('q6','mtr_f')))
base=t(w20/'Q6.diff')
# Exact replacement for the CL1320 main diff, never stack both.
qdiff=change(base,"+        import gain20","+        import gain20,tables21")
qdiff=change(qdiff,"+            head, gain20_mm=split20,", "+            head, gain20_mm=split20, gain21_tables=tables21.q6(reg,split20),")
qdiff=change(qdiff,"+LABEL_FILES = ('gain20.py',","+LABEL_FILES = ('gain20.py','tables21.py',")
put('q6/Q6_21.diff',qdiff)
for v in ('AC','OFF'):
 src=w20/('Q6_'+v+'.diff')
 assert h(put('q6/'+src.name,t(src)))==h(src)
# WF private in-memory projection appended after eight-row core receipt.
wft=compose(part('wf','t1')).replace('import gain20 as g','from . import gain20 as g').replace('from gain20 import','from .gain20 import')
wfmod=put('wf/tables21.py',wft)
old=t(q(19))
new=change(old,"        self._save('SUPPLEMENT_PRIVATE.json'", "        from . import tables21\n        side=tables21.wf(rows,gates,split20)\n        self._save('SUPPLEMENT_PRIVATE.json'")
new=change(new,'gain20_mm=split20))','gain20_mm=split20,gain21_tables=side))')
output=put('wf/output.py',new)
put('wf/call.diff',diff(old,new,'wf16/output.py'))
lines=[]
for l in t(w20/'WF_LAYOUT.tsv').splitlines():
 d,k,x=l.split('\t');assert h(T/x)==d
 if k=='wf16/output.py':d,x=h(output),output.relative_to(T).as_posix()
 lines.append('\t'.join((d,k,x)))
lines.append('\t'.join((h(wfmod),'wf16/tables21.py',wfmod.relative_to(T).as_posix())))
lay=put('wf/LAYOUT21.tsv','\n'.join(lines)+'\n')
oldmap=j(p20/'WF20_CANDIDATE.json')
code=oldmap['code'].copy()
for l in lines:
 d,k,x=l.split('\t')
 if k.startswith('wf16/'):code[k]=d
assert len(lines)==85 and len(code)==81
assert {k for k in code if code[k]!=oldmap['code'].get(k)}=={'wf16/tables21.py','wf16/output.py'}
canon=lambda v:(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
assert hashlib.sha256(canon(oldmap['code'])).hexdigest()==oldmap['plan_code']
v=dict(base=h(p20/'WF20_CANDIDATE.json'),original_code=oldmap['plan_code'],code=code,layout=h(lay),
 plan_code=hashlib.sha256(canon(code)).hexdigest(),authority=False,release=False,A=None,B=None,O_receipts=None,
 runtime_files=78,review_only=7,administrative_references=3)
put('wf/WF21.json',json.dumps(v,indent=2,sort_keys=True)+'\n')
# T1 alternative only. Rebind T1 candidate and reader manifest, never replace the E9 tree.
put('t1/tables21.py',compose(part('t1','arm')))
old=t(q(22))
new=change(old,'    # Dormant until signed activation.', '    need(cfg["scope"]=="T1","T1 adapter only")\n    # Dormant until signed activation.')
new=change(new,'    j["_private_decomp"]=private_decomp','    import tables21\n    receive.side21=tables21.t1(products,j,1e-9)\n    j["_private_decomp"]=private_decomp')
main=put('t1/main.py',new)
link=t(p18/'dense/link18.py')
l2=change(link,h(q(22)),h(main))
l2=change(l2,"        return recipient(cfg['scope'],pin,model,passed,rows)","        need(cfg['scope']=='T1')\n        return recipient(cfg['scope'],pin,model,passed,rows,sink.side21)")
l2=change(l2,"    # E9 and T1 use separate authenticated, non-reusable runtime and plans.","    need(cfg['scope']=='T1')  # separate T1 deployment only")
put('t1/link18.py',l2)
put('t1/call.diff',diff(old,new,'main.py')+diff(link,l2,'bridge/link18.py'))
put('future/tables21.py',compose(part('mtr_f')))
put('e9/budget21_r2.py',t(work/'budget21_r2.py'))
assert h(root/'e9/budget21_r2.py')==h(work/'budget21_r2.py')
files=sorted(f for f in root.rglob('*') if f.is_file())
mf=put('MANIFEST.sha256',''.join(h(x)+'  '+x.relative_to(root).as_posix()+'\n' for x in files))
print(len(files),h(mf),h(main),v['plan_code'])
