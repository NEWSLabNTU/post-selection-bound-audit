from c16 import *
import ast,re
def pin(f,d):
    assert h(f)==d
    print(f.name,h(f),'match')
def doc(f,d):
    pin(f,d)
    r=t(f.with_name('CLAIMS_'+f.stem+'.txt'))
    assert 'flags: 0' in r and 'RESULT: PASS' in r and d in r
    print('adjacent pass',f.name)
doc(a16/'STATUS_CL1316.md','17cc5e36d2d48e8c18c384d038f5e086b0d30f8d845eafe326480836c413aaf8')
doc(d16/'CAPACITY_CL1316_DENSE_r2.md','0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77')
pin(board,'d993cbc28fa528cf4b54af3e79a0d33f60637f9a2b4ab46fc3a228c5b793c166')
r=t(board.with_name('CLAIMS_MAINLINE_BOARD_20261215_2.txt'))
assert 'RESULT: PASS' in r and h(board) in r
assert all(t(board).splitlines()[i-1]==t(board.with_name('MAINLINE_BOARD_20261215_r2.md')).splitlines()[i-1] for i in (6,31,51,52,55))
pin(w16/'CHAIN.json','4c6904838cb8df268b10d0524a2ce9399be60cc0a3c325c703e36cdba6ccf862')
c=j(w16/'CHAIN.json')
assert c['release']==c['authorized']==False
for k,v in c['files'].items():pin(w16/k,v)
layout=P/'wf/LAYOUT.tsv'
review=t(B/'rv16b.txt')
assert h(layout) in review and h(w16/'bootstrap.py') in review
for row in t(layout).splitlines():
    d,n,f=row.split('\t')
    assert h(T/f)==d
    if f.startswith('cl1316_'):assert d in review+t(B/'rv16.txt')
print('WF layout & actual operator delta reviewed. No administrative originals opened, no activation.')
pin(dd/'cl1315_dense/DELTA15.txt','d29fe48d9aef551a43a6b9c6bff2fe318c5881c1f20af91cc687458c624b845d')
for i in (7,11,12,13,14,21,22):
    _,_,k,v=t(dd/'cl1315_dense/DELTA15.txt').splitlines()[i-1].split(' | ')
    pin(T/k[3:],v)
f=P/'dense/link16.py'
z=ast.parse(t(f),feature_version=(3,10))
ns={x.targets[0].id:x.value.value for x in z.body if isinstance(x,ast.Assign)}
main=dr/'review/main_candidate_CL1309.py'
paper=k31/'paper1309.py'
ref=rk/'cl1084_g/candidate/reader_r2.py'
for k,g in [('MERGED',main),('PAPER',paper),('CALL',wf('same_pass'))]:pin(g,ns[k])
pin(ref,'1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd')
assert 'class PaperSummary' in t(paper) and 'def k31(' in t(wf('same_pass'))
assert 'def training(table,name,seed,ck)' in t(ref) and 'dense.bound_table' in t(main)
assert 'ensure_ascii=False, sort_keys=True, allow_nan=False' in t(ref)
assert 'ensure_ascii=False,sort_keys=True,allow_nan=False' in t(dr/'bridge/reader.py')
print('CL1316 local candidate only. Original private channel, independent review, decisions, deployment and runtime remain unverified.')
