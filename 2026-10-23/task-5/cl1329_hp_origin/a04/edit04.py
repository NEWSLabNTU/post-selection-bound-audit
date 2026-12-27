from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent/'a03'
s=(A/'make03.py').read_text()
s=s[:s.index("W='cl1307")]+'''J=T/'cl1329_keyan10/a03'
core='cl1306_keyan10/auto/core/'
P,R,K=core+'policy.py',core+'runner.py','cl1307_hp_heldout/pins.py'
for n,h in [('scope29.py','14db235a9529a43c4697d3235c132858e06b23ecf4d59d14c156a6327805ef0e'),('split29.py','adf92143ea904f79019036cdf4b802ecf57621d154285e4c682117b5fc91e2c0')]:
 u[core+n]=(J/n).read_bytes()
 assert H(u[core+n])==h
s=u[P].decode()
s=edit(s,'def policy(m,a,ws,menus,speed):','def policy(m,a,ws,menus,speed,ridge):')
assert s.count('m.ACT.ridge(')==2
s=s.replace('m.ACT.ridge(','ridge(')
s=edit(s,'def preflight(m,seed,ws,a):','def preflight(m,seed,ws,a,ridge,private):')
s=edit(s,'for w in ws],speed)','for w in ws],speed,ridge)')
s=edit(s,'def execute(m,ad,seed,ws,a,plans,sink):','def execute(m,ad,seed,ws,a,plans,sink,ridge):')
s=edit(s,'for v in streams],speed)','for v in streams],speed,ridge)')
a=s.index('        true_old=anchor(')
b=s.index('        for k in old:',a)
s=s[:a]+"""        import sys
        from . import split29
        true_old,H=split29.strict(m,sys.modules[__name__],w,i,h,hp,private)
"""+s[b:]
u[P]=s.encode()
s=u[R].decode()
s=edit(s,'def child(guard,seed,sock):',"""def scoped(site,m):
    from pathlib import Path
    import numpy as np
    from .scope29 import ScopedRidge,LIB
    path=Path(np.__file__).resolve().parent.parent/'numpy.libs'/LIB
    return ScopedRidge(site.parent_pid,site.child_pid,m.ACT.ridge,path)

def child(guard,seed,sock):""")
s=edit(s,'        plans=policy.preflight(m,seed,ws,a)',"""        ridge=scoped(guard.site,m)
        plans=policy.preflight(m,seed,ws,a,ridge,guard.site.private_first)""")
s=edit(s,'policy.execute(m,ad,seed,ws,a,plans,sink)','policy.execute(m,ad,seed,ws,a,plans,sink,ridge)')
u[R]=s.encode()
W='cl1307_keyan10/hp/workers.py'
u[W]+=b"""
    def private_first(self,flags):
        # Only split29's fixed Boolean tree. First failure in this child, private root only.
        def boolean(x):
            if type(x) is dict:return all(boolean(v) for v in x.values())
            if type(x) is tuple:return all(boolean(v) for v in x)
            return type(x) is bool
        need(os.getpid()==self.child_pid and os.getppid()==self.parent_pid and not self.active)
        need(boolean(flags))
        put(self.fd,'child%d.split'%(SEEDS.index(self.seed)+1),wire(flags))
"""
u[K]=remap(u[K],{H(v[k]):H(u[k]) for k in (P,R)})
for n in ['scope29.py','split29.py']:
 u[K]+=("\\\\nCORE['core/"+n+"']='"+H(u[core+n])+"'\\\\n").encode()
''' +s[s.index("parent='cl1307"):s.index('lock={}')]
s=s.replace("a03","a04").replace("a02","a03").replace("cl1329_keyan10/a04","cl1329_keyan10/a03").replace('f7ec26220805edc514cfed96fe5c11e042a7d7b7c6d1472700921c315107e202','78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0')
s=s.replace("rows=[]","w[O]=edit(edit(w[O],b'len(files)==51',b'len(files)==53'),b'len(z.namelist())==52',b'len(z.namelist())==54')\nrows=[]")
s=s.replace("if k!=B and old[k]!=x:","if k!=B and old.get(k)!=x:").replace('old[k].decode()','old.get(k,b"").decode()')
s+='''put('bound24_r2.zip',bound)
put('bindings.json',dump(bindings))
put('bound.diff',''.join(patch).encode())
'''
with (D/'make04.py').open('x',newline='') as f:f.write(s)
