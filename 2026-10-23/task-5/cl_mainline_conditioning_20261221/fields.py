"""Field meanings and local, published timing observations. No reader execution.
From T5: python -IB -X utf8 cl_mainline_conditioning_20261221/fields.py
"""
from pathlib import Path
import runpy,io,contextlib,datetime,hashlib,ast
here=Path(__file__).resolve().parent
a=here.parent/'cl_mainline_overlap_20261221'/'audit.py'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path(str(a))
emit,same=g['emit'],g['same']
print('AutoBot nuPlan values to illustrate the two meanings. No DenseTNT data.')
for k,row in zip(g['keys'],g['values']):
    x,y,d,T,da,O,to,u,v,aa,bb,hx,hy,p,q,ca,cb=row
    # paper24.extend: the positive and negative parts of S vs N6
    dp=p+q;dn=p+q-d
    same(dn,ca+cb)
    # executed29 and paper29: the positive and negative parts of N6 vs calibration on A
    nA=x-da;absYA=nA-O+2*hy-to
    gplus=(absYA+nA)/2;gminus=(absYA-nA)/2
    same(gplus,y+hy-u);same(gminus,hy-v)
    same(aa,x+hx-gplus);same(bb,gminus-hx)
    emit(k,'D+ D- G+ G- N_A absY_A fractions LB',dp,dn,gplus,gminus,nA,absYA,-aa/gplus,bb/gminus)
# Only approved administrative snapshots, never remote queries.
pins={10352:'df3c96fd521f01de126a70432de13e1ab0dc8f45d149978e28588b97b00626b7',10357:'f39813f6d4d77e83f1624bbebb48ce72eced95b90dcc773b6be37de32daf29c0',10365:'5d0ae8caad3c91e060221b266701e5f30d004b9ced18758713734ae940b5ddbe',10366:'697ce57a769738576ead2f4d87a57bcb342c5d20658fe6ddbb9c98d0a9722678',10369:'84afad1f95aaa0a3d61e1c701fb525ca185c1908e52005ab5687f973e37cb7c9'}
def lines(n):
    f=here.parent/'cl131_post_seed2_tools'/'phase_b'/'ssh_log'/(str(n)+'_10.4.42.241')/'stdout.txt'
    b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==pins[n]
    return b.decode('utf8').splitlines()
dt=datetime.datetime
start=dt.strptime('2026-'+lines(10352)[91].split('GROUP 91 ')[1].split(' seconds')[0]+'+0800','%Y-%m-%d %H:%M:%S%z')
obs=[]
for n in [10357,10365,10366,10369]:
    z=lines(n);t=dt.fromisoformat(z[0].split()[0].replace('+0800','+08:00'))
    assert z[14].startswith('GROUP_MARKERS') and z[15].startswith('PROCESS 3654495 ')
    elapsed=int(z[15].split('elapsed_s ')[1].split(' ')[0]);cpu=int(z[15].split('cpu_s ')[1].split(' ')[0])
    print(n,t,int(z[14].split()[1]),elapsed,cpu)
    obs.append((t,elapsed,cpu))
end=obs[-1][0]
print('seconds per group 92-99 (LB open, UB closed)',(obs[-2][0]-start).total_seconds()/8,(end-start).total_seconds()/8)
print('process elapsed and CPU deltas',*(obs[-1][j]-obs[0][j] for j in [1,2]))
for rate in (1200,1230,1800):print('projection for eight whole groups',rate,end+datetime.timedelta(seconds=8*rate))
