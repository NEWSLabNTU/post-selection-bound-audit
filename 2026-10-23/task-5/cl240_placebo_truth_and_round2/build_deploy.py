import io, tarfile, hashlib, sys, os
names=['cl240_core.py','cl240_run.py','cl240_ac.py','config_real.json','config_dry.json','ac_expect.json','tests/test_cl240.py','tests/test_driver.py']
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'code')
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w',format=tarfile.USTAR_FORMAT) as t:
    for n in names:
        data=open(os.path.join(base,n),'rb').read()
        ti=tarfile.TarInfo(n); ti.size=len(data); ti.mtime=1795392000; ti.mode=0o644; ti.uid=ti.gid=0; ti.uname=ti.gname=''
        t.addfile(ti,io.BytesIO(data))
out=os.path.join(os.path.dirname(base),sys.argv[1])
open(out,'wb').write(buf.getvalue())
print(hashlib.sha256(buf.getvalue()).hexdigest(), out)
for n in names: print(hashlib.sha256(open(os.path.join(base,n),'rb').read()).hexdigest(), n)
