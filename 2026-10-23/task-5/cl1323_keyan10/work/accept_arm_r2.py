from c23 import *
sys.path.insert(0,str(P))
import paper23 as table
a=T/'cl1323_arm241'
pins=json.loads(t(a/'REQUEST_PINS.json'))
both=[]
for i,mode in ((9678,'launch'),(9679,'status')):
 x=src/f'{i}_10.4.42.241'
 m=json.loads(t(x/'meta.json'))
 assert m['rc']==0 and m['host']=='10.4.42.241' and m['n']==i
 assert (x/'request.txt').read_bytes()==(a/(mode+'_241.sh')).read_bytes().replace(b'\n',b'\r\n')
 assert m['request_sha256']==hashlib.sha256(t(x/'request.txt').encode('utf8')).hexdigest()==h(a/(mode+'_241.sh'))==pins['requests'][mode]['sha256']
 assert h(x/'stdout.txt')==m['stdout_sha256'] and h(x/'stderr.txt')==m['stderr_sha256'] and not t(x/'stderr.txt')
 both.append(json.loads(t(x/'stdout.txt')))
l,j=both
assert l['status']=='launched' and l['premark']==j['premark'] and j['status']==j['exit']['status']=='complete'
assert j['exit']['exit_code']==0 and j['hold'] is None
assert l['supervisor_pid']==j['supervisor']['pid']==j['exit']['supervisor_pid']
assert j['worker']['pid']==j['exit']['worker_pid']
assert j['premark']['worker_sha256']==h(a/'arm241.py')
assert [v['seed'] for v in j['reads']]==list(table.SEEDS)
for d,r in zip(j['premark']['inputs'],j['reads']):
 assert d['seed']==r['intent']['seed']==r['read']['seed']==r['seed']
 assert r['read']['sha256']==d['expected_sha256'] and r['read']['matches'] is True
 assert d['expected_sha256'] in t(cfgW) and d['path'] in t(cfgW)
raw={k:j[k] for k in ('W2_side_mm','gain_appendix_mm')}
assert hashlib.sha256((json.dumps(raw,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')).hexdigest()==j['exit']['aggregates_sha256']
rows=table.existing('ARM',raw)
assert len(rows)==4 and rows[-1][3]==1.20861750134694
out=P/'AUTOBOT_WOMD.tsv'
with out.open('x',encoding='utf8',newline='\n') as f:f.write(table.tsv(rows))
print(h(out),t(out))
