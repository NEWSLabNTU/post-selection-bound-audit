"""Record the first scope discrepancy only. No code under review is imported."""
from intake import *
s=root/'SUPP01_CL1051_DESIGN_PAGE_POSITIVE_CONTROL.md'
print('expected scope from supplement 21 for claims 05 through 09, observed per source below')
for k,p,ns in [('SUP',s.relative_to(Path.cwd()),[7,15,17,18,19,21,23,24,30,43,44,45,46,47]),
               ('DISC',f['C03'],[22,24,38])]+[
               (v[0],Path(v[2][3:]),ns) for v in [l.split(' | ') for l in lines(s)]
               for key,ns in [('C09',[27,129,130,131,132,133,139,140,141,142,143,163,271,274,298,299,301,306,309,314,325,329,330]),('C04',[60,65,90,129,138,144]),('C03',[19,31]),('C11',[5])] if v[0]==key]:
    print('SRC',k,p)
    print('DIGEST',k,sha(p))
    ll=lines(p)
    for n in ns:print('REF',k+':'+str(n),ll[n-1])
