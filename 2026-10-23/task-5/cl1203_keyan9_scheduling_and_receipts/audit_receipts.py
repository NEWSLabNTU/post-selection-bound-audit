"""CL1203. Metadata, hashes and logged timings only."""
from pathlib import Path
import hashlib, json, re
P=Path
def read(p):return P(p).read_text(encoding='utf-8-sig')
def digest(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def obj(p):return json.loads(read(p))
def checkdoc(path,sha):
    p=P(path)
    r=p.with_name('CLAIMS_'+p.stem+'.txt')
    assert digest(p)==sha and read(r).rstrip().endswith('RESULT: PASS'),p
    print('DOC',p.name,sha,'PASS')
for a in [["cl436_womd_reader_implementation\\k31_cl1027\\cl1194_ctrain\\INPUTS_TRAIN_CL1194_r3.md","fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a"],["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\cl1169_export\\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md","c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786"],["wayformer_posttraining_ports\\policy31\\cl1134_xhost\\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md","2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\ndp_n1zero118\\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md","2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1187_n2_06_243\\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md","40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd"],["cl829_mtr_formal_training_entry\\exec\\cl1191_run\\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md","d7d0f26c0303c315b7d4f22892834354aebd945edbe4b085b6af639aeb3330e7"],["cl1202_proposal_dense_noise_baseline_118\\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md","b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788"]]:checkdoc(*a)
ssh=P('cl131_post_seed2_tools/phase_b/ssh_log')
t=read('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/final/TABLE_DIGESTS_01.txt').splitlines()[1:19]
src={k:h for h,k in [s.split() for s in t]}
c=ssh/'8443_10.4.42.241'
got=re.findall(r'^SHA256 (\S+) expected (\w+) observed (\w+)',read(c/'stdout.txt'),re.M)
assert obj(c/'meta.json')['rc']==0 and len(got)==19 and all(a==b for k,a,b in got)
assert got[0][0]=='LANDED_CL1192.json' and got[0][1]=='32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97'
assert len(src)==18 and {k:b for k,a,b in got[1:]}==src
print('CTRAIN 18/18 identity verified, receipt digest',got[0][1])
e=P(r'cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md').parent
v=obj(e/'VERIFIED.json')
l=obj(e/'LANDED_CL1169.json')
end=read(e/'records/final_log.txt')
arr=read(e/'records/landed.txt')
assert l['verified'] and l['files']==v and [d['seed'] for d in v]==[20261006,20261007,20261008]
assert [json.loads(z) for z in re.findall(r' SEED_PASS (\{.*\})',end)]==v
assert 'EXPORT_PASS '+digest(e/'VERIFIED.json') in end and digest(e/'LANDED_CL1169.json') in arr
files={}
for d in v:
    m=e/d['manifest']
    assert m.stat().st_size==d['manifest_bytes'] and digest(m)==d['manifest_sha256']
    doc=obj(m)
    assert all(d[k]==doc[k] for k in ['file','seed','bytes','sha256'])
    ws=doc['windows']
    assert len(ws)==len({w['window_id'] for w in ws})==doc['verified_windows']==5858
    n=0
    for w in ws:
        assert w['first']==n
        n+=w['rows']
    assert n==3299254 and n*2933==d['bytes']
    print('NDP',d['seed'],len(ws),n,d['bytes'])
    files[d['file']]=(d['bytes'],d['sha256'])
    files[d['manifest']]=(d['manifest_bytes'],d['manifest_sha256'])
rows=[json.loads(z) for z in arr.splitlines() if z.startswith('{"file":')]
assert len(rows)==len(files)==6
for r in rows:
    assert r['observed']==r['expected'] and r['bytes']==r['transferred'] and files.pop(r['file'])==(r['bytes'],r['observed'])
print('ARRIVED',len(rows),sum(r['bytes'] for r in rows),'bytes, payload unopened')
c=ssh/'7796_10.4.42.243'
s=read(c/'stdout.txt')
assert obj(c/'meta.json')['rc']==0 and s.rstrip().endswith('SUBSET60 0\nCL1160 COMPLETE')
pairs=re.findall(r'^(2026100[678]) ([AB]) (\{.*\})$',s,re.M)
assert len(pairs)==len({(i,j) for i,j,z in pairs})==6
for i,j,z in pairs:
    y=json.loads(z)
    a=y['reference']
    b=a['metrics']
    assert a['windows']==31 and a['bit_equal'] is False and b['different_rows']==54354 and b['top1_changed']==0
    if j=='B': assert y['same_host']['bit_equal'] and not y['same_host']['metrics']['different_rows']
    print('WF',i,j,b['different_rows'],b['top1_changed'],b['max_abs_xy_m'],y.get('same_host',{}).get('bit_equal'))
r=P('cl788_wayformer_ledger_stage_b/records')
g6=obj(r/'s20261006_formal_first_readback/formal_gpu.json')
g7=obj(r/'S07_FORMAL_AVAILABLE_BINDINGS_20261205.json')['formal_step']['gpu']
g8=json.loads(re.search(r'FULL02_STEP_END (\{.*\})',read(r/'S08_STATUS_20261205_03_RAW.txt'))[1])['gpu']
t=[g['wall_seconds'] for g in (g6,g7,g8)]
print('PROXY',t,'4817 / 2915',sum(t)*4817/2915/3600,'hours')
print('RESULT PASS')
