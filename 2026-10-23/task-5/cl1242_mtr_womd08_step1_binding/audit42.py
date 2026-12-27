"""Local receipt check only. Preserve draw order including unbound windows."""
from pathlib import Path
import json,hashlib,csv
root=Path(__file__).resolve().parent
expected={"3":["cl829_mtr_formal_training_entry\\exec\\mtr_133_gap_20261211\\reserve_cl1067\\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv","c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506"],"4":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\s08_build_01\\pkg_241_s08\\formal_LEDGER_s08.jsonl","0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"],"7":["cl1242_mtr_womd08_step1_binding\\sample42.py","b549b730ffc09a0ae2b48da1b18884833e2049389e60ad24a83257e4a835ded1"],"8":["cl1242_mtr_womd08_step1_binding\\DRAW_CL1240.txt","99a65749e96c72f07bb013dd5a165f76f937ec2862a0761936a20cba176bdbad"],"9":["cl1242_mtr_womd08_step1_binding\\BIND_TARGETS_64.json","69c3dddd0ae45c5b7da5d7afa754b34a8daf8ebbe36335d54e56d78bb88332d7"],"10":["cl1242_mtr_womd08_step1_binding\\inventory42.sh","a3cdb87c3b942681a56ba1eb02a7bd151240f9a18fe014dc28af86e73fc4d6ed"],"11":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9125_10.4.42.241\\meta.json","e7b5febcab942fe7829870cd4819a6eea077b86fb0c36f58fc6ae075657e1e94"],"12":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9125_10.4.42.241\\stdout.txt","da4fba0684a9c2f029c23f5b8a0ab476493ef6bd582665cc5fa25bf7e0720269"],"17":["cl1234_mtr08_r_diagnostics\\SEG_VERIFIED_s08_4500_5250.json","f03ce24f550e395818f1f9453b4b8680a7b7ef15d0727fa7d31d86062f5dbe1e"],"18":["cl1234_mtr08_r_diagnostics\\SEG_VERIFIED_s08_5250_5858.json","9b30dd5de7e735f2bb8d2b468e2483f4f57d790a125ccf80f6b0b80e925e17f3"],"19":["cl1239_mtr_position_length_241\\CELLS_CL1239.txt","9fbabc4f239651a30cda33a45f9f975413d302aeee121d532ea6a1273ec42510"],"20":["cl1239_mtr_position_length_241\\REPORT_CL1239_POSITION_LENGTH.md","ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c"],"21":["cl1239_mtr_position_length_241\\position39.py","674aa740f951f47a0c95f952d099418d863bd74a352154b3f49d9f56d5923937"],"22":["cl1239_mtr_position_length_241\\CLAIMS_REPORT_CL1239_POSITION_LENGTH.txt","7c7cfb39961f157a305361e190ded7c8c6b631231a47e214e2c5b927e7a2e183"],"23":["cl1239_mtr_position_length_241\\INDEX_CL1237R2_1239_1241_20261215.txt","5e6d349468c0dbd3355f8cf504b3dfb39800572ec7a4655a5c10b0f1d1cea38a"],"25":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\copies\\139__s08_formal__HEADER.json","d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8"],"26":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\copies\\139__s08_formal__RUN_IDENTITY.json","4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce"]}
def data(n):
    f,h=expected[str(n)]
    b=(root.parent/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
def val(i): return json.loads(data(i))
for n in expected: data(n)
h=expected['21'][1].encode()
assert h in data(23) and h in data(22) and any(b'position39.py' in l and l.count(h)==2 and b'MATCH' in l for l in data(22).splitlines())
m=val(11)
assert m['rc']==0 and m['request_sha256']==expected['10'][1] and m['stdout_sha256']==expected['12'][1]
t,=[x for x in csv.DictReader(data(3).decode().splitlines(),delimiter='\t') if x['seed']=='20261008']
assert t['host']=='139' and t['LEDGER.jsonl_sha256']==expected['4'][1] and t['HEADER.json_sha256']==expected['25'][1] and t['RUN_IDENTITY.json_sha256']==expected['26'][1]
assert val(25)['batch_size']==128
d=val(9)
assert d['checkpoint']==val(26)['model']['checkpoint_sha256']==t['checkpoint_sha256']
lines=data(12).decode().splitlines()
assert all(l.split()[-2]==l.split()[-1] for l in lines if l.startswith('PIN '))
ranges=[]
for i in (17,18):
    g=val(i)
    assert g['checkpoint_sha256']==d['checkpoint'] and g['hosts']==['newslab-server-241']
    a,b=g['range']
    assert b-a==g['totals']['V_windows_bitwise_equal']==g['totals']['V_windows']
    ranges.extend(range(a,b))
assert ranges==list(range(4500,5858))
picked=d['selected']
obs=[l.split() for l in lines if l.startswith('WINDOW ')]
assert len(obs)==len(picked)==64
out=['CL1240 step 1 | read-only | #9125 | 241 | '+m['end'], 'formal manifest '+d['ledger'],'checkpoint '+d['checkpoint'],'position39.py '+h.decode()]
for status in ['N2_MATCH','NO_LOCAL_REFERENCE']:
    a=[]
    for p,r in zip(picked,obs):
        assert (p['ordinal'],p['formal_count'],p['rows'],p['sha256'])==(int(r[1]),int(r[2]),int(r[3]),r[5])
        assert r[4]==('N2_MATCH' if p['ordinal'] in ranges else 'NO_LOCAL_REFERENCE')
        if r[4]==status: a.append(p)
    out.append(status+' windows '+str(len(a))+' intended_calls '+str(sum(p['rows'] for p in a))+' by_draw_group '+','.join(str(sum(p['group']==g for p in a)) for g in range(3)))
    out.append('ordinals '+','.join(str(p['ordinal']) for p in a))
out += [l for l in lines if l.startswith(('COVERAGE','SUMMARY','HOLD_'))]
out += ['group ordinal L intended_calls reference_on_241']+['%d %d %d %d %s'%(p['group'],p['ordinal'],p['L'],p['rows'],r[4]) for p,r in zip(picked,obs)]
with (root/'BINDING_CL1240_STEP1.txt').open('xb') as f: f.write(('\n'.join(out)+'\n').encode())
print('\n'.join(out[:12]))
