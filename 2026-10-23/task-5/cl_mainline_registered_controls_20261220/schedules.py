from pathlib import Path
import json, sys, math, hashlib
p=Path(__file__).resolve().parent
base=p.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered'
src=(base/'contrasts_theta.json.indexed').read_bytes()
assert hashlib.sha256(src).hexdigest()=='bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'
u=json.loads(src); t=u['tables']
out=['Python '+sys.version.split()[0]+' stdlib. Post hoc, no label access. '+hashlib.sha256(src).hexdigest()]
def emit(*a):out.append(' '.join(str(i) if type(i)!=float else '%.10f'%i for i in a))
for i in ['20261006','20261007','20261008','average']:
    def val(j): return t[j][i]['point']
    def var(j):
        k=t[j][i]
        assert k['day']['n_days']==243 and k['cluster']['usable']
        return k['cluster']['components'][2]*242
    emit('seed',i)
    for a in ['S','N6']:
        x,y=a+'-W-'+a+'-recording',a+'-W-'+a+'-system'
        j=a+'-allocation'
        assert abs(val(y)-val(x)-val(j))<1e-10
        norm=math.sqrt(var(j)+val(j)**2)
        lo=(val(x)+val(y)-norm)/2
        hi=val(a+'-C-med')-lo
        emit(a,'allocation rms',norm,'lower gain own over best W of two per day',lo,'upper day oracle vs C',hi)
        # For an arbitrary direction choice shared by all seeds, compare S versus any N gate among original and recording (or original & system).
        extra=(math.sqrt(var(x)+val(x)**2)-val(x))/2
        if a=='N6':emit('N-vs-rec extra cap',extra,'remaining',val('S-N6')-extra)
        if i=='average':assert lo>0
    # joint gap of replacing both arms' gate relative to the originals (unknown covariance)
    for name in ['recording','system']:
        A,B='S-W-S-'+name,'N6-W-N6-'+name
        emit('change in lead if both gates replaced',name,val(B)-val(A),'new lead',val('S-N6')+val(B)-val(A))
        assert val(B)>val(A)
    # Fixed-seed same-day oracle on 2 gate choices cannot be extended to arbitrary fine adaptation from this calculation.
    emit('AR vs C',val('S-C-med'),'AU vs C',val('S-C-med')-val('S-A-S'),'min(AR-AU) over 2 paths not identified')
(p/'SCHEDULES.txt').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(*out[-8:],sep='\n')
