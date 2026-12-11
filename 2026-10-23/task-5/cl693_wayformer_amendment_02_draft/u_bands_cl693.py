# Reads the three-system-mean U (row "1_U") and its nominal band for the four fitted/exact policies of the registered
# positive control from REPORT_CL231.md, and compares each band's upper end with Delta. Stored report only.
import re,sys
L=open(sys.argv[1],encoding='utf-8').read().replace('\r','').split('\n')
num=r'(-?[0-9.]+(?:e-?[0-9]+)?)'
D=float(re.search(r'Δ = ([0-9.]+) mm',L[101]).group(1)); print('DELTA',D)
sec=None;n_sys_above=0
for i,l in enumerate(L,1):
    m=re.match(r'#### (\S+)',l)
    if m: sec=m.group(1)
    if l.startswith('| 1_U 带 |') and sec in ('G_direct','H_cv','P_del','R_swap'):
        b=[tuple(map(float,x)) for x in re.findall(r'\['+num+', '+num+r'\]',l)]
        assert len(b)==4
        pts=[float(x) for x in re.findall(num,L[i-2].split('|',2)[2])][:4]
        sys_above=[k+1 for k in range(3) if b[k][1]>=D]
        n_sys_above+=len(sys_above)
        print('%s line=%d mean3_point=%.3f mean3_band=[%.3f,%.3f] mean3_upper_minus_DELTA=%.3f mean3_below_DELTA=%s mean3_contains_zero=%s systems_with_upper_at_or_above_DELTA=%s'%(sec,i,pts[3],b[3][0],b[3][1],b[3][1]-D,b[3][1]<D,b[3][0]<=0<=b[3][1],sys_above))
print('SYSTEM_BANDS_REACHING_DELTA total=%d of 12'%n_sys_above)
