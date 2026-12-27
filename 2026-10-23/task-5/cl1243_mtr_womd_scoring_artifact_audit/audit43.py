"""Index existing WOMD prediction receipts and identify synthetic lookalikes. No inference or fitting."""
import csv,hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent
pins={"1":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"2":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\SIGNATURE_B_WOMD.md","4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26"],"3":["cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md","083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932"],"4":["cl436_womd_reader_implementation\\k31_cl1027\\cl1152_pc\\STATUS_CL1152.md","167564a117b183d532cb5ce86f9411cad6dc1d6db2c84f61251aa9169d15506d"],"5":["cl436_womd_reader_implementation\\k31_cl1027\\cl1152_pc\\mtr\\paired_mtr.py","89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b"],"6":["cl436_womd_reader_implementation\\k31_cl1027\\cl1152_pc\\mtr\\records\\TEST.txt","bda7f1bf9cf32650b120663c25376bb5eae31b384430306b87eb520c73c6ab5b"],"7":["cl436_womd_reader_implementation\\k31_cl1027\\cl1114_h\\mtr\\M6.tsv","6d62ccdb7c19075e1172ea3cfc951a805ba9afd25c4bc68afeaa1e1d2e271035"],"8":["cl436_womd_reader_implementation\\k31_cl1027\\cl1137_real_inputs\\REPORT_CL1137_MTR06_r2.md","3022eda2bb808d975a5498d8a8ca4f71a272f66099a20195c5b3b37e001ad030"],"9":["cl436_womd_reader_implementation\\k31_cl1027\\cl1114_h\\mtr\\REPORT_MTR.md","4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed"],"10":["cl436_womd_reader_implementation\\k31_cl1027\\REPORT_CL1027_PC.md","70967ac04ef2750de9d97f860df5988f6e2d482985778e799f4b806d35a170fc"],"11":["cl436_womd_reader_implementation\\k31_cl1027\\cl1036_d\\REPORT_CL1036_D.md","cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7"],"12":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\M0_CERTIFICATE_DIGESTS_20261213.tsv","4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7"],"13":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md","606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71"],"14":["cl829_mtr_formal_training_entry\\exec\\mtr_133_gap_20261211\\records\\ssh241_s06_join_verify.txt","838bdbc52bf3e7b3f491eac382e234f02721475d15430244de8e33a5397f4226"],"15":["cl829_mtr_formal_training_entry\\exec\\mtr_133_gap_20261211\\records\\ssh139_10_waiter_stdout.txt","4ec86844f638ce42155b008f6f3397e90757f95129c58fb65b9d6d9d44a7f225"],"16":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\records\\ssh139_01_m0.txt","974e8e9b779647fe7c8cd1d5bb64cfb13e9a9da03a1365514ee2220700c2374d"],"17":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\records\\ssh139_07_cert08.txt","b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e"],"18":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\records\\CERT08_M3_01.txt","40f44e741e42dc6ed893735495c4f316472528312d5a09a3f8df719fb8800311"],"19":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\cert08_m3\\READBACK.json","005ccce3e48b1466210c5e081f9caa979b40e748f0e437d7db3fc0ad0c1d1e83"],"20":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\cert08_m3\\RUN_IDENTITY.json","96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d"],"21":["cl829_mtr_formal_training_entry\\exec\\mtr_133_gap_20261211\\reserve_cl1067\\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv","c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506"],"22":["cl436_womd_reader_implementation\\k31_cl1027\\cl1194_ctrain\\INPUTS_TRAIN_CL1194_r3.md","fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a"],"23":["cl829_mtr_formal_training_entry\\exec\\cl1138_gpu1\\s08_build_01\\pkg_241_s08\\formal_LEDGER_s08.jsonl","0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"],"24":["cl1242_mtr_womd08_step1_binding\\DRAW_CL1240.txt","99a65749e96c72f07bb013dd5a165f76f937ec2862a0761936a20cba176bdbad"],"25":["cl436_womd_reader_implementation\\k31_cl1027\\cl1152_pc\\mtr\\PLAN.txt","321fd3f3984603691afe206503e6ec79a62d7bf65b37cd179d2ce32db0cd6830"],"26":["cl829_mtr_formal_training_entry\\exec\\cl1118_inputs\\copies\\139__s08_formal__RUN_IDENTITY.json","4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce"],"27":["cl1152_gate_reader_cl1137_real_inputs_and_dates\\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md","7931cc4774dbaec9883ee19115b847d1ca6104c305f4344ea92f081e8ab83f97"]}
def data(i):
    path,expected=pins[str(i)]
    b=(D.parent/path).read_bytes()
    assert hashlib.sha256(b).hexdigest()==expected
    return b
def document(i):return data(i).decode('utf-8-sig')
def file(i):return D.parent/pins[str(i)][0]
for i in pins:data(i)
assert pins['1'][1] in document(2)
out=['CL1243 | WOMD MTR | existing prediction receipts only | no endpoint arithmetic']
f={r['seed'][-2:]:r for r in csv.DictReader(document(21).splitlines(),delimiter='\t')}
for s in ('06','07','08'):
    z=f[s]
    out+=['formal host '+z['host']+' '+z['folder']+'/LEDGER.jsonl',z['LEDGER.jsonl_sha256']]
    if s!='08':
        refs=[r for r in csv.DictReader(document(12).splitlines(),delimiter='\t') if r['seed']==s]
        desc=document(14 if s=='06' else 16)
        for name in ['LEDGER.jsonl','READBACK.json']:
            r,=[r for r in refs if r['file']==name]
            assert r['sha256'] in desc
            out+=['certificate host '+r['host']+' '+r['folder']+'/'+name,r['sha256']]
    else:
        src=document(17).splitlines()
        for name in ['LEDGER.jsonl','READBACK.json']:
            raw,=[l.split()[2] for l in src if l.startswith('SHA '+name+' ')]
            if name=='READBACK.json': assert pins['19'][1]==raw
            out+=['certificate host 139 '+z['folder'].rsplit('/',1)[0]+'/certificate/'+name,raw]
    receipt={'06':14,'07':15,'08':17}[s]
    n,=[i for i,l in enumerate(document(receipt).splitlines(),1) if l.strip()=='READBACK_PASS certificate 5858 3150786']
    out+=['readback log line %d | %s'%(n,pins[str(receipt)][0]),pins[str(receipt)][1]]
meta=json.loads(data(20)); orig=json.loads(data(26))
assert pins['26'][1]==f['08']['RUN_IDENTITY.json_sha256']
for part in ['part_A','part_B']:
    x=meta[part]
    assert x['input_sha256']==orig['input_sha256'] and x['selection_sha256']==orig['selection_sha256']
    assert all(x['model'][k]==orig['model'][k] for k in ['checkpoint_sha256','mtr_source_sha256','run_config_sha256','run_identity'])
    out+=['08 '+part+' '+x['host']+' input selection checkpoint model_source config run_identity MATCH']
parts=meta['merged_parts']
read=json.loads(data(19))
assert read['packing']=='certificate'
w=read['windows']; ix=[json.loads(l) for l in data(23).splitlines()]
sel=[int(q) for l in document(24).splitlines()[2:5] for q in l.split('\t')[-1].split(',')]
assert len(set(sel))==len(sel)==64
for k in sel:
    assert w[k]['window_id']==ix[k]['window_id'] and w[k]['actions']==ix[k]['n_actions']
    assert w[k]['batches']==[1]*ix[k]['n_actions']
for group in ['a_range','b_range']:
    lo,hi=parts[group]
    out+=['08 %s ordinals %d..%d | sample windows %d'%(group,lo,hi,sum(lo<=k<=hi for k in sel))]
out+=['08 metadata alignment only | 64/64 | full key equality not tested']
# Only file names within the local K31 implementation tree. Do not open any possible fit or score.
K=file(10).parent
candidates=[]
for p in K.rglob('*'):
    if not p.is_file():continue
    if any(n in p.name.lower() for n in ['fold','w2','n6','threshold','policy','endpoint','womd_result','release','signed','access_log','attest','gains','score','fit_param','choices','action_map','estimat','fit_state']):
        candidates.append(p.relative_to(K).as_posix())
out+=['local K31 name matches for provenance review only']+sorted(candidates)
with (D/'RECEIPTS_CL1243.txt').open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
print('\n'.join(out[25:]))
