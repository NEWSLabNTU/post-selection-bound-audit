"""Use only previously released summaries, source texts and frozen code. No label access."""
from pathlib import Path
import json,hashlib,math,sys,re,itertools,zipfile
out=Path(__file__).resolve().parent
t=out.parent
h=t/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
name='registered/difficulty.json'
digest=lambda b:hashlib.sha256(b).hexdigest()
body=(h/'summaries'/name).read_bytes()
assert digest(body)+' *'+name in (h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
d=json.loads(body)
L=['L=1-26','L=27-52','L>=53']
seeds=['20261006','20261007','20261008']
lines=[]
def stat(*x):lines.append(' '.join(map(str,x)))
def get(panel,s,q,j):
 c=d[panel][s]['cells']['Q%d|'%q+L[j]]; n=c['counts']['windows']; a=c['counts']['days']
 assert n>=30 and a>=5
 def u(v):
  assert v['windows']==n and v['days']==a and v['recordings']==a
  return v['value']
 J,H,B,N,W=[u(c[k]) for k in ('J_native','H_native','C-med - S0','N6 - C-med','S - N6')]
 rs,rn=[u(c[a+'_rate']['day_equal']) for a in ('S','N6')]
 S=N+W
 assert J>0 and 0<=H<=J
 if not rs:assert abs(S)<1e-10
 return dict(n=n,days=a,J=J,H=H,R=H/J,B=B,S=0. if not rs else S,N=N,W=W,Sn=B+S,Nn=B+N,rS=rs,rN=rn,yS=S/rs if rs else float('nan'),yN=N/rn if rn else float('nan'))
stat('Python',sys.version.split()[0],'source',digest(body))
rows=[]
for panel in ('actual_J','P_diff'):
 tt={(s,q):[get(panel,s,q,j) for j in range(3)] for s in seeds for q in range(1,6)}
 stat(panel,'counts of 15 comparisons L high vs low. 0 treated explicitly.')
 for k in ['S','N','W','B','Sn','Nn','yS','yN','R','H']:
  xs=[(a[k],b[k],c[k]) for a,b,c in tt.values() if all(math.isfinite(o[k]) for o in [a,b,c])]
  stat(k,'eligible',len(xs),'|high|>|low|',sum(abs(c)>abs(a) for a,b,c in xs),'and strict same sign',sum(a*c>0 and abs(c)>abs(a) for a,b,c in xs),'and strict monotone magnitude with sign',sum(a*b>0 and b*c>0 and abs(c)>abs(b)>abs(a) for a,b,c in xs),'high>low',sum(c>a for a,b,c in xs),'monotone up',sum(c>b>a for a,b,c in xs))
 for (s,q),group in tt.items():
  a,b,c=group
  changes=[c[k]-a[k] for k in ('J','H','S','N','W','B','Sn','Nn')]
  f=[]
  for k in ('S','N'):
   delta_rate=(c['r'+k]-a['r'+k])*(c['y'+k]+a['y'+k])/2
   delta_y=(c['y'+k]-a['y'+k])*(c['r'+k]+a['r'+k])/2
   if math.isfinite(delta_rate): assert abs(delta_rate+delta_y-(c[k]-a[k]))<1e-10
   f.extend([delta_rate,delta_y])
  if panel=='actual_J':
   stat(s[-2:],q,'S lo-mid-hi',*(round(r['S'],3) for r in group),'N lo-hi',round(a['N'],3),round(c['N'],3),'delta W2',round(changes[4],3),'delta (S-native)',round(changes[6],3),'delta rate/return',*(round(x,3) for x in f[:2]))
  for i,g in enumerate(group):rows.append([panel,s,q,L[i],*g.values(),*changes,*f])
hdr='panel seed quintile L'.split()+list(rows and group[0])+['high_low_'+s for s in ['J','H','S','N','W','B','Sn','Nn','S_rate_part','S_y_part','N_rate_part','N_y_part']]
def write(fn,x):
 data=(x+'\n').encode('utf8');path=out/fn
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 print(fn,digest(data))
write('CELLS.tsv','\n'.join('\t'.join('NA' if isinstance(i,float) and not math.isfinite(i) else str(i) for i in row) for row in [hdr]+rows))
cl155=(t/'cl155_seed2_posthoc_analyses/REPORT_CL155.md').read_text(encoding='utf-8-sig').splitlines()
H,W=zip(*[[float(v.strip()) for v in cl155[i-1].strip('|').split('|')[-2:]] for i in (88,93,94)])
stat('CL155 H and W',H,W,'delta 1-32,32-all',*(round(v,4) for v in [H[1]-H[0],H[2]-H[1],W[1]-W[0],W[2]-W[1]]))
cl197=(t/'cl197_womd_probe_stage1/NUMERIC_TABLES_CL197.md').read_text(encoding='utf-8-sig').splitlines()
for j in range(2):
 u,v,w,x,y=[float(cl197[i-1].strip('|').split('|')[1+j].strip().split()[0]) for i in (37,39,40,41,42)]
 assert abs(v-u-w)<1e-5 and abs(x-v-y)<1e-5
 stat('CL197',seeds[j+1],u,v,x,'increments',w,y,'retention',v/x,'increment share',w/(x-u))
# A counterexample. Same 32 extra options embedded at every J. Same chosen output in every cell.
# Along x, y = actual, C shift 0, S movement varying ONLY by exogenous case mix.
for truth in (0.,100.):
 for shift in (5.,10.):
  gain=abs(truth)-abs(truth-shift)
  stat('fixed scalar shift illustration y,a,g',truth,shift,gain)
# Static binding, not a receipt from the private output store.
wf=t/'cl1328_keyan10/wf';z=wf/'cpu28/wf24/WF21_tree.zip'
fz=(wf/'freeze28.json').read_text(encoding='utf-8-sig')
assert json.loads(fz)['A']['zip_sha256']==digest(z.read_bytes())
with zipfile.ZipFile(z) as ar:
 files=[n for n in ar.namelist() if not n.endswith('/')]
 assert len(files)==81
 for fn in ['readers39/items18_k31.py','readers39/statistics_core.py','readers39/native.py','parent.py','output.py']:
  blob=ar.read('wf16/'+fn)
  assert digest(blob) in fz
  stat(fn,digest(blob))
  for i,x in enumerate(blob.decode().splitlines(),1):
   if any(r in x for r in ['row.update(SC.candidate_alignment','lib.items.window_row_items18','stats=lib.items.cl197_bootstrap','frozen[s]=release_stats','CORE_PRIVATE.json',"for tag in ('mean'",'U32_minus_U1']):stat(i,x.strip())
write('CHECKS.txt','\n'.join(lines))
