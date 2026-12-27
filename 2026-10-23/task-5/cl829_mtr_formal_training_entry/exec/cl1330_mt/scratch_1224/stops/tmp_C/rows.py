import sys
F="native.py main.py three_r3.py three.py independent.py cl298_core.py cl240_core.py cl253_core.py items18_k31.py statistics_core.py analysis_core.py features.py features_v1.py common.py controls.py k6_cells.py k6_second.py".split()
p=sys.argv[1]; L=open(p,encoding='utf-8').read().split('\n')
print(L[0]); n={}
out=[]
for l in L[1:]:
    c=l.split('\t')
    if c[0].startswith('fit29/') and c[0][6:] in F:
        out.append(l); n[c[0]]=n.get(c[0],0)+1
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(out),n, len(L))
