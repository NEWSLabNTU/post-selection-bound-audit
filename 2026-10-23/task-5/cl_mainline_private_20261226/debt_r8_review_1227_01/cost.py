"""Runtime diagnosis of the Windows kernel on the named synthetic demonstration. No production timing."""
from pathlib import Path
import hashlib
src=Path(r'cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py').read_bytes()
h=hashlib.sha256(src).hexdigest()
print('source',h,'expected','79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f')
assert h=='79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'
lines=src.decode('utf8').splitlines()
exec(compile('\n'.join(lines[8:38]+lines[99:134]),'<verbatim original functions>', 'exec'))
print(sys.version,np.__version__)
for kind,k in [('valley',0.),('signal',.2),('signal',.3)]:
    i=0; u,Q,fold,grp=cell(30000+i,k,kind)
    n=len(u);B,V,P,Z=trained(u,Q,fold,grp)
    R,ws=retuned(u,Z,grp,[np.r_[0,0,0,1.,0]]*2)
    draw=np.random.default_rng(i)
    t=time.perf_counter()
    for j in range(6):
        c=draw.multinomial(n,np.full(n,1/n)).astype(float)
        st=time.perf_counter()
        a=retuned(u,Z,grp,ws,c)[0]-V
        print(kind,k,'draw local duration',j,round(time.perf_counter()-st,5))
    print('batch 0 draws 0-5 mean elapsed, synthetic Windows only',kind,k,(time.perf_counter()-t)/6)