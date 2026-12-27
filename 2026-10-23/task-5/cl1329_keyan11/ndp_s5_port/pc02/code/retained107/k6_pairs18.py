"""NDPNet synthetic only. CL1318 within-anchor reporting, no file or release access.
Use inside the restricted aggregate recipient after identity/support checks.
Held-out, real or timing inputs are never requested by this module.
"""
from dataclasses import dataclass
from .k6_method18 import Response, numbers, residuals, boundary

ANCHORS = {'P1a': ('W4', 2), 'P1b': ('W4', 4), 'P2': ('W2', 4)}

@dataclass(frozen=True)
class Break:
    # windows counts the full matched support. moved counts nonidentity
    # donor assignments. effective counts changed 30-frame implant vectors.
    row: Response
    windows: int
    moved: int
    effective: int

    def verify(self):
        if not all(type(x) is int for x in (self.windows,self.moved,self.effective)):
            raise ValueError('integer counts')
        if not (0 <= self.effective <= self.moved <= self.windows and self.windows > 0):
            raise ValueError('inconsistent break evidence')

def pair(before, after, B):
    if before.W0 != after.W0:
        raise ValueError('incompatible P0')
    restored,i,v,ref = before.contrasts(B)
    still,r,vb,rb = after.contrasts(B)
    signed,magnitude = numbers((i-r,abs(i)-abs(r)),2)
    return dict(original=i, residual=r, signed_difference=signed,
                absolute_attenuation=magnitude, decreased=magnitude>0,
                recovery=restored, after_recovery=still,
                reversal=(i>0>r or i<0<r))

def anchor(name,zeros,grid,amounts,broken,accept,accept_break):
    """One seed/view or the original joint estimand. Inputs are keyed to
    the same support, physical order and j by the caller. No new draws.
    No adjudication of sparsity, joint significance or program correctness.
    """
    metric,k = ANCHORS[name]
    band = boundary(zeros,grid,amounts)
    if len(broken)!=19:
        raise ValueError('expected complete break series')
    for b in (*broken,accept_break):
        b.verify()
    checks = residuals(zeros,[b.row for b in broken],accept.W0,accept_break.row)
    paired = [pair(r,broken[j].row,band['B']) for j,r in enumerate(grid[k-1])]
    separate = pair(accept,accept_break.row,band['B'])
    # Draws 4-19 have P0 but no matching unbroken nonzero draw.
    detail = [dict(j=j+1,residual=b.row.contrasts(band['B'])[1],
                   moved=b.moved, effective=b.effective, windows=b.windows,
                   matched=paired[j] if j<3 else None) for j,b in enumerate(broken)]
    recovered = all(band['recovered'][k-1])
    reasons = []
    if band['k_star'] is None:
        reasons.append('ladder unresolved')
    if any(not b.effective for b in (*broken,accept_break)):
        reasons.append('ineffective reassignment')
    if checks['any_recovery']:
        reasons.append('persistent recovery')
    if recovered and not separate['recovery']:
        reasons.append('independent recovery absent')
    if recovered and not all(p['decreased'] for p in (*paired,separate)):
        reasons.append('attenuation not consistent across matched pairs')
    if not checks['independent_zero_in_range'] or not checks['residual_within_range']:
        reasons.append('empirical screen excursion')
    if any(p['reversal'] for p in (*paired,separate)):
        reasons.append('direction reversal to inspect')
    return dict(anchor=name,metric=metric,level=k,band=band,screen=checks,
                detail=detail, independent=separate,
                independent_counts=(accept_break.windows,accept_break.moved,accept_break.effective),
                recovered=recovered, review=reasons,certified=False)

def audit(anchors,*,p2_selected,oracle_agrees,faults_covered,cv_both):
    if set(anchors)!=set(ANCHORS) or any(k!=r['anchor'] for k,r in anchors.items()):
        raise ValueError('anchor identity')
    if any(type(v) is not bool for v in (p2_selected,oracle_agrees,faults_covered,cv_both)):
        raise ValueError('missing disposition')
    a,b,c = (anchors[k] for k in ('P1a','P1b','P2'))
    out = {k:list(r['review']) for k,r in anchors.items()}
    if not b['independent']['original'] > a['independent']['original']:
        out['P1b'].append('no strong-anchor increase')
    if not p2_selected:
        out['P2'].append('no actual replacement')
    return dict(by_anchor=out, implementation_disagreement=not oracle_agrees,
                missing_coverage=not(faults_covered and cv_both),
                release=False)
