"""Local interface arithmetic only. No model, target stream, ledger or planted control."""
import secondary_r2 as s
import numpy as np
def bad(f):
    try:f()
    except ValueError:return
    raise AssertionError
def run():
    q=np.zeros(31*33)
    q[:]=8
    q[32]=0
    x=s.search('N1',33,9,q,2)
    y=s.search('N1b',33,9,q,2)
    assert x[0]==y[0]==9 and x[3]==1 and y[3]==9
    assert s.search('N1',0,8,[],None)==(0,0,0,None,None)
    bad(lambda:s.search('N1',32,9,q,None))
    u,v,w=s.SEEDS
    key=(2,1,0,'a','b')
    def f(g):
        return ('z',(key,),[5.],{key:g},key if g>0 else None,max(0.,g))
    src={v:('z',None),w:('z',None)}
    a=s.at_target(u,f(0),f(3),src,{})
    b=s.at_target(u,f(0),f(0),src,{})
    assert a[2]==0 and b[4]==0
    bad(lambda:s.at_target(u,f(1),f(1),{u:('z',None),w:('z',None)},{}))
    bad(lambda:s.at_target(u,f(1),f(1),{v:('z','missing'),w:('z',None)},{}))
    idx=np.tile(np.arange(5),(20000,1))
    z=s.scheme_c([a]*5,idx,1e-10)
    assert z['R']['point']==0 and z['T']['point'] is None and z['Tprime']['point']==0
    assert 'S' not in s.scheme_c([a]*5,idx,1e-10,mm=10)
    v=s.band(np.r_[2,np.nan,np.ones(19999)],6)
    assert v['bad']==1 and v['point']==2 and v['interval'] is None
    assert s.masked([None]*4+[2],idx)==dict(n=1)
    print('Local scalar edge cases OK: 992 binding, empty, size, identity, abstain, H=0, missing draws and <=4.')
if __name__=='__main__':run()
