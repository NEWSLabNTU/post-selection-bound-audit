"""Optional PC source transformation, only for the private failure path."""
import hashlib,difflib
from pathlib import Path
P=Path(__file__).resolve().parent
orig=(P.parents[1]/'port241.py').read_bytes()
if hashlib.sha256(orig).hexdigest()!='7411a9f0467dcf92ea7fc7315f9eebea783060161dd67adca83b0b912c911419':
    raise ValueError('base')
src=orig.decode()
marker='    checks,city=finish(census,ref,got,roster,build)'
new='''    try:
        checks,city=finish(census,ref,got,roster,build)
    except Exception:
        # Both sides complete in memory. Keep the original failure and never form a reduced pass.
        ctx.save('compare.rejected',rejected(census,want,got,roster,left,right))
        raise'''
helper='''
def rejected(census,want,got,roster,left,right):
    # Private diagnostics. A failed city never yields a scoring support.
    from collections import defaultdict
    def partition(values):
        d=defaultdict(list)
        for x in values:d[json.loads(x['key'])[0]].append(x)
        return d
    a,b=partition(want),partition(got)
    cities={}
    ids={r['recording_id'] for r in roster}
    for r in roster:
        name=r['recording_id']
        out=cities.setdefault(r['city'],dict(requested=0,built=0,failed=0,reasons={},
                  expected=0,candidate=0,partial=0,ineligible=0,scene_bit_differences=0,
                  qualified=None,replaceable=None,active_days=None,no_eval_days=None))
        x,y=a[name],b[name]
        v=census.compare(x,y)
        bad=[k for k in ('duplicate_expected','duplicate_built','expected_only','built_only',
                           'identity_mismatch','bit_differences') if v[k]]
        partial=sum(not all(t['bits']) for t in y)
        excluded=sum(t['eligible'] is not True for t in y)
        diff=sum(m!=n for t in y for m,n in zip(t['scene_bits'],t['bits']))
        if partial:bad.append('partial')
        if excluded:bad.append('ineligible')
        if diff:bad.append('scene_mask')
        if not x:bad.append('no_expected')
        out['requested']+=1
        out['expected']+=len(x)
        out['candidate']+=len(y)
        out['partial']+=partial
        out['ineligible']+=excluded
        out['scene_bit_differences']+=diff
        out['failed' if bad else 'built']+=1
        if bad:
            reason='+'.join(bad)
            out['reasons'][reason]=out['reasons'].get(reason,0)+1
    return dict(status='STOP',where='finish',checks=census.compare(want,got),cities=cities,
                foreign_rows=sum(len(v) for k,v in b.items() if k not in ids),left=left,right=right)
'''
if src.count(marker)!=1:raise ValueError('anchor')
changed=src.replace(marker,new)+'\n'+helper
compile(changed,'port241.py','exec')
delta=''.join(difflib.unified_diff(src.splitlines(True),changed.splitlines(True),'code/port241.py','code/port241.py'))
for n,b in [('port241.py',changed.encode()),('failure.diff',delta.encode())]:
    with (P/n).open('xb') as f:f.write(b)
    print(n,hashlib.sha256(b).hexdigest())
