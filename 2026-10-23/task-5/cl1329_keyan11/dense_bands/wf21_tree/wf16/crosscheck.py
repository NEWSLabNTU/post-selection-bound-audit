"""Private hook for the proposed artificial fixture. Caller checks actual
authorization and exact build before any use. No self-signed default."""
import numpy as np
class Check:
    def __init__(self,core,receipt,fixture):
        self.receipt=receipt;self.ind=core.independent;self.x=fixture
        self.eps=fixture.tolerance[0];self.count=0
    def authorized_synthetic_only(self):
        return self.receipt.authorized_synthetic_only()
    def check_artificial_fixture(self,x):
        return x is self.x and self.receipt.authenticates_fixture_and_parameters(x) is True
    def prebound_signal(self,z,d):
        return np.array_equal(z,self.x.background) and np.array_equal(d,self.x.increment)
    def exact_grouped_permutation(self,q):
        return np.array_equal(q,self.x.permutation) and np.array_equal(q//20,np.arange(len(q))//20)
    def verify_discrete_folds_and_numerics(self,a,b):
        def same(x,y):
            u,v=np.asarray(x),np.asarray(y)
            return u.shape==v.shape and np.isfinite(u).all() and np.isfinite(v).all() and np.all(abs(u-v)<=self.eps)
        n,p,detail=b['gate'];g=a['gate']
        if self.count>=3 or not p or g['pass'] is not True or n!=g['n']:return False
        if not same([g['point'],g['low'],g['high']],detail) or not same(a['loss'],b['loss']):return False
        if not same(a['matrix'],b['matrix']):return False
        self.ind.compare_fold(a['fit'],b['fit'],self.eps)
        self.count+=1
        return True
    def private_table_only(self,out,changed):
        if self.count!=3 or len(out)!=3 or changed!=500:raise ValueError('hold artificial')
        self.count+=1
        return self.receipt.private_diagnostic_only(tuple(
            (name,tuple(map(float,z['matrix'].mean(axis=0)))) for name,z in
            zip(('null','signal','broken'),out)),changed)
