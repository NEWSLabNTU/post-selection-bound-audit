from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import difflib
from dataclasses import replace
import numpy as np
old = T/'cl1329_keyan11/aux_28i/aux_i.py'
new = D/'aux_i_key.py'
oh = 'b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d'
nh = '125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd'
before = read(old,oh)
after = read(new,nh)
diff = ''.join(difflib.unified_diff([x+'\n' for x in before],[x+'\n' for x in after],
                                   fromfile='aux_i.py',tofile='aux_i_key.py'))
with (R/'key_only.diff').open('x',encoding='utf-8',newline='\n') as out:
    out.write(diff)
print('diff SHA256',hashlib.sha256((R/'key_only.diff').read_bytes()).hexdigest())
print(diff)
# Compare the untouched bodies from the two sources, never execute the original module.
def section(lines, start, end=None):
    a = lines.index(start)
    b = lines.index(end,a+1) if end else len(lines)
    return lines[a:b]
for label,start,end in [('shared+A24',before[0],'class GProof:'),
                        ('masks+values',"    need(g.comparator == k and g.sources == sources and g.sign == 'comb-k'","def a25(a, s, comparator, *, prior_g=None):"),
                        ('arithmetic+A26+A27',"    x,sm = arm_data(a,s,'S')",None)]:
    ck(label,section(before,start,end)==section(after,start,end),True)

from aux_i_key import Axis,Arm,GProof,a25
def ids(prefix):
    return ((prefix,1),(prefix,2))
a=Axis('NDPNet',ids('window'),ids('seed'),(True,True),ids('draw'),((0,0),(1,1)))
s=Arm('S',a.keys,a.seeds,((8,0),(4,2)),'record',((True,False),(True,True)))
k=Arm('N6',a.keys,a.seeds,((0,6),(1,0)),'record',((False,True),(True,False)))
proof=GProof(replace(a,keys=ids('window'),seeds=ids('seed'),draw_ids=ids('draw')),
             'N6',('record','record'),s.acted,k.acted,'comb-k','all',((8,0),(0,2)))
def check(name,axis=a,left=s,right=k,prior=proof,*,want):
    try:
        response=a25(axis,left,right,prior_g=prior)
    except ValueError as err:
        outcome=str(err)
    else:
        outcome=response['G_matched']
    ck('case '+name,outcome,want)
    if want is True:
        ck('points '+name,[response[q]['point'] for q in ('B_S','D_I','O_k','S-k','D_A')],
           [5/2,3/4,-3/2,7/4,13/4])
        band=response['B_S']['A95']
        print('band',name,'observed',band,'expected',(43/40,157/40))
        if not np.allclose(band,[43/40,157/40],rtol=0,atol=1e-12):
            raise SystemExit(1)
check('typed-tuples',want=True)
for field in ('keys','seeds','draw_ids'):
    original = getattr(a,field)
    changed = ((original[0][0],'1'),original[1])
    # Isolate the obsolete comparison on this new input, not the old application.
    ck('numpy comparison alone '+field,np.array_equal(original,changed),True)
    for label,value in [('text',changed),('reverse',original[::-1])]:
        ax=replace(proof.axis,**{field:value})
        check(field+' '+label,prior=replace(proof,axis=ax),want='G-'+field)
deep=(('window',(1,'X')),('window',(2,'Y')))
ax=replace(a,keys=deep)
ss,kk=replace(s,keys=deep),replace(k,keys=deep)
gp=replace(proof,axis=replace(ax,keys=(('window',(1,'X')),('window',(2,'Y')))))
check('nested',ax,ss,kk,gp,want=True)
for label,first in [('nesting',(('window',1),'X')),('bool',('window',(True,'X'))),
                    ('field-order',('window',('X',1))),('leaf-type',('window',('1','X')))]:
    other=replace(gp.axis,keys=(first,deep[1]))
    check(label,ax,ss,kk,replace(gp,axis=other),want='G-keys')
check('left keys',left=replace(s,keys=(('window',True),a.keys[1])),want='arm-axis')
check('right seeds',right=replace(k,seeds=(('seed',1.0),a.seeds[1])),want='arm-axis')
for label,field,value,reason in [
    ('S flag','s_mask',((True,True),(True,True)),'G-mask'),
    ('k flag','k_mask',((True,True),(True,False)),'G-mask'),
    ('contribution','comb_minus_k_mm',((7,0),(0,2)),'G-values'),
    ('direction','sign','k-comb','G-definition'),
    ('arm','comparator','CG','G-definition'),
    ('denominator','denominator','eligible','G-definition'),
    ('source','sources',('record','proxy'),'G-definition'),
    ('draw positions','axis',replace(a,draws=a.draws[::-1]),'G-draws'),
    ('pass flags','axis',replace(a,passed=(True,False)),'G-passed'),
    ('cell','axis',replace(a,model='AutoBot'),'G-model')]:
    check(label,prior=replace(proof,**{field:value}),want=reason)
check('no evidence',prior=None,want=False)
read(old,oh)
read(new,nh)
print('RESULT: PASS')
