"""Offline diagnostic draft. Only fixed categories, no IDs, arrays, values or exception text.
No authority to consume inputs, persist findings or release. Never replaces strict anchor.
"""
import numpy as np
def stamp(x):
 a=np.asarray(x)
 return a.dtype.str,a.shape,a.tobytes('C')
def compare(x,y):
 a,b=stamp(x),stamp(y)
 return dict(dtype=a[0]!=b[0],shape=a[1]!=b[1],content=a[2]!=b[2])
def inspect_first(m,P,w,i,h,p):
 z=w.hist
 out={}
 x,y=z['picks'],h['path']
 g,r=z['predicted_gain_mm'],h['gain']
 if w.L:
  out['picks']=compare(x,y)
  out['gain']=compare(g,r)
  if not all(np.asarray(a).shape==(5,) for a in (x,y,g,r)):return out
  if not all(np.asarray(a).dtype.str=='<i8' for a in (x,y)) or not all(np.asarray(a).dtype.str=='<f8' for a in (g,r)):return out
  out['gain_nonfinite']=not (bool(np.isfinite(g).all()) and bool(np.isfinite(r).all()))
  out['gain_numeric']=bool(np.any(g!=r))
  out['gain_direction']=(bool(np.any(g<r)),bool(np.any(g>r)))
  out['gain_changed_steps']=tuple(bool(q) for q in g!=r)
  out['threshold_side']=tuple(bool(q) for q in ((g>h['tau'])!=(r>h['tau'])))
  old=m.M.prefix(x,5);new=m.M.prefix(y,5)
  out['stop_step']=len(old)!=len(new)
  out['order_only']=old!=new and sorted(old)==sorted(new)
  out['membership']=sorted(old)!=sorted(new)
  if any(q>=w.L*14 for q in old+new):out['invalid_index']=True;return out
 else:
  old=new=[]
  out['padding']=not (bool(np.all(x==-1)) and bool(np.isnan(g).all()))
 out['n6_acted']=bool(z['n6_acted']!=h['n6_on'])
 out['s_rows']=tuple(z['s_rows'])!=tuple(h['rows'][1])
 out['prior_tau_known']=False
 out['per_k']={}
 shift=m.W.shifted
 baseline=p['d'].baseline[i]
 native=p['d'].native[i]
 n6=baseline-np.where(h['n6_on'],h['step'],0.)
 out['N6_output']=compare(z['final']['N6'],n6)
 swaps=np.flatnonzero(w.kind==m.C.A_REP)
 historical={}
 for k in P.KS:
  if z['acted_'+str(k)] and len(old[:k])>1:
   key=m.W.swap_key(old[:k],w.L)
   val=z['action_top1_'+str(k)]
   if stamp(historical.setdefault(key,val))!=stamp(val):out['duplicate_key_conflict']=True
 for k in P.KS:
  acted=bool(z['acted_'+str(k)])
  rows=tuple(h['rows'][k])
  histkey=m.W.swap_key(old[:k],w.L) if acted else None
  rec=dict(acted=acted!=bool(rows),key=histkey!=h['keys'][k],
   path_rows=tuple(int(swaps[q]) for q in old[:k] if acted)!=rows,
   historical_gate=acted!=bool(w.L and np.isfinite(g[k-1]) and g[k-1]>h['tau']),
   rebuilt_gate=bool(rows)!=bool(w.L and np.isfinite(r[k-1]) and r[k-1]>h['tau']))
  out['per_k'][k]=rec
  if rows:
   val=(np.asarray(p['menus'][i][0][rows[0]],np.float64) if len(rows)==1 else historical.get(h['keys'][k]))
   if val is None or (len(rows)>1 and out.get('duplicate_key_conflict')):
    rec['unavailable']=True
    continue
   if acted:rec['top']=compare(z['action_top1_'+str(k)],val)
   result=shift(baseline,native,val)
  else:result=baseline
  rec['final']=compare(z['final']['S' if k==1 else k],result)
  rec['output']=compare(z['output_'+str(k)],result)
 return out
def strict(m,P,w,i,h,p,private):
 try:
  matched=P.anchor(w,i,h,p)
  if sorted(matched)!=p['d'].need(i):raise ValueError('keys')
  H=P.finish(m,p,i,h,matched)
  if set(H)!=set(w.hist['final']) or any(stamp(H[k])!=stamp(w.hist['final'][k]) for k in H):raise ValueError('final')
  if stamp(H['S'])!=stamp(w.hist['output_1']):raise ValueError('S')
  return matched,H
 except Exception:
  try:private(inspect_first(m,P,w,i,h,p))
  except Exception:pass
  raise
