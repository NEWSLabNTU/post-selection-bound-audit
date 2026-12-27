"""Unsigned CL1318 DenseTNT proposal. Arithmetic only, never a release.
Inputs are same-support aggregates in mm or native top paths in metres.
No I/O, labels, fitting, scheduling or runtime entry. No site imports.
The caller owns the registered keys, matched P0 draws, P3 tiers, independent
oracle, breaks, eligibility, branch faults and all identity checks.
"""
from dataclasses import dataclass
from math import hypot, fsum, isfinite

DOSE = (100 / 3, 100., 200., 300.)
SCALE = (1/9, 1/3, 2/3, 1.)
U30 = tuple(t / 30 for t in range(1, 31))

def numbers(xs, n):
    a = tuple(xs)
    if len(a) != n or not all(type(x) in (float, int) and isfinite(x) for x in a):
        raise ValueError("incomplete or nonfinite")
    return a

def path(rows):
    a = tuple(numbers(row, 2) for row in rows)
    if len(a) != 30:
        raise ValueError("native horizon")
    return a

def implants(s0, replacements):
    """Local x longitudinal, y lateral. Physical R order, no sort.
    Return P1 and P2 perturbations in mm to add to SAME DRAW background.
    Empty R and a real zero vector are distinct. Do not replace the P0 path.
    """
    base = path(s0)
    sign = 1 if base[-1][1] >= 0 else -1
    winner = None
    distance = None
    best = ((0., 0.),) * 30
    for i, r in enumerate(replacements):
        delta = tuple(numbers(((x-a)*1000, (y-b)*1000), 2)
                      for (x,y),(a,b) in zip(path(r),base))
        d = fsum(hypot(x-sign*300*u, y) for (x,y),u in zip(delta,U30))/30
        numbers((d,), 1)
        if distance is None or d < distance:
            winner, distance, best = i, d, delta
    amplitude = fsum(hypot(x,y) for x,y in best)/30
    return dict(sign=sign, physical_R_index=winner, menu_error_mm=distance,
                length_mm=numbers((amplitude,),1)[0],
                P1=tuple(tuple((0.,sign*u*k) for u in U30) for k in DOSE),
                P2=tuple(tuple((x*s,y*s) for x,y in best) for s in SCALE))

@dataclass(frozen=True)
class Response:
    # g_ij is gain for policy i against background/plant j with actions fixed.
    U: float
    W0: float
    g11: float
    g10: float
    g01: float
    g00: float

    def contrasts(self, B):
        numbers((self.U,self.W0,self.g11,self.g10,self.g01,self.g00,B),7)
        I,V,Vref = numbers((self.U-self.W0,self.g11-self.g10,self.g01-self.g00),3)
        return (self.U>B and I>0 and V>max(0.,Vref)), I,V,Vref

def boundary(zeros, rows, amounts):
    """One cell. rows[dose][draw], paired to zeros in original j order.
    Complete grid variant. This computes descriptive diagnostics only.
    """
    z = numbers(zeros,19)
    amp = numbers(amounts,4)  # inclusive of empty menus
    if min(amp)<0 or amp[-1]<=0 or len(rows)!=4:
        raise ValueError("dose/support")
    B = max(map(abs,z))
    values = []
    for row in rows:
        if len(row)!=3 or any(r.W0!=z[j] for j,r in enumerate(row)):
            raise ValueError("unpaired background")
        values.append(tuple(r.contrasts(B) for r in row))
    ok = tuple(tuple(v[0] for v in row) for row in values)
    idx = next((i for i,a in enumerate(ok) if a[0]),None)
    anomalous = any(any(a) for a in ok[:idx])
    candidate = idx is not None and not anomalous and all(all(a) for a in ok[idx:])
    return dict(B=B, contrasts=values, recovered=ok,
                k_star=idx+1 if candidate else None,
                L_star=amp[idx] if candidate else None,
                M=min(v[1] for v in values[idx]) if candidate else None,
                lower_anomalies=anomalous,
                release=False)

def residuals(zeros, broken, independent_zero, independent_break):
    """One anchor per call. No pooling for W4 low and high anchors.
    Needs separate evidence of actual displacement and independent recovery.
    """
    z = numbers(zeros,19)
    B = max(map(abs,z))
    bound = numbers((max(z)-min(z),),1)[0]
    if len(broken)!=19 or any(r.W0!=z[j] for j,r in enumerate(broken)):
        raise ValueError("break pairing")
    if independent_break.W0!=independent_zero:
        raise ValueError("independent pairing")
    results = tuple(r.contrasts(B) for r in broken)
    test = independent_break.contrasts(B)
    R = max(abs(r[1]) for r in results)
    return dict(range_mm=bound,R=R,independent=test,
                residual_within_range=max(R,abs(test[1]))<=bound,
                any_recovery=any(r[0] for r in results+(test,)),
                independent_zero_in_range=abs(independent_zero)<=B, release=False)
