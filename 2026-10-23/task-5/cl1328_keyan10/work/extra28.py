from cost_full import *
# seed level report nominal full support, 2 menus x 3 field types = 6;
# the joint six projection ratios are already in "other".
ratio=[r['ratio'] for r in bench if 'ratio' in r]
for f in (min,max):
 extra=3*(val('matrix')+val('projected_digest'))+18*f(ratio)
 print('unshared matrices & seed ratios',extra)
 pos=[f(j) for j in zip(*e)]
 sc=pos[0]+pos[5]
 for name,k in [('py',False),('single',True)]:
  prof=4*cv[0][1]+(231+143)*f(newcol) if k else f(oldcol)*234+f(cols)*144
  main=9*(f(one) if k else f(w[1] for w in fits))
  gval=main+(pos[2]+pos[4] if k else pos[1]+pos[3])+sc+dist+ref+37.17+prof+other+extra
  print(name,f.__name__,'G',gval,'h',(math.ceil(i+133.5*gval)+7200)/3600,'remaining',(165600-i)/133.5-gval)
  if k:
   print('64h cap',(64*3600-7200-i)/133.5,'margin',(64*3600-7200-i)/133.5-gval)
print('rule: I is prior, only scenarios')
