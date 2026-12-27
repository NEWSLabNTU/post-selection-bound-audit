from freeze28 import *
import base64
from pack28 import package,builder,event
assert sys.flags.optimize==0
assert h(builder)=='78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb'
assert h(L/'pack28.py')=='f567f0017c07aa67633ce29a41956fd375ce87a587d71361dcadb05cb661c0ec'
assert h(R/'freeze28.json')=='f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6'
assert h(R/'timestamp28.json')=='077e91a743cc631f2e1b8888faf6d3a7846589ecae6b2ef7b4ee19b52f682435'
run=draft['scope']
op='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
start=time.time_ns()
until=start+12*3600*10**9
G=2**30
budget=dict(seconds=8*3600,memory=20*G,reserve=4*G,disk=20*G,inodes=18000,fd=256,other_disk=32*G,other_inodes=35000,other_ram=37*G)
# 33 GiB for K6 incremental, with 4 GiB other expansion on top of actual site occupancy.
slot=wire(dict(run=run,operator=op,from_ns=start,until_ns=until,budget=budget,authority=h(owner),
    exclusive='WF CPU until verified return; preserve HP07 peak exclusion; no new K6',
    live_check='other_ram covers 70 GiB less live unique bank allocation and anon plus 4 GiB',
    resource=h(q(7)),K6=sha(authenticated(9768)),MTR=sha(authenticated(9769))))
rec=h(d/'receive27.py');hand=h(d/'handler27.py')
scope=wire(dict(scope='WF_SUMMARY_ONLY',run=run,prepared=pin,manifest=man,receiver=rec,handler=hand,expiry_ns=until,
   first_read=h(owner),request=h(request),downstream_release=False,restriction='recipient27 only, no keys, rows or private tables'))
rev=[L/(s+'.txt') for s in ('review','grantreview','installreview','outerreview')]+[Z/(s+'pass.txt') for s in ('cpu','rec','issuer')]
assert all('PASS' in t(f) for f in rev)
reviews=wire({str(v.relative_to(T)):h(v) for v in rev})
walk=T/'cl1316_keyan10/work/rv16b.txt'
prior=T/'cl1323_keyan10/work/rvwf23.txt'
anchor=dict(owner_transfer=h(T/'cl1312_keyan10/OWNER_WF_DT_CL1312.txt'),transfer_exit=h(T/'cl1312_wf_a_site/WF-A-CL1312-a01/custody.json'),
   root39=code['admin/ADMIN39.tsv'],positive=h(T/'cl1313_keyan10/WF-PC-CL1313-a01/result.json'),reader=draft['A']['code'],
   transport=h(T/'cl1313_keyan10/work/WF_RECEIVED.txt'),O_readback='36eba3de75614485fbc3a8703498d2886a9b0dc42f587cdd31d85e15a956ac75')
assert all(x in t(builder) for x in anchor.values())
assert 'PASS' in t(walk) and 'PASS' in t(prior)
extras=wire(dict(walk=h(walk),adapter=h(prior),originals=anchor,full_39=h(q(6)),WFT=h(T/'cl1311_keyan10/WFTABLE_RECEIVED_CL1311.md'),
  reviewed=sha(reviews),owner=h(owner),assembly=h(builder),supervisor=h(event),pack=h(L/'pack28.py')))
proofs=dict(review=reviews,pc_off=(T/'cl1324_keyan10/PC_OFF_241.txt').read_bytes(),slot=slot,custody=extras,
  peaks=wire(dict(budget=budget,process_GiB=12,pc=h(Z/'cpupass.txt'),mtr=h(log(9769)),dense=h(log(9768)))),
  runtime=prep,operator=wire(dict(op=op,authority=h(owner),observation=h(log(9770,'meta.json')),operator_record=h(L/'oaccepted.txt'))),
  isolation=wire(dict(limit='wf16 verified same-pass aggregate only',private_tree=man,grant=h(owner),receiver=rec,review=h(Z/'recpass.txt'))),
  freeze=(R/'freeze28.json').read_bytes(),timestamp=(R/'timestamp28.json').read_bytes(),first_read=owner.read_bytes(),table_use=scope,final_admin=receipt)
evidence=dict(anchor,deployment=sha(prep),reader_review=h(Z/'cpupass.txt'),parent=hand,walk=h(walk),evidence=sha(extras),private_sink=rec,
 review=sha(reviews),isolation=sha(proofs['isolation']),final_freeze=sha(proofs['freeze']),owner_main=h(owner),owner_use=sha(scope))
settled=dict(operator_exit=json.loads(t(log(9770,'meta.json')))['rc'],exit_for='final_admin',C2_exit=None,verified_final=sha(receipt),
 layout=draft['provenance']['O_layout'][0],COORD_SIGNED=row('RECONCILED')['signed'],COORD_SETTLED=row('RECONCILED')['settled'],RETURN25=row('C2_EXCEPTION')['returned'])
assert len(evidence)==18 and all(len(v)==64 for v in evidence.values())
assert json.loads(proofs['freeze'])['ns']<json.loads(proofs['timestamp'])['ns']<start
# Coordinator's original limited disposition. Remaining current site predicates must pass before registration.
order=dict(decision='APPROVED_ONCE',review='PASS',issuer='server-241',host='newslab-server-241',owner=draft['provenance']['schedule'],
 op=op,run=run,exclusive=True,pc_disabled=True,downstream_release=False,manifest=man,reviewed_manifest=man,prepared=pin,
 C2_ruling=h(owner),receipt=anchor['O_readback'],handover='8c77ba0d12293da9584efc2e8014bcc961decceaaf12f04605c82fb1b356cb43',
 timestamp=sha(proofs['timestamp']),settled=settled,adjudicated_evidence=evidence,summary_use=sha(scope),from_ns=start,until_ns=until,
 freeze_ns=json.loads(proofs['freeze'])['ns'],timestamp_ns=json.loads(proofs['timestamp'])['ns'],effective_ns=start,
 freeze_terms=draft['A'],numbers=draft['A']['numbers'],budget=budget,proofs={k:sha(v) for k,v in proofs.items()},
 A=dict(decision='APPROVED',scope='freeze_three',record=evidence['final_freeze'],reads='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'),
 B=dict(decision='APPROVED',scope='first_read_W3_12b',record=h(owner),table_use=sha(scope),seeds=[20261006,20261007,20261008],attempt=1),
 accepted=dict(A=True,timestamp=True,B=True,all18=True,independent=True,isolation=True,unused=True,limits=True,restricted_output=True),
 checks=dict(owner_text=True,freeze_effective=True,positive=True,originals=True,eligibility_scope=True,independent=True,resources=True,
 isolation=True,sole_unused=True,private_custody=True,timing=True))
z=wire(dict(intent='SINGLE_WF_CPU_RECEIVE',order=order,scope=json.loads(scope),inputs={k:base64.b64encode(v).decode() for k,v in proofs.items()},
 builder=h(builder),handler=hand,receiver=rec,other=4*G,k6_closed=False))
put(R/'authorized28.json',z)
print('envelope',sha(z),'scope',sha(scope),'issued_on_server_only')
package(z,h(R/'authorized28.json'))
