"""Test the mixed difference independently after consultation GPT. Contract sign is the negative, cf L52."""
import numpy as np
rng=np.random.default_rng(13132)
def n(x):return np.linalg.norm(x,axis=-1)
def de(u,x):return n(u)-n(u-x)
def ck(label,value,t=1e-12):
    v=float(np.max(np.abs(value)));print(label,'observed max abs',v,'expected <=',t)
    assert v<=t
def I(u,x,y):return de(u,x)+de(u,y)-de(u,x+y)
u,x,y=rng.normal(0,3,size=(3,60000,2))
co=lambda k:n(u-k)-n(u)+np.sum(u*k,axis=-1)/n(u)
z=I(u,x,y)
ck('I from both cost and before-after',np.stack([z-co(x+y)+co(x)+co(y),z-de(u,x)+de(u-y,x)]))
lo=n(x+y)-n(x)-n(y);hi=n(x)+n(y)-n(x-y)
ck('two bounds',np.maximum(0,np.maximum(z-hi,lo-z)))
ck('lower attained twice',np.stack([I(u*0,x,y)-lo,I(x+y,x,y)-lo]))
ck('upper attained twice',np.stack([I(x,x,y)-hi,I(y,x,y)-hi]))
u=np.array([1.8,.6]);s=np.array([.8,.6])
for k,g,v in [('I',np.array([1.,0.]),np.sqrt(3.6)-2),('II',s,np.sqrt(3.6)-2+np.sqrt(.4))]:
    print('world',k,'I',I(u,s,g),'original planned line52 sign',de(u-g,s)-de(u,s))
    ck('I',I(u,s,g)-v)
# Scalar: positive attenuation yet incremental gain also positive; opposite sign with exact joint success above.
a=np.array([1.,0]);u=1.8*a
print('same-direction example: attenuation, gain after correction, reported line52',I(u,a,a),de(u-a,a),de(u-a,a)-de(u,a))
ck('nonzero attenuation and positive incremental value',[I(u,a,a)-.4,de(u-a,a)-.6])
print('RESULT: PASS')