"""Reviewer-only exact arithmetic; no tensor, kernel, dataset or FP32 experiment."""
from fractions import Fraction as F
import json
u=F(1,2**24)
v=F(1,2**53)
rows=[]
for n in [1,7,32,64,384,800]:
    gamma=n*u/(1-n*u)
    gap=gamma-((1+u)**n-1)
    oracle=(n-1)*v/(1-(n-1)*v)
    rows.append(dict(n=n,gamma=float(gamma),typical_term_to_bound=float(1/(n*gamma)),
                     gap_over_fp64_sum_bound=float(gap/oracle) if oracle else None))
# FTZ on a subnormal multiplicand: an exact normal product can be lost.
a,b=F(1,2**149),F(2**127)
product=a*b
bound=u/(1-u)*product+F(1,2**125)
# Sparse error masking by normwise/global maximum comparisons.
# Lattice certificate rejects an ordinary normal product, without underflow.
fine_product=(1+u*2)**2
out={'scope':'exact mathematical examples only; not observed GPU errors',
     'bounds':rows,
     'ftz_input_counterexample':{'product':str(product),'claimed_bound':float(bound),
                               'lost_product_over_bound':float(product/bound)},
     'certificate_example':{'a':'2^-100','b':'2^-100','product':'2^-200',
                            'product_is_normal_fp32':False,
                            'comment':'normal factors but an exact product below the FP32 normal range; certificate rejects'},
     'sum_order_example':{'terms':['2^24','1','-2^24'],
                          'exact_sum':1,'two_legal_rn_sums':[0,1]},
     'fable_gap_claim':'sampled ratios support at-least-32 claim under its normal-arithmetic model; not a proof covering underflow'}
print(json.dumps(out,indent=2))
