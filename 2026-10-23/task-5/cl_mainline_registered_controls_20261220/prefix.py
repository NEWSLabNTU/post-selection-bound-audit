from pathlib import Path
import hashlib,json,sys
p=Path(__file__).resolve().parent
b=p.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
manifest=(b/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
out=['Python '+sys.version.split()[0]+' stdlib, released summary only. Prefix nesting by actions.py:65-83, 135-152, 193-214.']
def read(f):
    fn='registered/'+f
    raw=(b/'summaries'/fn).read_bytes()
    h=hashlib.sha256(raw).hexdigest();assert h+' *'+fn in manifest
    out.append(f+' '+h)
    return json.loads(raw)
o=read('o16.json'); diff=read('o10.json'); f=read('action_rates.json'); r=read('matching_rates.json')
t=read('contrasts_theta.json.indexed')['tables']
def show(*xs):out.append(' '.join(str(x) if type(x)!=float else f'{x:.10f}' for x in xs))
for i in sorted(o):
    c=o[i]
    assert c['counts']==dict(zip(('1_empty_bucket','2_nonfinite_projection','3_signed_zero','4_finite_nonzero'), [0,0,0,4081]))
    assert c['N']==c['nonempty_bucket']==diff[i]['blind_members']==4081
    assert diff[i]['P_diff_unavailable']==c['s_best_score_nonfinite']==0
    def m(j):return t[j][i]['point']
    z=f[i];a,b=z['W-S-system'],z['W-N6-system']
    for pol in ['S','N6']:
        assert z['W-'+pol+'-recording']==z[pol]
        assert z['W-'+pol+'-system']['acted']==z[pol]['acted']==r[i][pol]['matched_count']
        show(i,pol,'n raw rate day rate',z[pol]['acted'], z[pol]['raw_rate'],z[pol]['day_equal_rate'],'omitted fraction rec sys',*[r[i][pol][k]['divergence_rate'] for k in ('recording','system')])
    x,y=a['acted'],b['acted']
    mass=a['day_equal_rate']-b['day_equal_rate']
    assert mass*(x-y)>0
    lead=m('S-N6')+m('N6-W-N6-system')-m('S-W-S-system')
    show(i,'W-S / W-N: common, union, overlap fraction, S-only, N-only',min(x,y),max(x,y),min(x,y)/max(x,y),max(x-y,0),max(y-x,0))
    show(i,'weighted S minus N mass',mass,'W-S vs W-N6',lead,'break even net gain/mass on exclusive for longer arm',lead/mass)
    assert abs(mass*lead/mass-lead)<1e-10
(p/'PREFIX.txt').write_text('\n'.join(out)+'\n',encoding='utf8')
print(*out[6:],sep='\n')
