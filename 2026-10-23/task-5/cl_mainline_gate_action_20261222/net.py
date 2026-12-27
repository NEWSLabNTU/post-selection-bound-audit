"""Additional deterministic expressions from already verified aggregates."""
from pathlib import Path
import hashlib,runpy,io,contextlib
h=Path(__file__).resolve().parent
p=h/'review.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6cd893eb497eee2f2e07d624ac046c88f478a83bb92a1b60cd59abde0095434e'
with contextlib.redirect_stdout(io.StringIO()) as b:
    x=runpy.run_path(str(p))
assert b.getvalue().splitlines()==(h/'JOINT.txt').read_text('utf8').splitlines()
mean,emit,rows=[x[n] for n in ['mean','emit','rows']]
emit('Observed full-step, IF DI=0: joint gross lower / full absD, zero-common lower cost, net near |DI|<=0.5: joint gross lower')
for r in rows[:6]:
    bound=r['L']+abs(r['J'])
    emit(x['tag'](r),bound,bound/r['gross'],max(0.,r['J']),r['L']+max(0.,abs(r['J'])-.5))
for label,block in [('AB-N',rows[:3]),('AB-W',rows[3:6]),('WF-W',rows[6:])]:
    s=mean(r['s'] for r in block)
    emit(label,'s/(s+2hs)',s/(s+2*mean(r['hs'] for r in block)))
r=rows[1]
emit('07 positive/negative joint magnitude in sharp case. residual off fraction of actual W2, denominator switch at r0')
emit(r['Lp']+r['p']-r['cb']+r['lo']*r['O'],r['Ln'],(1-r['lo'])*r['O']/r['D'],r['lo']*r['u']/(2*x['B'](r,r['lo'])))
emit('07 displacement independent floor for all conditional ties from triangle and concavity in percent')
H=sum(x['geometry'](r))
a=r['s']/(H+r['u'])
emit(a,a*r['u'],100*a*r['u']/(2*(r['s']+r['hs']+a*r['hn'])))
emit('max spread fit widths among .55/.593/.60 vs .5/.55/.593/.60')
for arms in [(.55,.59301728,.6),(.50,.55,.59301728,.6)]:
    def spread(r):
        y=[x['width'](a,r['w']/r['s']) for a in arms]
        return max(y)-min(y)
    emit(str(arms),max(spread(r) for r in rows if r['D']>0))
emit('full step directional decomposition: D_I = Lp - Ln + i - j, i,j>=0. |D_I-J|<=i+j.')
