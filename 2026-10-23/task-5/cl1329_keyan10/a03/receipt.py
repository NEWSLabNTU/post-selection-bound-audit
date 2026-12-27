"""Build read-only a03 administrative reconciliation using previously authenticated logs."""
from pathlib import Path
import hashlib,sys,json,zipfile,io,csv
D=Path('cl1329_keyan10/a03')
def sha(b):return hashlib.sha256(b).hexdigest()
def make(n):
 s=(D.parent/'a02'/n).read_text()
 s=s.replace('HP07-a02','HP07-a03').replace('HP07_A02','HP07_A03').replace('pair1303_a02','pair1303_a03')
 return s.replace('b8ea984d0103c07906a20e35a8c2bfacf759cf04535571c96e133a643f58e9ab',sha((D/'files.json').read_bytes()))
def put(n,v):
 with (D/n).open('x',newline='\n') as f:f.write(v)
if len(sys.argv)==1:put('status29.sh',make('status29.sh').replace("'exit','pre_failure'):","'exit'):").replace("print('admin_stack',get(d/'diagnostic')[:1500].decode())","print('admin failure',exists(d/'diagnostic'))"))
else:
 d=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(sys.argv[1]+'_10.4.42.241')
 b=(d/'stdout.txt').read_bytes()
 meta=json.loads((d/'meta.json').read_bytes())
 assert meta['host']=='10.4.42.241' and meta['rc']==0 and sha(b)==meta['stdout_sha256']
 lines=b.decode().splitlines()
 def find(x):
  y,=[l[len(x):] for l in lines if l.startswith(x)]
  return y
 admin=json.loads(find('administrative '))
 assert find('slot_match ')=='True' and find('parent_exact ')=='True'
 pid=str(int(find('assignment ').split()[0]))
 guest=str(int(find('bound ns ').split()[-1]))
 plan=zipfile.ZipFile(D/'hp29/bound24_r2.zip').read('PLAN.tsv')
 rows=list(csv.DictReader(io.StringIO(plan.decode('utf-8-sig')),delimiter='\t'))
 fields=[(r['item'],r['phase'],r['historical_bindings'],int(r['members'])) for r in rows]
 assert len(fields)==18 and sha(json.dumps(fields,separators=(',',':')).encode())=='6bae2811b458d8d6ed84259321a0da20ff5b8ba7474a675ff9dad2436eff8df7'
 s=make('audit29.sh').replace('2373660',pid).replace('2373687',guest).replace('394c3c1755b5f1b2d80558b4abe174cb93201698a1158a5b3dd3970128414053',sha(plan)).replace('39da87332db3f41ec41969823d8b5d146c74e3365f4bb14425ce97d3295d6996','dedec23d01015aa782eb5dd22bd68ea4338f83c6c5902ca5d909bc6d2d9eee3f')
 for k,old in [('site','2ebb12eda8479508b0a4763a0ffb1e21c8adf41514294faf0ae7e6e6748d0b66'),('schedule','b6f763ac94297c90fd40426e5ea9243805089da3aa3acfcbd40b85db74436370'),('order','732c54fdd87c58bbf8499d7cf27c78e9cc63188eaa80dab4c70e7a8e6a5e832e')]:
  assert len(bytes.fromhex(admin[k]))==32
  s=s.replace(old,admin[k])
 put('audit29.sh',s)
