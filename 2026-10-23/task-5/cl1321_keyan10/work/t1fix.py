from c21 import *
import ast
C=dd/'cl1319_dense'
root=P/'candidate'
r=P/'t1_revision'
r.mkdir()
assert h(C/'C.sha256')=='6172e786d5d8128fa3c395d4a9dba481bc69cd2e5e8e3827505b4824ad660a44'
old={k:d for d,k in (x.split('  ') for x in t(C/'C.sha256').splitlines())}
assert len(old)==17 and all(h(C/'C'/k)==d for k,d in old.items())
a={k:C/'C'/k for k in old}
link='bridge/link18.py'; main='cl1257_main/main_candidate_CL1318.py'; site='bridge/site18_pc.py'
a[link]=root/'t1/link18.py'
a[main]=root/'t1/main.py'
a['tables21.py']=root/'t1/tables21.py'
a['gain20.py']=root/'common/gain20.py'
s=a[site].read_bytes()
for k in (link,main):
 assert s.count(old[k].encode())==1
 s=s.replace(old[k].encode(),h(a[k]).encode())
ast.parse(s)
a[site]=r/'site18_pc.py'
a[site].write_bytes(s)
assert len(a)==19 and sum(h(a[k])!=d for k,d in old.items())==3
for f in a.values():ast.parse(f.read_bytes())
for n,x in [('C_T1.sha256',''.join(h(v)+'  '+k+'\n' for k,v in a.items())),('SOURCES.tsv',''.join(h(v)+'\t'+k+'\t'+v.relative_to(T).as_posix()+'\n' for k,v in a.items()))]:
 (r/n).write_bytes(x.encode())
for v in r.iterdir():print(v.name,h(v))
