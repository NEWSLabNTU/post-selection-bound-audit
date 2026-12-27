"""From T5: python -B cl_mainline_fable_followup_20261217/geometry.py
A second calculation based on the registered group totals and displayed distance ratios."""
import sys,math,json,hashlib
from pathlib import Path
root=Path(__file__).parent
def readbytes(p,ref):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==ref
    return b
receipt=json.loads((root/'RECEIPT_FOLLOWUP.json').read_bytes())
assert receipt['complete'] and receipt['reason']=='end_turn' and receipt['model']=='claude-fable-5-2'
for n,k in [('QUESTION_FOLLOWUP.md','question_sha'),('request.json','request_sha'),('ANSWER_FOLLOWUP.md','answer_sha')]:
    readbytes(root/n,receipt[k])
    print(n,receipt[k])
print("Python",sys.version.split()[0],"aggregate geometry only. mm.")
d=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
v=json.loads(readbytes(d/'displacement_v11.json.indexed','9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d'))
t=json.loads(readbytes(d/'contrasts_theta.json.indexed','bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'))['tables']
regs=[]
print('seed, mass(S,C), mass(S,N) on A, S downside cap, S winning gain cap on A, outside net')
for k,r in v['systems'].items():
    def cap(g,observed):
        assert abs(g['acted_U']-observed)<1e-12
        mass=g['group_U']/g['group_per_mm']/g['sigma']
        assert abs(mass-g['acted_U']/g['acted_per_mm'])<1.e-9
        return mass
    assert r['geometry_check']['passed'] and sum(r['violations'].values())==0
    x=t['S-C-med'][k]['point']
    da=r['C_x']
    z=t['S-N6'][k]['point']-da
    ms=cap(r['groups']['V_prime'],x)
    md=cap(r['groups']['V_double'],da)
    # At most 1e-6 mm over the full population per geometry check, rounded conservatively.
    row=[ms,md,(ms+1.e-6-x)/2,(md+1.e-6+da)/2,z]
    print(k,*row)
    regs.append(row)
avg=[math.fsum(q)/3 for q in zip(*regs)]
print('mean',*avg)
_,_,hs,limit,z=avg
print('Percent gross loss avoided / gross S-win lower bound, rounded down to 2 decimals:',math.floor(10000*z/(limit+z))/100)
print('Verified finite bound for S downside, but it exceeds the N6 lower bound. No identification of net signs.')
