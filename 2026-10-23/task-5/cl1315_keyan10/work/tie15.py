"""Desk reconciliation of explicitly named non-sensitive B1 admin records only."""
from c15 import *
import re
def eq(tag,a,b):
 print(tag,'observed',a,'expected',b,flush=True)
 if a!=b:raise ValueError(tag)
x=P/'records/OWNER_B1_LOCATORS.txt'
eq('owner message record',h(x),'82b4f6d34d0f8e5fbc1a2eb3c83ddc530fd6511c6e0d30ad8957159f3dcc24d3')
p=dd/'n0_entry/records/cl1315_admission01'
eq('prior controlled intake',h(p),'2656182eb17f33714e1c3abda759bc6dcb069f0653df492b2fccc925f96801da')
a,b=re.findall('^[0-9a-f]{64}$',t(x),re.M)
eq('prior reference vs supplied',t(p).splitlines()[6].split()[-1],a)
eq('distinct records',a!=b,True)
eq('external attempt exact name',t(x).count('/.dot_issue_DT-B1-CL1307-a01/'),2)
fullcheck(dd/'cl1315_dense/ADMISSION_CL1315_DENSE_r2.md')
fullcheck(P/'SUMMARY_CL1315.md')
print('This cross-link does not certify the original host observation. See subsequent original operator receipt.')
