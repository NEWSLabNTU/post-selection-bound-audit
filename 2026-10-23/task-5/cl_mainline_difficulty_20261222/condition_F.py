"""Sensitivity given that N6 acted. See within.py for pinned summary inputs and original weights.
Run from project root with python -IB -X utf8 cl_mainline_difficulty_20261222/condition_F.py
"""
import runpy,contextlib,io,hashlib
from pathlib import Path
p=Path(__file__).resolve().with_name('within.py')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='98da706033bd09f725e2ca25292fe32cbc5a1b7c8a7ccaa29547362f3f08b9f1'
with contextlib.redirect_stdout(io.StringIO()):
 core=runpy.run_path(str(p))
def pair_bounds(k,idx):
 T=core['T']; row=core['rates'][k];s=core['s'];main=core['main']
 c0=s['contribution_mm'][k];y=main['N6-C-med'][k]['point']
 off=main['S-N6'][k]['point']-c0['D_A']
 u=(c0['T_off']-off)/2;v=(c0['T_off']+off)/2
 hn=s['gain21_tables']['gain_appendix_mm'][idx][4];pos,neg=y+hn,hn
 ea,ef=[T*row[arm]['day_equal_rate']-row[arm]['acted'] for arm in ('S','N6')]
 for part in ['P_diff','actual_J','speed']:
  rows=core['parse'](core['dif'][part][k]['cells'],row,4081) if part!='speed' else core['parse']({b:g[k] for b,g in core['spe'].items()},row,4817)
  assert all(abs(x)<1e-10 for name,w,d,a,f,x in rows if not f)
  # Spare inside the overlap is at most min(ea,ef). At least max(f-a,0)
  # units of the F mass are outside the overlap. Signed y_g still uses ALL rows of g.
  rowsF=[(name,f,d,min(a,f),f,x) for name,w,d,a,f,x in rows if f]
  for side,amt,goal in [(1,pos,1-u/pos),(-1,neg,1-v/neg)]:
   top,m,must,z=core['bound'](rowsF,min(ea,ef),side,amt)
   # Sum of c_g/(f_g+x_g) is bounded from below by its tangent at x_g=0.
   terms=[(max(side*y,0.)*d/T*(f-a),f)for name,w,d,a,f,y in rowsF]
   def tan_cap(spare):
    forced=sum(c/f for c,f in terms)-spare*max(c/f**2 for c,f in terms)
    return 1-max(0.,forced)/amt
   tight=min(z,tan_cap(min(ea,ef)))
   relaxed=tan_cap(core['slack'])
   core['emit']('conditioning_F',k,part,side,z,goal,goal-z,tight,goal-tight,(goal-tight)*amt,relaxed,goal-relaxed)
print('F_only_analysis fit G sign cap share gap improved_cap improved_gap improved_gap_mm tangent_cap43 gap43')
for i,k in enumerate(core['ks']):pair_bounds(k,i)
