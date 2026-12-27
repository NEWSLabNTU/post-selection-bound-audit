from context4 import *
src=ast.parse(identify('DD13').read_text('utf8'))
d={n.targets[0].id:ast.literal_eval(n.value)for n in src.body if isinstance(n,ast.Assign)}
assert d['WEIGHTS']=={int(r['seed']):r['checkpoint_sha256'] for r in readtsv(identify('D20'))}
assert d['ENTRY']==sha(identify('DD01')) and d['GENERATOR']==sha(identify('DD09'))
assert repr(d['WINDOWS']) in row('DD01',62)
assert all(u in row('SS32',i) and u in row('DD02',10) for i,u in enumerate(d['DEVICES'],4))
for k in ['DD14','HH39','HH43']:ast.parse(identify(k).read_text('utf8'))
n=9897762
total=3*28961202176
s=4+1+6*60*2*8+6*8+32
assert s==d['SIZE']==5845
assert (n//3)*2933==9676711982
h,a=map(lambda x:int(row('SS32',x).split()[3]),[15,16])
r=n*2933
t=116114982
budget=30000000000
p=[('placement','full_60_B','R9_B','train_records_B','aggregate_B','free_home_B','free_renegade_B','sum_minus_2x30GB_B','limit')]
for name,m,e in [('historical_size_only',total,0),('legacy_including_R9',total,r),('compact_keep_R9_local',s*n,r),('compact_R9_to_241',s*n,0)]:
 p.append((name,m,e,t,m+e+t,h,a,h+a-2*budget-m-e-t,'before logs, block rounding, index, transient and other jobs'))
tab('womd/STORAGE.tsv',p)
for k in ['DD13','DD14']:
 root=ast.parse(identify(k).read_text('utf8'))
 print(k,[(n.name,n.lineno) for n in root.body if isinstance(n,ast.FunctionDef)])
print('upper half',s*((n+3)//2),'max per stream budget after one GB overhead',(min(h,a)-budget-10**9)//(s*3))
print(p[-1])
