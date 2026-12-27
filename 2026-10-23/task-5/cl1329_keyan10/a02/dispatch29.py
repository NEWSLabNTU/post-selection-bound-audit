"""Build one authenticated Research 10 dispatch. No HP data or PC registration."""
from pathlib import Path
import sys,hashlib,json,base64,time,os
D=Path('cl1329_keyan10/a02')
R=Path('cl1329_hp_origin/a02')
A=Path('cl131_post_seed2_tools/phase_b/ssh_log')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def need(x):
 if not x:raise RuntimeError('retain records')
def read(n):
 p=A/(str(n)+'_10.4.42.241')
 a=(p/'stdout.txt').read_bytes()
 m=json.loads((p/'meta.json').read_bytes())
 need(m['host']=='10.4.42.241' and m['rc']==0 and m['stdout_sha256']==sha(a))
 return a
def build():
 b={k:(D/k).read_bytes() for k in ('schedule29.py','parent29.py','receive29.py')}
 b.update({k:(R/k).read_bytes() for k in ('origin29.py','inputs29.py','holder29.json','offer29.json','device29_r2.json','inputs_evidence29_r2.json','environment29_r2.json')})
 b.update({'FILES.tsv':(D/'hp29/FILES.tsv').read_bytes(),'a01':read(9715),'a02':read(9820)})
 pins={'FILES.tsv':'c56f9aa4545049d1936de49634dc053da1f90db2733b7486a7c5172b7b77bedf',
 'parent29.py':'af2eb19f6ca6fa159c7a03c0d97f3ffde9d6aa1da1f5daa591c5adb9dfb7d3ea',
 'schedule29.py':'671bc20c73737b052b8496df59cc47f9203b1f438aa01f6f25097f87fb2ad1fd',
 'holder29.json':'4c090037667771b67c6c705fe5e443190bc8a9410755b7039b760cafaafff8f1',
 'origin29.py':'52f60c6fe09320055ffab8a1383fc3a3d7f85eb549c0856f6b936258a4d40eac',
 'inputs29.py':'84d82ab979ff4bcf58ec4afcc1513c570b4b775af31aa7c858f88262d11ecea4',
 'receive29.py':'d561c25c6f677efe9c624c1e28d52bff8070add7f783c269dd520878d112daba'}
 for k,v in pins.items():need(sha(b[k])==v)
 h=json.loads(b['holder29.json'])
 o=json.loads(b['offer29.json'])
 need(sha(b['offer29.json'])==h['offer'] and [sha(b[n]) for n in ('a01','a02')]==o['k6_originals'])
 need(h['known_reported_source_conflicts']==0 and o['admin9833']==sha(read(9833)))
 for k,n in zip(('device','environment','inputs'),('device29','environment29','inputs_evidence29')):
  row=b[n+'_r2.json']
  need(sha(row)==h['common'][k] and json.loads(row)['ruling']==o['ruling'])
 need(sha(read(9834))==json.loads(b['device29_r2.json'])['admin9834'])
 v=sha(Path('cl1329_hp_combo/a02/review29.txt').read_bytes())
 need(v==sys.argv[1])
 b['OWNER.txt']=(D/'OWNER.txt').read_bytes()
 need(sha(b['OWNER.txt'])==h['successor_approval']=='9f5e73d2ebd198fa44fd2928f441e83c505556c04e8905869730ae65604497a3')
 need(sha(read(9840))==h['predecessor_failure']=='b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8')
 need(b'guest hello ack ok' in read(9841))
 installed=read(int(sys.argv[2]))
 need(installed.splitlines()[0].decode().endswith(pins['FILES.tsv']) and installed.splitlines()[1:]==b['FILES.tsv'].splitlines())
 need(sha((D/'one29.src').read_bytes())=='23c858a67d2ac93574708fa4d7a979e156a8c68c8ea1b3728949206ea16983da')
 need(sha(Path('cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md').read_bytes())==o['ruling'])
 t=time.time_ns()
 flags='mtr06_resource_clear gpu0_released complete_lifetime available_inodes descriptor_capacity private_output original_identity trusted_imports isolation_ready readonly_sharing weights_deferred external_custody effective_limits peak_bounds_supported no_unresolved_attempt'.split()
 d=dict(successor=h['successor_approval'],failure=h['predecessor_failure'],predecessor_outer=sha(read(9836)),predecessor_guest=sha(read(9837)),empty_handshake=sha(read(9841)),authority=o['authority'],admit='HP07-a02',run='HP07-a02',holder=h['holder'],boot=o['boot'],
    valid_from=t-60*10**9,issue_by=t+1800*10**9,valid_until=t+74*3600*10**9,ruling=o['ruling'],
    runtime=h['common']['environment'],domain=sha(installed),source_conflicts=h['known_reported_source_conflicts'],
    controls=dict.fromkeys(flags,True),evidence=dict(technical_review=v,origin_admission=pins['holder29.json'],original_domain=json.loads(b['inputs_evidence29_r2.json'])['bound']),
    disk_extra=dict(shared_and_placement=2**40,receipts_and_admin=2**30),disk_remaining=dict(project_after_all_costs=4*2**30),
    scope='Research 10 sole authority, HP07-a02 on 241, no Q6. Conditional on both live checks, original isolation, terminal handback, restricted output and existing per-source verification. Receiver independent of holder under shared UID.',
    schedule='One HP assignment. 72h plus 1h entry from server admission. Exclude all new K6, WF, MTR and other competing project production to Registry.close. No external GPU booking. No preemption. Original and CL253 undertake zero other incremental work.',
    assessment='108 GiB job allocation incl 8 GiB added to 30 GiB operating budget, another 4 GiB shared growth apart from current use. 27 GiB GPU net incl reserve. Private project net disk capped 4 GiB after 1 TiB shared reserve, 1 GiB metadata and exclusive slot fragment. Endpoint, namespace, process and runtime checks remain mandatory.',
    findings='MTR science pending. Matched device, driver, separate authorized inputs, no known reported source conflicts or linked fault, original HP runtime. Kernel fault history unavailable. No assertion of zero Xid. Recheck actual loads.')
 b['decision.json']=wire(d)
 b['files.json']=wire({k:sha(v) for k,v in b.items()})
 return b
if __name__=='__main__':
 b=build()
 for k in ('decision.json','files.json'):
  with (D/k).open('xb') as f:f.write(b[k])
 src=(D/'one29.src').read_text(encoding='utf-8')
 for name,value in [('FILES',sha(b['files.json'])),('PARENT',sha(b['parent29.py'])),('DATA',base64.b64encode(wire({k:base64.b64encode(v).decode() for k,v in b.items()})).decode())]:
  src=src.replace('@'+name+'@',value)
 with (D/'one29.sh').open('xb') as f:f.write(src.encode())
 print('HP07',sha(b['decision.json']),sha(b['files.json']),sha(src.encode()))
