"""CL1166. PC receipt audit only. Do not initiate any connection."""
import json,csv,sys,re,hashlib,datetime
from pathlib import Path
q=Path(__file__).resolve().parent
d=q/'records'
t=q.parents[2]
root=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def digest(b):return hashlib.sha256(b).hexdigest()
def check(label,got,expected):
 print(label,'observed',got,'expected',expected)
 if got!=expected:raise ValueError(label)
def out(n):return (d/n).open('xb')
def main():
 print('PC',datetime.datetime.now().astimezone().isoformat())
 text=(d/'foreground66.txt').read_text('utf8')
 stamps=(d/'time66.txt').read_text('utf8').splitlines()
 print('time',stamps)
 lock=json.loads((d/'reserved60_subset.json').read_bytes())
 for name,h in zip(['compare60.py','start60.py','wait60.py','decision60.json'],lock['scripts']+[lock['pin']]):
  check(name,digest((q/name).read_bytes()),h)
 for name,h in [('pre66.sh','0a60e7381b8ded3677cace04b69a96fe3c343bbb3e86cdbd139eccc866fadb1a'),('local66.py','a574b019727e1175f37b930db805abb04af985075f312a87bae22a6156cd114f')]:
  check(name,digest((q/name).read_bytes()),h)
 calls=[('7669',q/'pre66.sh')]
 script=None
 for line in text.splitlines():
  a=re.match(r'^(?:SENDING )?((?:transfer41_(?:approved60|identity60)|live_\d+)\.sh) ',line)
  if a:script=d/a[1]
  m=re.match(r'^\[ssh_log\] #(\d+) host=10\.4\.42\.243 rc=(\S+)',line)
  if m:
   assert script
   calls.append((m[1],script));script=None
 print('unreceipted',script)
 logs=[];stats=[];samples=[];verdict=[];waits=0
 for num,p in calls:
  folder=root/(num+'_10.4.42.243')
  b=(folder/'meta.json').read_bytes();m=json.loads(b)
  assert m['n']==int(num) and m['host']=='10.4.42.243'
  entry=['P1' if num=='7669' else 'P2',num,str(p.relative_to(t)),str(folder.relative_to(t)),m['start'],m['end'],m['rc'],digest(b)]
  for k in ('request','stderr','stdout'):
   raw=(folder/(k+'.txt')).read_bytes()
   if k=='request':
    raw=raw.replace(b'\r\n',b'\n')
    assert digest(raw)==digest(p.read_bytes())
   assert digest(raw)==m[k+'_sha256']
   entry.extend(['1-'+str(len(raw.splitlines())) if raw else 'empty',digest(raw)])
  logs.append(entry)
  if num=='7669':
   with out('pre66_raw.txt') as f:f.write(raw)
   lines=raw.decode().splitlines()
   print('preflight',lines)
   check('one target',[x for x in lines if x.startswith('GPU-')],['GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb, 21878'])
   check('absent',[x for x in lines if x.startswith('ABSENT ')],['ABSENT '+n for n in ('compare60.py','start60.py','loaded51.tsv','decision60.json','comparison60')])
   check('08','NDPNet08 matching PIDs []' in lines,True)
   continue
  for line in raw.splitlines(keepends=True):
   if line.startswith(b'CL1160 WAIT'):waits+=1
   if line.startswith(b'{"time":') and b'"free":' in line:samples.append(json.loads(line))
   if re.match(rb'^2026100[678] [AB] \{',line):stats.append(line)
   if line.startswith(b'SUBSET60 '):verdict.append(line)
  if stats:print('stats or final receipt',num,m['start'],m['end'],m['rc'])
 with (d/'ssh66.tsv').open('x',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow('role n script log start end rc meta_sha req_lines req_sha_LF stderr_lines stderr_sha stdout_lines stdout_sha'.split());w.writerows(logs)
 print('calls',len(logs),'nonzero',[x[1] for x in logs if x[6]!=0],'waits',waits,'samples',len(samples))
 if samples:print('free MiB min,max,last',min(x['free'] for x in samples),max(x['free'] for x in samples),samples[-1]['free'],'threshold',28668)
 print('stats',len(stats),'expected on success',6,'decision',verdict,'PC',[x for x in text.splitlines() if x.startswith('SUBSET ONLY')])
 with out('blocks66.txt') as f:f.writelines(stats+verdict)
 if len(stamps)<3 or 'rc=0' not in stamps:return
 import compare60 as c
 reports={}
 for line in stats:
  seed,phase,data=line.decode().split(' ',2)
  v=json.loads(data)
  reports[phase,seed]=v
  for kind,b in v.items():print(seed,phase,kind,b['windows'],b['bit_equal'],b['metrics'])
 check('six',len(stats),6)
 clean=c.subset_ok(reports)
 check('verdict',[l.decode().strip() for l in verdict],['SUBSET60 '+str(int(clean))])
 check('PC conclusion',('SUBSET ONLY '+str(int(clean))+' identity private_required share False') in text,True)
 print('same_host',all(v['same_host']['bit_equal'] for (p,s),v in reports.items() if p=='B'),'reference',all(v['reference']['bit_equal'] for v in reports.values()))
if __name__=='__main__':main()
