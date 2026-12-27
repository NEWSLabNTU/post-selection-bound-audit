from pathlib import Path
import json,hashlib,sys
p=Path(__file__).resolve().parent
r=p/'records'
lines=(r/sys.argv[1]).read_text().splitlines()
assert any(l.startswith('JOB_END rc=0 ') for l in lines)
data={}
for tag in ['two','p1','p2']:
 i=next(i for i,l in enumerate(lines) if l.endswith('  '+tag+'.json'))
 b=lines[i+1].encode()
 assert hashlib.sha256(b).hexdigest()==lines[i][:64]
 data[tag]=json.loads(b)
 assert data[tag]['tag']==tag and data[tag]['exit']==0
 with (r/(tag+'.json')).open('xb') as f:f.write(b)
with (r/'MEASUREMENTS_139.tsv').open('x',newline='\n') as f:
 print((p.parent/'MEASUREMENTS_133.tsv').read_text().splitlines()[0],file=f)
 for name,tag,key in [('two vs formal S0','two','formal'),('two N1 vs own S0','two','N1_native'),('two N2 S0 vs own S0','two','N2_native'),('p1 vs formal S0','p1','formal'),('p2 vs formal S0','p2','formal'),('p2 vs p1','p2','repeat')]:
  v=data[tag][key]
  print(name,v['rows'],v['bitwise_equal'],len(v['choice']),v['max60'],v['max30'],v['score'],v['over1e3'],v['over1e5'],v['xy_equal'],v['scores_equal'],sep='\t',file=f)
