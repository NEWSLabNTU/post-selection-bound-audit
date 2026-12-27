from c24 import *
p=P/'dense'
def verify(f):
 out={}
 for row in t(f).splitlines():
  v,n=row.split('  ',1)
  loc=T/n if f.name=='K6_r3.sha256' else f.parent/f.stem/n
  assert h(loc)==v
  out[n]=loc
 return out
k=verify(p19/'K6_r3.sha256')
ab=verify(D/'AB.sha256')
c=verify(dd/'cl1319_dense/C.sha256')
t1={}
for row in t(p21/'t1_revision/SOURCES.tsv').splitlines():
 v,n,x=row.split('\t')
 assert h(T/x)==v
 t1[n]=T/x
assert [len(x) for x in (k,ab,c,t1)]==[25,34,17,19]
lines=[]
for scope,old in [('E9',c),('T1',t1)]:
 out=dict(old)
 for n,x in ab.items():
  if n.startswith('bridge/') and n!='bridge/routes.py':out[n]=x
 changes=[n for n in old if h(old[n])!=h(out[n])]
 assert set(changes)=={'bridge/'+s+'.py' for s in ['controller','admission','transfer','reader']}
 for n,x in sorted(out.items()):
  ast.parse(t(x),feature_version=(3,9))
  lines.append('\t'.join([scope,n,h(x),x.relative_to(T).as_posix()]))
 print(scope,len(out),changes)
with (p/'LINKS.tsv').open('x',encoding='utf8',newline='\n') as f:f.write('\n'.join(lines)+'\n')
print(h(p/'LINKS.tsv'))
