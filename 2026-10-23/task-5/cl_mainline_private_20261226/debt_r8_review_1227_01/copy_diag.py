"""Independent diagnostic of copy-world rounding. Unmodified helper definitions only."""
from pathlib import Path
import hashlib
src=Path(r'cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.py').read_bytes()
h=hashlib.sha256(src).hexdigest()
print('source',h,'expected','79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f')
assert h=='79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'
lines=src.decode('utf8').splitlines()
exec(compile('\n'.join(lines[8:38]+lines[99:134]),'<verbatim helper definitions from debt_ledger_check.py>', 'exec'))
print(sys.version,np.__version__)
print('fixed expression diagnostic no edits to formal candidates. Expected algebraic tie under signed inheritance, also test the raw indicator.')
vals=[]
for i in range(40):
    u,Q,fold,grp=cell(20000+i,0.,'copy')
    B,V,_,_=trained(u,Q,fold,grp)
    delta=B-V
    vals.append((delta.mean(),low(delta),np.abs(delta).max()))
    print('id mean normal_lower maxabs strict_positive',i,*vals[-1],low(delta)>0)
    if low(delta)>0:
        for a,s in itertools.product(range(5),(0,1)):
            tr=np.flatnonzero((fold!=a)&(grp==s))
            wb=fit(flat(u,tr),flat(Q[:,:,:3],tr),nonneg=(0,1,2))[0]
            wv=fit(flat(u,tr),flat(Q,tr),nonneg=(0,1,2,3),w=np.r_[wb,0.])[0]
            imp=np.mean(errs(u,Q,tr,wb)-errs(u,Q,tr,wv))
            print('  fold speed training_gain second_use_reference<=1e-6? swap_weight',a,s,imp,imp<=1e-6,wv[-1])
print('raw positives / 40',np.sum(np.array(vals)[:,1]>0),'largest positive lower',np.max(np.array(vals)[:,1]),'peak abs mean',np.max(np.abs(np.array(vals)[:,0])))
print('Identity swap = X1 + .5 X3. The nonnegative fitted classes coincide. Any optimal training base is feasible in expanded fit, signed inheritance restores it.')