from pathlib import Path
import hashlib
r=Path(__file__).resolve().parent/'records'
s=r/'sums139'
sha=hashlib.sha256(s.read_bytes()).hexdigest()
log=r/'verify139.txt'
lines=log.read_text().splitlines()
rows=(r/'origin139.tsv').read_text().splitlines()
assert 'MATCH '+str(len(rows))+' '+sha in lines
assert s.read_text().splitlines()==[l.split('\t')[1]+'  '+l.split('\t')[0] for l in rows]
with (r/'CL1220_139_active.tsv').open('x',newline='\n') as out:
 print('host\trole\tsource\texpected_sha256\ttarget\tbefore\tat_use\tresult\trecord\tverification_time\toperator',file=out)
 for l in rows:
  k,h,src,b=l.split('\t')
  print('139','CL1201 section 3 diagnostic',src,h,k,b,h,'MATCH',log,lines[-1],'NDPNet executor',sep='\t',file=out)
print(len(rows),sha,lines[-1])
