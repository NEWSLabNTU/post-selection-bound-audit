"""From T5. Derive shared magnitudes from approved summaries, no access to observations."""
from pathlib import Path
import csv, json, itertools, math
T=Path(__file__).resolve().parents[1]
def read(p):return (T/p).read_text(encoding="utf-8-sig")
def show(*v):return ' '.join(f'{x:.9f}' for x in v)
def tab(p):return list(csv.reader(read(p).splitlines(),delimiter='\t'))
ab=json.loads(read('cl1323_arm241/RECEIPT_9679.json'))
wf=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
auto=tab('cl1324_keyan10/AUTOBOT_MAIN.tsv')
def same(v,w): assert abs(v-w)<1e-8,(v,w)
print("cell seed J_plus J_minus J G E_abs_X E_abs_Y N_fraction_min A_oracle_gap Q_negative")
for mod,item in [('AutoBot',ab),('Wayformer',wf)]:
    vals=[]
    for left,right in zip(item['W2_side_mm'],item['gain_appendix_mm']):
        assert left[:3]==right[:3]
        sid=str(left[1][0]) if len(left[1])==1 else 'pool'
        w,a,b=left[3:]
        hs,hn,p,q,cp,cb,r=right[3:]
        if mod=='AutoBot': ex,=[float(v[3]) for v in auto if v[:3]==['WOMD',sid,'W1']]
        else: ex,=[v[5] for v in wf['core'] if v[3]==left[1] and v[4]=='W1']
        ey=ex-w
        j1=ex+hs-p
        j2=hn-q
        j=j1+j2
        g=2*(p+q)-w
        ax,ay=ex+2*hs,ey+2*hn
        same(j,(ax+ay-g)/2)
        same(j,ay-cp-q)
        assert j1>=0 and j2>=0
        if sid!='pool':vals.append((j1,j2,ax,ay))
        else:
            for k,v in zip(zip(*vals),(j1,j2,ax,ay)):same(sum(k)/len(k),v)
        print(mod,sid,show(j1,j2,j,g,ax,ay,j/ay,r,cb))
for x,y in itertools.product((-3.,-1.,0.,1.,4.),repeat=2):
    pos=lambda a:max(0,a)
    p=pos(pos(x)-pos(y))
    q=pos(pos(-y)-pos(-x))
    jp=min(pos(x),pos(y))
    jn=min(pos(-x),pos(-y))
    same(pos(x)-p,jp)
    same(pos(-y)-q,jn)
    same(2*(jp+jn),abs(x)+abs(y)-abs(x-y))
print('The overlap identities hold on all sign patterns. No inference on event counts or generalization.')
