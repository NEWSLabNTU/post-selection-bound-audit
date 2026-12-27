"""T1 only. One in-process callback from the registered K31 reader. No provider or approval."""
from math import isfinite
from pathlib import Path
from hashlib import sha256
import paper23
import paper_routes23
import paper24

ACTIVE='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb'
B5='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073'
CLOSE='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
FAMILY='def683f77630e3958475d14b68d83eb0df826dc27a6851a953f1e2554c65db64'
ORDER=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
NAMES=('B','W3','B-W3','W4','B+W4','W2','W1','B+W1')
def need(x):
    if not x:raise ValueError('HOLD T1')
def receipt(x):
    return type(x) is str and len(x)==64 and x==bytes.fromhex(x).hex() and int(x,16)!=0

def receiver(reading,approval,original):
    # original is supplied by the independently authenticated T1 registrar.
    need(reading['scope']=='T1' and reading['model']=='DenseTNT')
    need(reading['B5']==B5 and reading['B4']==CLOSE and reading['activation']==ACTIVE)
    need(reading['B1_closes']==FAMILY and reading['ruling']==approval['ruling'])
    pin=reading['configuration']
    need(receipt(pin) and receipt(approval['accepted_K6']) and receipt(approval['T1_private']))
    need(original.verify_later_t1(approval,reading) is True)
    need(paper24.p is paper_routes23.p is paper23)
    def primary(scope,config,model,passing,rows):
        need(scope=='T1' and config==pin and model=='DenseTNT')
        need(tuple(s for s in paper23.SEEDS if s in passing)==passing)
        expected=[('seed',(s,)) for s in passing]+([('joint',passing)] if len(passing)>1 else [])
        need(len(rows)==8*len(expected))
        styled=[]
        for j,key in enumerate(expected):
            block=rows[j*8:j*8+8]
            need(all(r[0]=='DenseTNT' and r[2:4]==('F0-29','mm') and r[4:6]==key for r in block))
            by={r[7]:r for r in block}
            need(set(by)==set(ORDER))
            for field,label in zip(ORDER,NAMES):
                row=by[field]
                need(row[8] is None or isfinite(row[8]))
                styled.append((label,row))
        # Retain original point, paired bounds, undefined count, grade and support unchanged.
        return original.receive_primary_once(pin,passing,tuple(styled))
    sink=paper23.T1Receiver(pin,'DenseTNT',primary)
    def accept(scope,config,model,passing,rows,side):
        need(sink(scope,config,model,passing,rows,side) is True)
        return original.receive_supplement_once(pin,paper24.t1(sink))
    return accept
