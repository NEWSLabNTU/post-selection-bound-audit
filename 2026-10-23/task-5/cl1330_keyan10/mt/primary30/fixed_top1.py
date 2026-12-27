"""No model, labels, private files or scores. Only two archived no-label aggregates.
An optional third input is the digest from the authorized administrative receipt.
"""
from pathlib import Path
import hashlib,sys,json,math
from decimal import Decimal,ROUND_CEILING

D=Path(__file__).resolve().parent
T=D.parents[2]
def existing(name,line,key,h):
    b=(T/name).read_bytes()
    if hashlib.sha256(b).hexdigest()!=h:raise ValueError(name)
    row=b.decode('utf-8-sig').splitlines()[line-1]
    obj=json.loads(row[row.index('{'):],parse_float=Decimal)
    if key=='metrics' and (obj['C_exit']!=1 or obj['C_end']!='UNKNOWN'):
        raise ValueError('original status')
    return obj[key]

def bound(item):
    if (item['windows'],item['actions'])!=(5858,3150786):raise ValueError('support')
    a,w=(Decimal(str(item[k])) for k in ('A_mm','W_mm'))
    if not all(math.isfinite(v) and v>=0 for v in (a,w)):raise ValueError('metric')
    up=lambda v:str(v.quantize(Decimal('0.000001'),rounding=ROUND_CEILING))
    # A is action-weighted. W takes a maximum per window first.
    return dict(A_mm=str(a),W_mm=str(w),one_fixed_mm=up(w),two_fixed_mm=up(2*w),
                winner_changes=item['winner_changes'])

def tight08(t):
    """Only after the existing 08 receipt checks. Never interpolate a missing position."""
    z=t['summary']
    out=bound(z)
    c=t['census']
    position=t.get('counts',{}).get('position.0')
    n,h=c['windows'],c['replaceable_windows']
    a=z['winner']
    out['tight_available']=False
    if not (n==5858 and h==3247 and position and len(position)==14 and
            position[0]>=n and position[1]==position[4]==0 and
            a[0]==3150786 and 0<=a[3]<=a[2]<=a[0] and a[2]-a[3]<h):
        return out
    w=Decimal(out['W_mm'])
    extra=a[2]-a[3]
    def b(r):
        return min(w,Decimal(2).sqrt()*(r+9*min(r,extra))/(10*n))
    def up(x):
        return str(x.quantize(Decimal('0.0001'),rounding=ROUND_CEILING))
    out.update(tight_available=True,position0_n=position[0],t=extra,
               point_bounds_mm={'W1':up(w+b(h)),'W2':up(w+b(h)),
                                'W4':up(2*b(h)),'W3':up(2*b(n)),'native':up(b(n))})
    return out

if __name__=='__main__':
    if len(sys.argv)==2:
        sys.path.insert(0,str(D))
        from after08 import passed08,comparison
        t=passed08(sys.argv[1])
        comparison(t)
        print(json.dumps(dict(fixed_choices=True,scientific_release=False,
                              seed='08',bounds=tight08(t)),sort_keys=True))
        sys.exit(0)
    if len(sys.argv)!=1:raise ValueError('one accepted receipt digest only')
    pairs={
        '06':existing('cl_mainline_review_k6_20261219/live241.txt',53,'all_windows',
          '9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02'),
        '07':existing('cl829_mtr_formal_training_entry/exec/cl1330_mt/final07b/receipt07b13.out',2,'metrics',
          'af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e')}
    print(json.dumps(dict(fixed_choices=True,windows_equal_weight=5858,frames=30,
                         arms='main F/C only',scientific_release=False,
                         bounds={s:bound(z) for s,z in pairs.items()}),sort_keys=True))
