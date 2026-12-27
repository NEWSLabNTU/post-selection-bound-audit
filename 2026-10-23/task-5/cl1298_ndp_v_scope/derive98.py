"""Retained PC records only. No predictions, reader imports, credentials or remote calls."""
from pathlib import Path
from hashlib import sha256
import csv,io,json,re

here=Path(__file__).resolve().parent
src={
 "8": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/cl1118_inputs/FACTS.tsv",
  "88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579"
 ],
 "12": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3/outputs/R3_COUNTS_20261211.txt",
  "c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed"
 ],
 "17": [
  "cl1290_ndpnet_rebuild_estimate/ESTIMATE_CL1290.tsv",
  "6d519fcf55797962af2701484449eb5595ade4dc7ea4eb59584b7a4238da00ce"
 ],
 "18": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh",
  "4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8"
 ],
 "19": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh",
  "3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9"
 ],
 "20": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP08_243_FORMAL_CL1017.sh",
  "1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f"
 ],
 "21": [
  "cl131_post_seed2_tools/phase_b/ssh_log/9412_10.4.42.243/stdout.txt",
  "599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817"
 ],
 "22": [
  "cl131_post_seed2_tools/phase_b/ssh_log/9414_10.4.42.243/stdout.txt",
  "ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7"
 ],
 "23": [
  "cl1279_ndpnet_version/S0_CL1279.tsv",
  "75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef"
 ],
 "24": [
  "cl1278_cross_environment_review/ENV_CL1278_r2.tsv",
  "867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2"
 ],
 "29": [
  "cl131_post_seed2_tools/phase_b/ssh_log/9395_10.4.42.243/stdout.txt",
  "4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2"
 ]
}
docs={}
for i,(rel,digest) in src.items():
    b=(here.parent/rel).read_bytes()
    assert sha256(b).hexdigest()==digest
    docs[int(i)]=b.decode("utf-8-sig")
def tsv(i):
    return list(csv.DictReader(io.StringIO(docs[i]),delimiter="\t"))
def save(name,data):
    with (here/name).open('x',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(data)

main=tsv(8)
runs=tsv(23)
assert len(main)==len(runs)==3
proof=json.JSONDecoder().raw_decode('\n'.join(docs[29].splitlines()[24:]))[0]
assert proof['seed']==20261006 and proof['product']=='N2' and proof['rows']==proof['expected_rows']
g=proof['gate']
assert g['max_m_first30']>0 and not any(proof[k+'_failed'] for k in ('identity','keys','values'))
floor=[['seed','scope','windows','rows','max_abs_xy30_mm','max_score','winner_changes','A_mm','W_mm','paper_effect','record'],
       [proof['seed'],'N2 zero vs main',proof['windows'],proof['rows'],g['max_m_first30']*1000,g['max_score'],g['top_differs_rows'],'NA no pair trajectories in receipt','NA','no T1','C29:25-55']]
env=[['seed','producer','gpu','interpreter','adapter_sha','source_sha','n','Torch_original','precision_original','determinism_original','packing','original_evidence','replay_only','replay_evidence']]
for i,(m,r) in enumerate(zip(main,runs)):
    seed=m['seed']
    assert seed==r['seed'] and seed==str(20261006+i)
    sh=docs[18+i]
    assert all(z in sh for z in (seed,'venv/bin/python','cuda:0',m['adapter_sha256'],m['checkpoint_sha256']))
    assert not re.search(r'use_deterministic_algorithms|cudnn\.(deterministic|benchmark)|CUBLAS_WORKSPACE_CONFIG|set_float32_matmul_precision|allow_tf32',sh)
    hdr=docs[21].splitlines()
    assert 'version records []' in hdr[4+5*i] and 'runtime keys []' in hdr[5+5*i]
    rt=docs[22].splitlines()[97+12*i].split()
    assert rt[0]=='RUNTIME' and rt[2:]==[r[k] for k in ['Torch','CUDA','cuDNN','NumPy','matmul','cudnn_deterministic','deterministic_algorithms','benchmark']]
    gpu=re.search(r'GPU-[a-f0-9-]{36}',sh)[0]
    scope=docs[24].splitlines()[27+i].split('\t')
    assert scope[0]=='NDPNet/WOMD' and seed.endswith(scope[1])
    env.append([seed,scope[3],gpu,'project venv cuda:0',m['adapter_sha256'],m['sha256'],m['rows'],'unproven','unproven','not set in launch, runtime unproven',scope[6],
        'C%d:1-%d C08:%d C21:%d-%d C24:%d'%(18+i,len(sh.splitlines()),2+i,2+i*5,6+i*5,28+i),
        ' '.join(rt[2:]),'C22:%d C23:%d'%(98+i*12,2+i)])
    floor.append([seed,'S0 first windows replay only',r['windows'],r['windows'],r['max_xy30_mm'],r['max_score_gap'],r['top_changes'],r['action_avg_top_mm'],r['window_avg_max_top_mm'],'no T1','C23:%d'%(i+2)])
save('ENV_CL1298_NDP.tsv',env)
save('OBS_CL1298_NDP.tsv',floor)
data=tsv(17)
cost=[['scope','actions','historical_wall_h_or_equal_rate_proxy','strict_scenario_low_h','strict_scenario_high_h','what_changes','evidence']]
tag=['replacement of existing 06 main only','replacement of existing 07 main only','replacement of existing 08 main only',
     'all new main work if all replaced, inclusive of above',
     'zero R already required, rebind to new S0. Shared if identical path only',
     'zero V already required. Old failures cannot certify new paired outputs',
     'positive subset already required. Increment depends on discarded work and speed',
     'display-only curves already required. Increment depends on discarded work and speed',
     'only if R cannot be shared','full exposure if R shared, not increment','alternative full exposure, not increment']
for i,(v,note) in enumerate(zip(data,tag),2):
    cost.append([*list(v.values())[:5],note,'C17:%d C12:2-7 C16:23-end'%i])
save('COST_CL1298_NDP.tsv',cost)
