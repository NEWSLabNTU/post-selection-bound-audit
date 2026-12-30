from pathlib import Path
from hashlib import sha256
import difflib
W=Path(__file__).resolve().parent
D=W.parent
def src(n,p):
    b=(D/n).read_bytes()
    assert sha256(b).hexdigest()==p
    return b.decode('utf8')
def put(n,s):
    b=s.encode()
    with (W/n).open('xb') as f:f.write(b)
    return sha256(b).hexdigest()
def edit(s,a,b):
    assert s.count(a)==1
    return s.replace(a,b)
def change(a,b,n):
    with (W/'delta30.diff').open('a',encoding='utf8',newline='') as f:
        f.writelines(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'original',n))
    return put(n,b)
assert not (W/'delta30.diff').exists()
j=src('join8.py','d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042')
p=src('pack8.py','a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8')
s=src('dispatch8.ps1','0e98f613eab6c9aa92e80baba65a0ff2788f1d96aa68ad4822095a44b77c3673')
new=edit(j,'D=Path(__file__).resolve().parent','D=Path(__file__).resolve().parent.parent')
new=edit(new,"    need(len(set(paths.values())|{landing,", """    need(Q.same(listed,listed30(a['epoch'],a['observer'],listed['proofs'])))
    need(len(set(paths.values())|{landing,""")
new+='\n'+src('bind8/extension.txt','53e01ae2de3dffae16da7f4db3c256d10968abc6a5f95f83499c56c4eebe6973')
join=change(j,new,'join30.py')
v=edit(p,'D=Path(__file__).resolve().parent','HERE=Path(__file__).resolve().parent\nD=HERE.parent')
v=edit(v,"D/'join8.py'","HERE/'join30.py'")
v=edit(v,"D/'dispatch8.ps1'","HERE/'dispatch30.ps1'")
v=edit(v,sha256(j.encode()).hexdigest(),join)
pack=change(p,v,'pack30.py')
v=edit(s,'[IO.DirectoryInfo]::new($ndSupportDir)','[IO.DirectoryInfo]::new($ndSupportDir).Parent')
v=edit(v,"'pack8.py'","'pack30.py'")
v=edit(v,sha256(p.encode()).hexdigest(),pack)
entry=change(s,v,'dispatch30.ps1')
print('NDP_CONTROL_ONCE | P12_ND_29Q06 | P12_ND_29Q_AUDIT06 | 1 | 241 | 172800 | <start> | <cutoff> | '+' | '.join([entry,pack,'bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e','f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1',join]))
