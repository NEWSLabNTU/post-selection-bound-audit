"""Build one authenticated Research 10 dispatch. No HP data or PC registration."""
from pathlib import Path
import sys,hashlib,json,base64,time,os
D=Path('cl1329_keyan10/a04')
R=Path('cl1329_hp_origin/a04')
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
 pins={'FILES.tsv': 'b58bf882c9f79a814a590afe705cd74ce7c945e4e2224c136f9668af3ebcaf5a', 'parent29.py': '9a1ce120558beb034daf528679268327f516514df0f1d031e51ef61c3dfca061', 'schedule29.py': '987826cda2c45fafee5edfc106fdfbeecee34da6a3ee26a1433435abb5059ef3', 'receive29.py': '6aae1ac73ea2db07022cd0446fc4ae4d79ad515a78bb8d517eec0be39b925059', 'holder29.json': '184bd144ca08ce9fe70f530a9ccf79d3e2976abb50c102790a4f4ca2b958814f', 'origin29.py': '0ec9ef3adceb8a5aa9a0fc3434f27c02968066017344f7549e6b38522ff6b541', 'inputs29.py': '9e28bc2ac85148173ea9d8c4334f87e85b151e146aac45f95ad29befb8899b3c'}
 for k,v in pins.items():need(sha(b[k])==v)
 h=json.loads(b['holder29.json'])
 o=json.loads(b['offer29.json'])
 need(sha(b['offer29.json'])==h['offer'] and [sha(b[n]) for n in ('a01','a02')]==o['k6_originals'])
 need(h['known_reported_source_conflicts']==0 and o['admin9833']==sha(read(9833)))
 for k,n in zip(('device','environment','inputs'),('device29','environment29','inputs_evidence29')):
  row=b[n+'_r2.json']
  need(sha(row)==h['common'][k] and json.loads(row)['ruling']==o['ruling'])
 need(sha(read(9834))==json.loads(b['device29_r2.json'])['admin9834'])
 v=sha(Path('cl1329_hp_combo/a04/review29.txt').read_bytes())
 need(v==sys.argv[1]=='1a668c953b7f5d9b0e62fde861ec5a11cd86e4c78fdc1d2f066c0df9c06d9466')
 b['OWNER.txt']=(D/'OWNER.txt').read_bytes()
 need(sha(b['OWNER.txt'])==h['successor_approval']=='991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada')
 need(sha(read(9861))==h['predecessor_failure']=='d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe')
 chain=(R/'lock_chain04.json').read_bytes()
 need(sha(chain)==h['prior_lock_chain']=='c8e937ce44d74333f6734ed04437745cf34d670dde4b71f7d069413190b53e30')
 prior=json.loads(chain)
 need(prior['approval']==sha(b['OWNER.txt']) and prior['terms']==sha((D.parent/'HP07_A03_DIAGNOSIS29_r4.md').read_bytes())==h['successor_terms'])
 need(all(sha(read(int(n)))==v for n,v in prior['prior_receipts'].items()))
 need(prior['prior']['HP07-a03']['counts']==json.loads(read(9861))['counts'])
 need(sha(read(9840))=='b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8')
 need(b'guest hello ack ok' in read(9841))
 installed=read(int(sys.argv[2]))
 need(installed.splitlines()[0].decode().endswith(pins['FILES.tsv']) and installed.splitlines()[1:]==b['FILES.tsv'].splitlines())
 need(sha((D/'one29.src').read_bytes())=='b4306595a3b2b05326662fc6294f2dc732c44dc2ad5b1c376cf4f32dd403f510')
 need(sha(Path('cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md').read_bytes())==o['ruling'])
 b['clearance']=(D/'PRIORITY.txt').read_bytes()
 need(sha(b['clearance'])==prior['priority']=='e3bb6ddf80112d2e70c24d79c10854616808652fa5e2a5ea7943845faff2aaef')
 need(prior['limits']==dict(H_already_each=2,H_this_run_each=1,H_total_each=3,weights_already_each=0,weights_total_each=1))
 hand=sha((D.parent/'HP07_A03_FAILED_HANDBACK29_r3.md').read_bytes())
 need(hand=='a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1')
 need(sha(read(9863))=='9008f59de72807b05a4be69b8d742c577c62baeff3ef9355d938ca2beaaa664c')
 need(sha(installed)=='7ddfbe21600c99b7deadfb3b9d31b0891badd3103aaf60003aa42a585212950f')
 t=time.time_ns()
 flags='mtr06_resource_clear gpu0_released complete_lifetime available_inodes descriptor_capacity private_output original_identity trusted_imports isolation_ready readonly_sharing weights_deferred external_custody effective_limits peak_bounds_supported no_unresolved_attempt'.split()
 d=dict(clearance=sha(b['clearance']),handback=hand,clearance_from=t-60*10**9,clearance_by=t+1800*10**9,precheck=sha(read(9863)),predecessor_reconciled=sha(read(9862)),successor=h['successor_approval'],failure=h['predecessor_failure'],prior_chain=sha(chain),predecessor_outer=sha(read(9860)),predecessor_guest=sha(read(9861)),empty_handshake=sha(read(9841)),authority=o['authority'],admit='HP07-a04',run='HP07-a04',holder=h['holder'],boot=o['boot'],
    valid_from=t-60*10**9,issue_by=t+1800*10**9,valid_until=t+74*3600*10**9,ruling=o['ruling'],
    runtime=h['common']['environment'],domain=sha(installed),source_conflicts=h['known_reported_source_conflicts'],
    controls=dict.fromkeys(flags,True),evidence=dict(technical_review=v,origin_admission=pins['holder29.json'],original_domain=json.loads(b['inputs_evidence29_r2.json'])['bound']),
    disk_extra=dict(shared_and_placement=2**40,receipts_and_admin=2**30),disk_remaining=dict(project_after_all_costs=4*2**30),
    scope='Research 10 sole authority, HP07-a04 on 241, no Q6. Conditional on both live checks, original isolation, terminal handback, restricted output and existing per-source verification. Receiver independent of holder under shared UID.',
    schedule='Owner priority over unstarted work, no separate acknowledgement claimed. One HP assignment. 72h plus 1h entry from server admission. Exclude all new K6, WF, MTR and other competing project production until actual handback on close or failure. No external GPU booking. No preemption. Original and CL253 undertake zero other incremental work.',
    assessment='108 GiB job allocation incl 8 GiB including 72 MiB OpenBLAS stacks added to 30 GiB operating budget, another 4 GiB shared growth apart from current use. 27 GiB GPU net incl reserve. Private project net disk capped 4 GiB after 1 TiB shared reserve, 1 GiB metadata and exclusive slot fragment. Endpoint, namespace, process and runtime checks remain mandatory.',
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
