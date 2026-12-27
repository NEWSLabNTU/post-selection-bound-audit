"""Reuse the original denominator for gains, separately condition action coverage on menu availability.
From T5: python -IB -X utf8 cl_mainline_five_models_20261222/eligible.py .
"""
from pathlib import Path
import io,contextlib,runpy,hashlib,json,sys
root=Path(__file__).resolve().parent
def pin(p,h):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return p
with contextlib.redirect_stdout(io.StringIO()) as buf:
    a=runpy.run_path(str(pin(root/'compare.py','c2f822a5c1b6825e7245b781215e31540761fd963990ab0662c98736fdf61a40')))
assert buf.getvalue().splitlines()==pin(root/'COMPARE.txt','53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc').read_text('utf8').splitlines()
coverage=json.loads(pin(root.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/coverage.json','567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e').read_text('utf8'))
keys,ab,wf,fits,pool,avg,out,check=[a[s] for s in 'keys ab wf fits pool avg out check'.split()]
assert [coverage[n] for n in ('eligible','effective_days','recordings','replaceable','L0_windows')]==[4817,243,243,4081,736]
assert len(ab['item11'])==3 and all(row['support']==4972 for row in ab['item11'].values())
assert len(wf['support'])==3 and all(sum(counts)==5858 and counts[0]==2611 for seed,counts in wf['support'])
# With 243 days and <=20 windows per day, the eligible day mass is bounded below.
assert 4081+736==4817
print('Python',sys.version.split()[0],'No RNG. Amounts use full denominators. Each fit is separate; pool is descriptive.')
print('cell fit eligible_mass_lower A_mass eligible_firing_upper share_Y_positive_lower share_Y_loss_lower share_absY_lower min_sign_margin on_off_ratio_lower T_over_GY_upper half_abstention_lower')
values=[]
for key in keys:
    for n,r in enumerate(fits(key)+[pool(key)]):
        if key=='WF-W':
            eligible=(5858-2611)/5858
            counts=[(z[1][2]/5858) for z in wf['support']]
            action=counts[n] if n<3 else avg(counts)
            p_upper,h_upper=r['ca'],r['q']
        else:
            eligible=4972/5858 if key=='AB-W' else 4081/(243*20)
            action=r['A']
            # T_off from AB-W has six places; conservative tolerance also covers the displayed off amount.
            tol=1.1e-6 if key=='AB-W' else 2e-9
            p_upper,h_upper=r['u']+tol,r['v']+tol
        share=action/eligible
        pos,neg=r['w']+r['hn'],r['hn']
        assert min(pos,neg)>0 and pos+neg>0
        yp,yn=1-p_upper/pos,1-h_upper/neg
        eta=1-(p_upper+h_upper)/(pos+neg)
        check(eta,(yp*pos+yn*neg)/(pos+neg))
        if key=='WF-W':
            check(yp,r['cp']/pos);check(yn,r['cm']/neg)
            check(eta,r['over']/r['Y'])
        assert min(yp,yn)>share
        ratio=eta*(1-share)/((1-eta)*share)
        assert ratio>1
        out(key,r.get('k','mean'),eligible,action,share,yp,yn,eta,min(yp,yn)-share,ratio,1-eta,(1-share)/2)
        if n<3:values.append((key,r['k'],min(yp,yn)-share,ratio))
print('Smallest guaranteed sign gap (fraction points)',min(values,key=lambda x:x[2]))
print('Smallest guaranteed conditional |Y| average ratio',min(values,key=lambda x:x[3]))
print('The positive and negative inequalities are descriptive and algebraic for Wayformer. No confidence bands or significance tests.')
