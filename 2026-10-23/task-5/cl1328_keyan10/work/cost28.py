from base28 import *
import math,ast,re
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
DC=D/'cl1328_dense'
MC=T/'cl829_mtr_formal_training_entry/exec/cl1328_mt'
a=json.loads(authenticated(9768))
i=a['cache']['init_seconds']
print('I, max G',i,(172800-7200-i)/133.5)
s={}
for l in t(DC/'train28.txt').splitlines()[1:]:
 _,p,_,v,_=l.split()
 s.setdefault(p,[]).append(float(v))
for p,vals in s.items(): print(p,min(vals)*615,max(vals)*750)
bench=[json.loads(l) for k in ['cost01','cost02'] for l in t(MC/(k+'.txt')).splitlines()]
def val(k):return sum(r.get(k,0) for r in bench)
cols=next(l['column_s'] for l in bench if 'column_s' in l)
assert len(cols)==16
other=sum(val(k) for k in 'independent cross0 matrix average_ratios reduce joint_check canon local_io projected_digest second ratio'.split())
print('other',other,'central',other+9*sum(cols),'nonzero',other+9*sum(cols)+val('cross4')-val('cross0'))
ref=sum(float(l.split()[1]) for l in t(DC/'partial28_r2.txt').splitlines())
print('ref',ref)
dist=2.617129478*150
fits=[ast.literal_eval(l.split('seconds/fit ')[1].split(' output')[0]) for l in t(DC/'compare28.txt').splitlines() if l.startswith('paired')]
for j in (0,1):
 for k in (0,1):
  main=fits[k*2][j]
  rest=other+[min,max][k](cols)*144
  tap=37.17 if j else 37.17*9.592930777/6.750467665
  core=9*main+rest+ref+[10.563969045*150,dist][j]+tap
  print('optimized',j,'case',k,'main',main*6,'K1',main*3,'rest',rest,'tap',tap,'G',core,'h',(math.ceil(i+133.5*core)+7200)/3600,'gap',core-(165600-i)/133.5,'save_pct',100*(1-(165600-i)/133.5/core))
