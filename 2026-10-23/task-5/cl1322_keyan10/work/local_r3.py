from c22 import *
import ast,difflib
base=P/'b3/r2';out=P/'b3/r3'
out.mkdir()
prior=base/'AB_inputs22.py'
s=t(prior)
old="""            need(g['attempt']=='DT-B1-CL1307-a01' and g['start']==PINS['B1_start'])"""
new="""            from bridge.anchors22 import validate_family
            validate_family(g['lineage'],p['B1_closes'])
            seed=g['lineage']['seeds'][k]
            need(g['attempt']==seed['id'] and g['seed']==seed['seed'])
            for field in ('start','manifest','ticket','outer_exit','complete','build','environment','devices'):
                need(g[field]==seed[field])
            need(seed['close_result']==closes[k]['B1_receipt'])
            need(seed['outer_rc']==closes[k]['outer_rc'] and seed['outer_exit']==closes[k]['outer_exit'])"""
def write(f,a,b):
 s=t(f)
 assert s.count(a)==1
 v=s.replace(a,b)
 ast.parse(v,feature_version=(3,10))
 dst=out/f.name
 with dst.open('x',encoding='utf8',newline='\n') as z:z.write(v)
 print(f.name,h(f),h(dst))
 return h(dst)
assert h(prior)=='b65cdc48292ecd945442bb78d9dbe452098d2367f832f772ac27a35745c2b427'
d=write(prior,old,new)
write(base/'site22.py',h(prior),d)
