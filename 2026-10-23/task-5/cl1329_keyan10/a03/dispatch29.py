"""Build one authenticated Research 10 dispatch. No HP data or PC registration."""
from pathlib import Path
import sys,hashlib,json,base64,time,os
D=Path('cl1329_keyan10/a03')
R=Path('cl1329_hp_origin/a03')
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
 pins={'FILES.tsv':'67caa4a0f5cf95b4bd426c15bab0459e03794a97afd8c7630348b30786b7bf0a',
 'parent29.py':'63457bb4814bd355afb05a4cf5d70e5b0cc85cb633c7016425ef5cda11f10b34',
 'schedule29.py':'6bdb25931aa0a6ad6f6e8986eaffeb328924e7e10501b8af0e8dbc96c657a7c2',
 'holder29.json':'319cd247516446723e2cbfcff6e541b27b62f086bb69e8acec7930161c525425',
 'origin29.py':'b4d6dd3d19188d1ea74b4a7e6d893da32084b797657e30c8bc115536e05be841',
 'inputs29.py':'cb3cbf1485dba292f16ded5e27e2ee26c3562f6d06c02b695c8c001709c7ad11',
 'receive29.py':'5f72b1d6ea5c1486ca59bc8d8a5f3daa8080faef84249319e95e70c037d506ba'}
 for k,v in pins.items():need(sha(b[k])==v)
 h=json.loads(b['holder29.json'])
 o=json.loads(b['offer29.json'])
 need(sha(b['offer29.json'])==h['offer'] and [sha(b[n]) for n in ('a01','a02')]==o['k6_originals'])
 need(h['known_reported_source_conflicts']==0 and o['admin9833']==sha(read(9833)))
 for k,n in zip(('device','environment','inputs'),('device29','environment29','inputs_evidence29')):
  row=b[n+'_r2.json']
  need(sha(row)==h['common'][k] and json.loads(row)['ruling']==o['ruling'])
 need(sha(read(9834))==json.loads(b['device29_r2.json'])['admin9834'])
 v=sha(Path('cl1329_hp_combo/a03/review29.txt').read_bytes())
 need(v==sys.argv[1])
 b['OWNER.txt']=(D/'OWNER.txt').read_bytes()
 need(sha(b['OWNER.txt'])==h['successor_approval']=='44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da')
 need(sha(read(9852))==h['predecessor_failure']=='15c0e421f59143e79c404468cd646ceea4c6b7dfa6f12e5b48176a09aaf2aaf4')
 chain=(R/'lock_chain03.json').read_bytes()
 need(sha(chain)==h['prior_lock_chain']=='a085199da438f78553417e5d9bc4af5a0aadb891a2cf0d08e63fcbee35cae8fa')
 prior=json.loads(chain)
 need(prior['approval']==sha(b['OWNER.txt']) and prior['terms']==sha((D.parent/'HP07_RECOVERY29_r2.md').read_bytes())==h['successor_terms'])
 need(all(sha(read(int(n)))==v for n,v in prior['prior_receipts'].items()))
 need(prior['prior']['HP07-a02']['counts']==json.loads(read(9852))['counts'])
 need(sha(read(9840))=='b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8')
 need(b'guest hello ack ok' in read(9841))
 installed=read(int(sys.argv[2]))
 need(installed.splitlines()[0].decode().endswith(pins['FILES.tsv']) and installed.splitlines()[1:]==b['FILES.tsv'].splitlines())
 need(sha((D/'one29.src').read_bytes())=='2cec2f83481997792dae5c9d6138e3383c7e01a45bd41859e8e4c146476d30f9')
 need(sha(Path('cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md').read_bytes())==o['ruling'])
 t=time.time_ns()
 flags='mtr06_resource_clear gpu0_released complete_lifetime available_inodes descriptor_capacity private_output original_identity trusted_imports isolation_ready readonly_sharing weights_deferred external_custody effective_limits peak_bounds_supported no_unresolved_attempt'.split()
 d=dict(successor=h['successor_approval'],failure=h['predecessor_failure'],prior_chain=sha(chain),predecessor_outer=sha(read(9851)),predecessor_guest=sha(read(9853)),empty_handshake=sha(read(9841)),authority=o['authority'],admit='HP07-a03',run='HP07-a03',holder=h['holder'],boot=o['boot'],
    valid_from=t-60*10**9,issue_by=t+1800*10**9,valid_until=t+74*3600*10**9,ruling=o['ruling'],
    runtime=h['common']['environment'],domain=sha(installed),source_conflicts=h['known_reported_source_conflicts'],
    controls=dict.fromkeys(flags,True),evidence=dict(technical_review=v,origin_admission=pins['holder29.json'],original_domain=json.loads(b['inputs_evidence29_r2.json'])['bound']),
    disk_extra=dict(shared_and_placement=2**40,receipts_and_admin=2**30),disk_remaining=dict(project_after_all_costs=4*2**30),
    scope='Research 10 sole authority, HP07-a03 on 241, no Q6. Conditional on both live checks, original isolation, terminal handback, restricted output and existing per-source verification. Receiver independent of holder under shared UID.',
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
