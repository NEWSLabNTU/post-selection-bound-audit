set -eu
date -Is
/usr/bin/python3 -IBS - 07B 654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46 <<'AGG'
"""Only closed administrative aggregates, never a model, prediction or private projection."""
import json,os,hashlib,sys,math,socket
from pathlib import Path
def need(v):
 if not v:raise ValueError('aggregate integrity')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid() and p.stat().st_size<1024**2)
 return p.read_bytes()
def project(v,kind):
 c=v['census']
 need(v['release'] is False and (c['windows'],c['actions'])==(5858,3150786))
 counts=c['counts']; total=counts['all'];gaps=c['gap_F_C_maxdiff']
 need(c['columns']=='n winner ordered all64 flips reorder sets winner_same ordered_same all64_same_order all64_same_set all64_flip all64_order all64_set'.split())
 need(total[0]==3150786 and total[4]==len(gaps))
 need(all(len(z)==14 and all(type(n) is int and 0<=n<=z[0] for n in z) for z in counts.values()))
 for row in gaps:need(len(row)==3 and all(type(a) in (int,float) and math.isfinite(a) and 0<=a<=1 for a in row) and max(row[:2])<=2*row[2])
 segments=['segment.before','segment.at','segment.after'] if kind=='06' else ['segment.unknown']
 positions=['position.'+str(i) for i in range(128)]
 need(set(counts)==set(positions+segments+['all','full','tail']))
 for group in (segments,positions,['full','tail']):
  need([sum(counts[k][i] for k in group) for i in range(14)]==total)
 need(c['hold_N4']==bool(c['S0_replaceable_outside'] or c['outside_unique_max']))
 result={k:c[k] for k in ('windows','actions','replaceable_windows','unique_max_actions','outside','S0_outside','S0_replaceable_outside','outside_unique_max','hold_N4','columns','counts','gap_F_C_maxdiff')}
 if kind=='06':
  need(v['breaks']==[2979] and len(gaps)==3)
  result['breaks']=v['breaks']
 else:
  masks=v['masks']
  need(v['C_end']=='UNKNOWN' and v['C_exit']==1 and v['attempt']=='07B')
  need(len(masks)==7 and all(type(n) is int and n>=0 for n in masks))
  need([sum(n for mask,n in enumerate(masks,1) if mask&bit) for bit in (1,2,4)]==total[1:4])
  result.update(masks=masks,union=sum(masks),C_exit=1,C_end='UNKNOWN')
 return result
def collect(kind,expected):
 host='newslab-server-241' if kind=='06' else 'newslab-server139'
 need(socket.gethostname()==host and kind in ('06','07B'))
 h=Path('/home/thsxw')
 job=h/('MT_CL1330_'+kind)
 dest=h/('cl1286_mtr06_gpu0.CL1330' if kind=='06' else 'MT139-CL1311-07-a01.CL1330_07B')
 auth='233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11' if kind=='06' else 'a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e'
 need(not os.path.lexists(dest/'HOLD') and read(job/'EXIT')==b'0\n')
 need(sha(read(dest/'START'))==sha(read(job/'authority.json'))==auth)
 need(read(job/'receipt').splitlines()[-1]==('SEALED '+kind+' '+expected).encode())
 raw=read(dest/('CAUSE' if kind=='06' else 'SUPPLEMENT'))
 need(sha(raw)==expected)
 z=json.loads(raw)
 need(z['authority']==auth)
 print(json.dumps(dict(receipt=expected,aggregate=project(z,kind)),sort_keys=True,separators=(',',':')))
if __name__=='__main__':collect(*sys.argv[1:])
AGG
date -Is
