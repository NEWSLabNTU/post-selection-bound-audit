"""Independent checks of selected advisor claims. Aggregate inputs or synthetic cases only.
python -IB cl_mainline_precision_20261220/audit.py
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from moments import *
from scipy.stats import binom
here=Path(__file__).resolve().parent
def held():
    base='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
    d=json.loads(raw(base+'displacement_v11.json.indexed'))['systems']
    h=json.loads(raw(base+'contrasts_theta.json.indexed'))['tables']
    q=json.loads(raw('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt').splitlines()[0])['supplement']
    out=[]
    for i,k in enumerate(map(str,seeds)):
        x,y,w=[h[j][k]['point'] for j in ['S-C-med','N6-C-med','S-N6']]
        check(x-y,w)
        s=d[k];g=s['groups']['V_prime']; z=s['groups']['V']
        assert s['geometry_check']['passed'] and not any(s['violations'].values())
        t=q['gain21_tables']['gain_appendix_mm'][i]
        assert t[:3]==['Q6',[int(k)],'mm']
        a=q['contribution_mm'][k]
        check(g['acted_U'],x); check(a['D_A'],z['acted_U'])
        out.append([x,y,*t[3:9],0,0,g['group_U'],z['group_U'],a['D_A'],a['T_off'],0,x/g['acted_per_mm'],g['group_U']/g['group_per_mm']])
    return np.array(out)
def verify(kind,Z):
    x,y,hs,hn,p,q,ci,ca,act,top,xg,dg,da,toff,cut,M,Mg=Z.T
    w=x-y;P=p+q;N=ci+ca;L=P+N; LX=x+2*hs; LY=y+2*hn
    check(P-N,w);check(p-ci,x+hs-y-hn);check(q-ca,hn-hs)
    c=(LX+LY-L)/2;cn=hn-q;cp=x+hs-p;check(cn+cp,c)
    f(kind,'cross check common negative mass per seed / mean',*cn,cn.mean(),'C S N oracle',P.mean()+y.mean()+cn.mean())
    if kind=='WF':return
    fo=(toff-w+da)/2
    assert np.all(fo>=0)
    f(kind,'N better where S off, max upside per seed, mean',*fo,fo.mean())
    def getq(i):
        a,b,g,mg,mt=([v[i] for v in [x,LX,xg,Mg,M]] if i<3 else [v.mean() for v in [x,LX,xg,Mg,M]])
        r=a-g
        l,h=max(abs(g),b-(mt-mg)),min(mg,b-abs(r))
        assert l<=h and l>0 and b-h>0
        qg=sorted([.5+g/(2*e) for e in [l,h]])
        qr=sorted([.5+r/(2*(b-e)) for e in [l,h]])
        f(kind,i,'l_G',l,h,'Q X G then R',*qg,*qr,'min diff',qg[0]-qr[1],'min negative X G',max(0,(l-g)/2))
    for i in range(4):getq(i)
    f(kind,'S_G vs C, M_G, S_G vs full N6',xg.mean(),Mg.mean(),(xg-y).mean(),'each advantage',*(xg-y))
    f(kind,'G lower bound on direct negative',*np.maximum(0,(LX-M+Mg-c-dg)/2))
    f(kind,'S_t strictly dominates on X and movement, sufficient interval',max(y/x),min(1,min(LY/M)))
    if kind=='H':
        assert np.all(.65*x>y) and np.all(.65*M<LY)
        assert np.all(xg>y) and np.all(Mg<LY)
        f('H t=.65 per seed advantage floor',*(.65*x-y),'movement slack floor',*(LY-.65*M))
        f('H t=.65 V min, M, N, LN, diff min',.65*x.mean(),.65*M.mean(),y.mean(),LY.mean(),.65*x.mean()-y.mean())
        f('H G+ full C M slack floor',*(LY-Mg))
    if kind=='W':
        delta=3.789281072
        part=dg.clip(min=0)+(da-dg).clip(min=0)+(toff+w-da)/2
        check(part,w+(dg-da)+fo)
        f('AB enhanced G and R can use seed, off fully clairvoyant',*part,'mean',part.mean(),'short',delta-part.mean(),'fraction remaining N_act', (delta-part.mean())/(N-fo).mean())
        f('AB best within O + keep S on A',w.mean()+fo.mean(),'N better on A',(N-fo).mean(),'fraction of direct reversal',(N-fo).sum()/N.sum())
        f('AB active gain still needed if free off oracle',delta-w.mean()-fo.mean())
        v=4972/n; a=act/n
        u=np.sqrt(((L-toff)**2/a+toff**2/(v-a)-w*w)/n)
        r0=(9*(w.mean()/1.96)**2-u@u)/(u.sum()**2-u@u)
        l=abs(w.mean())*math.sqrt(1+n/1.96**2)
        f('AB necessary L_g upper for |z|>=1.96 without, with common zeros',l,l*math.sqrt(v),'threshold if all pairwise correlations exceed',r0)
        f('W common zeros',n-4972,'API appendix covered by union of actions',2345+1885+1388+240,'AB true-action union at most',4972)
        f('A4 binomial tail at j=35',binom.cdf(12,35,.5),'hypothetical sd',math.sqrt(50)*.4/3)
def mirrored():
    signs=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
    check(signs.mean(0),0)
    for a,b in [(63.898981,45.371021),(75.105675,51.398496),(1,0),(1,1),(0,0)]:
        r=6*a-2*b;c=8*a-4*b
        e=np.tile(r*signs,(1,10))
        d=(abs(e)-abs(e-c)).mean(axis=1);dm=(abs(e)-abs(e+c)).mean(axis=1)
        check(d.clip(min=0).mean(),a);check(dm.clip(min=0).mean(),b)
        assert d.mean()<1e-10
        f('mirror',a,b,'r,c',r,c,'signed unrestricted sole action',d.mean(),'gain when reveal',d.clip(min=0).mean())
        # Observe BOTH a flag and a pattern, with uninformative uniform pattern when flag=0.
        for t in (0.,.125,.5,1.):
            check(t*d.clip(min=0).mean()+(1-t)*max(d.mean(),0),a*t)
        M=1+2*(a+b)
        for u in np.linspace(b,M-a,101):
            prob=np.array([a,b,u-b,M-a-u])/M
            e=np.array([M,-M,0,M/2]);d=abs(e)-abs(e-M);dm=abs(e)-abs(e+M)
            check([prob@d.clip(min=0),prob@dm.clip(min=0),prob@d],[a,b,a-u])
            assert min(prob)>-1e-12 and 2*a-M-1e-9<=prob@d<=a-b+1e-9
def geometry():
    # Synthetic directional derivative examples at unit transverse step.
    for v in [-1.,0.,.2,.5,1.]:
        # residual relative to projection = (-1,-v); b=(0,1)
        y=lambda t:math.hypot(1,v)-math.hypot(1,t-v)
        dp=v/math.hypot(1,v)
        check(dp,(y(1e-5)-y(-1e-5))/2e-5)
        assert y(1)<=dp+1e-12
        f('F derivative / full / at .2',v,dp,y(1),y(.2))
    # Convexity and across frames sharpening
    rng=np.random.default_rng(20261220)
    e=rng.standard_normal((1000,30,2));s=rng.standard_normal(e.shape); rho=lambda x:np.linalg.norm(x,axis=-1).mean(-1)
    assert np.all(rho(e)-rho(e+.65*s)>=.65*(rho(e)-rho(e+s))-1e-11)
    f('convexity random synthetic checks',len(e))
if __name__=='__main__':
    y=json.loads((here/'RECEIPT.json').read_text())
    assert y['body_sha']==sh((here/'ANSWER.md').read_bytes()) and y['status']=='completed' and y['incomplete_details'] is None
    f('answer',y['body_sha'],'effort',y['reasoning']['effort'],'limit',y['max_output_tokens'])
    f('script',sh(Path(__file__).read_bytes()),'python',platform.python_version(),'numpy',np.__version__,'scipy',scipy.__version__)
    a,b=read()
    verify('W',a[2]);verify('H',held());verify('WF',b[2])
    mirrored();geometry()
    print('OK, retrospective identities and synthetic constructions only.')
