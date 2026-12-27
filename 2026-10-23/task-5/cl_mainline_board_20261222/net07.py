"""Run in T5 with python -IB -X utf8 cl_mainline_board_20261222/net07.py"""
import sys,contextlib,runpy,io,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
old=here.parent/'cl_mainline_gate_action_20261222'
def pin(p,h):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return p
with contextlib.redirect_stdout(io.StringIO()) as bb:
    data=runpy.run_path(str(pin(old/'review.py','6cd893eb497eee2f2e07d624ac046c88f478a83bb92a1b60cd59abde0095434e')))
assert bb.getvalue().splitlines()==pin(old/'JOINT.txt','f3eb39448d83a34da5f18faad995afae486ec20cb4d22f95cac583d30b8145e8').read_text(encoding='utf8').splitlines()
def say(*xx):print(*(format(x,'.10f') if isinstance(x,float) else x for x in xx))
rows=data['rows'][:6]
assert [x['source'] for x in rows]==['AB-N']*3+['AB-W']*3
print('Python',sys.version.split()[0],'no RNG. mm with the original denominator, per-fit.')
print('dataset fit W2 DA half_boundary B_lo B_hi DI_lo DI_hi Lplus Lminus J0 gross_share_min net_Yplus_minus_Xplus_min net_Yminus_minus_Xminus_min absY_minus_absX_min')
for r in rows:
    D,da,p,q,ca,cb,u,v,s,w,hs,hn,gross=[r[k] for k in 'D da p q ca cb u v s w hs hn gross'.split()]
    Lp=q-v;Ln=ca-u;J=Lp-Ln
    plus=w+hn-u-s-hs
    minus=hn-v-hs
    assert max(abs(plus-(Ln-p)),abs(minus-(Lp-cb)),abs(minus-plus-da),abs(D-da-v+u))<2e-6
    say(r['source'],r['k'][-2:],D,da,da-D/2,-cb,p,da-p,da+cb,Lp,Ln,J,(Lp+Ln)/gross,plus,minus,plus+minus)
    r.update(Bpos=da,Bhalf=da-D/2,Lp=Lp,Ln=Ln,J=J,G=gross,plus=plus,minus=minus)
for source in ('AB-N','AB-W'):
    group=[r for r in rows if r['source']==source]
    def av(name):return sum(c[name] for c in group)/3
    say(source,'pooled O DA Bpos Bhalf B_lo B_hi DI_lo DI_hi ratio',av('v')-av('u'),av('da'),av('Bpos'),av('Bhalf'),-av('cb'),av('p'),av('da')-av('p'),av('da')+av('cb'),(av('Lp')+av('Ln'))/av('G'))
r=rows[1]
D,da,p,cb,J,gross,Lp,Ln,plus,minus=[r[k] for k in 'D da p cb J G Lp Ln plus minus'.split()]
print('AB-N 07: strict >0, >half and >U thresholds on B, max G_U')
say(da,da-D/2,da/2,p+cb)
print('if DI<=0: j_min, j_min/cb, G_lo, G_hi, joint gross fraction min, swing excess min')
say(J,J/cb,da,2*p-da,(Lp+Ln+J)/gross,plus+minus+da)
print('if DI>=D/2: i_min, gross fraction min. If i=j=0: B, DI, DI/D')
say(D/2-J,(Lp+Ln+D/2-J)/gross,p-cb,J,J/D)
print('I relative to C: N6 positive, S positive max, N6 losses, S losses max, saved-min rates')
say(r['w']+r['hn']-r['u'],r['s']+r['hs'],r['hn']-r['v'],r['hs'],plus/(r['w']+r['hn']-r['u']),minus/(r['hn']-r['v']))
print('Each individual arm and group is evaluated using the same full denominator. Ratios of group means are not used.')
