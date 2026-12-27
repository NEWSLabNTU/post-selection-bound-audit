"""Only authenticated administrative projections. Compare coordinate hits and selection separately."""
from pathlib import Path
from hashlib import sha256
import json,math
def read(path,pin):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return json.loads(raw.decode().splitlines()[1])
root='cl829_mtr_formal_training_entry/exec/cl1330_mt/final07b/'
a=read('cl131_post_seed2_tools/phase_b/ssh_log/10116_10.4.42.241/stdout.txt','b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a')
b=read(root+'aggregate07b.out','9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0')
r=read(root+'receipt07b13.out','af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e')
assert b['receipt']==r['receipt']=='654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46'
assert r['release'] is False and r['state']=='SEALED'
c=b['aggregate'];M=r['metrics']
assert all(c[k]==v for k,v in r['census'].items())
for k in ('C_exit','C_end','union','masks'):assert c[k]==r[k]
assert c['C_exit']==1 and c['C_end']=='UNKNOWN' and sum(c['masks'])==c['union']
for i,key in enumerate(('winner','ordered','all64')):
    v=M[key]
    assert v[0]==3150786 and v[3]==sum(n for j,n in enumerate(r['masks'],1) if j&(1<<i))
    assert c['counts']['all'][i+1]==v[3]
    print(key,'peak mm',v[1],'over .1 and 1',v[2:])
print('shared',M['shared'],'A',M['A_mm'],'W',M['W_mm'],'seven',r['masks'],'union',r['union'])
for seed,x in ((6,a['aggregate']),(7,c)):
    assert x['columns']=='n winner ordered all64 flips reorder sets winner_same ordered_same all64_same_order all64_same_set all64_flip all64_order all64_set'.split()
    rows=x['counts']
    w=rows['all']
    assert x['windows']==5858 and w[0]==x['actions']==3150786
    assert not x['hold_N4'] and x['outside_unique_max']==x['S0_replaceable_outside']==0
    assert x['replaceable_windows']==3247 and x['unique_max_actions']==3150786
    print(seed,'all',w)
    pos=[rows['position.'+str(i)] for i in range(128)]
    for z in (pos,[rows['full'],rows['tail']]):
        assert [sum(v) for v in zip(*z)]==w
    for n,u,v,m,f,j,k,un,vn,mn,ms,mf,mj,mk in rows.values():
        assert 0<=u-un<=f and 0<=v-vn<=j and m==mn+mj==ms+mk and 0<=mk<=mj
    assert w[4]==len(x['gap_F_C_maxdiff'])
    for name in ('all','full','tail'):
        n=rows[name][0]
        print(name,n,rows[name][1:7],'same-ID per million',1e6*rows[name][3]/n)
    print('positions with same-ID hits',sum(v[3]>0 for v in pos),'flip positions and denominators',[(i,v[0]) for i,v in enumerate(pos) if v[4]])
    for f,y,d in x['gap_F_C_maxdiff']:
        assert 0<max(f,y)<=2*d and all(math.isfinite(v) for v in (f,y,d))
    print('max gap / (2dp) by arm',*[max(t[k]/(2*t[2]) for t in x['gap_F_C_maxdiff']) for k in (0,1)])
    if seed==7:
        assert w[11:]==[0,0,0] and w[4:7]==[M[k+'_changes'] for k in ('winner','order','set')]
        assert w[1]-w[7]==w[4] and w[2]-w[8]==w[5]
        assert sum(r['masks'][:3])==w[5] and r['masks'][3]==w[3]-w[8]
        print('only order, winner+order, sameID only, order+sameID, all',r['masks'][1:4]+r['masks'][5:])
        print('coordinate-line failures beyond the common six',w[3]-M['shared'][3])
print('Receipt integrity only. No equivalence, cause, clearance or activation inferred.')
