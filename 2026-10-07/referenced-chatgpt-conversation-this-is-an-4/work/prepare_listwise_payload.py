from pathlib import Path
import json,hashlib,zipfile
base=Path(__file__).absolute().parent.parent
out=base/'outputs/listwise_objective';out.mkdir(exist_ok=True)
old=base/'outputs/nested_early_stopping/results';snap=base/'work/objective_snapshot'
p=json.loads((snap/'panel.json').read_text());proof=json.loads((old/'feature_provenance.json').read_text())
plan=dict(version=1,models=['SF','WF'],objectives=['A','B','C'],seeds=[20261006,20261007,20261008],checkpoints=[50,100,250,500,1000],
    architecture='LayerNorm184_64_SiLU_32_SiLU_1',parameters=14321,K={'SF':18,'WF':19},lr=.001,WD=.0001,clip=5,pairs=512,epsilon_m=1e-5,
    target_temperature_m=.05,score_temperature=1.,risk_scale_m=.1,risk_lambda_per_m=20.,risk_function='x*x/(c+x), x=max(-D,0); bounded derivative <=1',
    SF_noninferiority_margin_m=.002,choice='per_objective_backbone_outerfold_scene_equal_inner_val_mean_U_3seed_average',
    tiebreak='earliest_exact_tie',all_objectives_same_device=True,no_op_logit=0.,decision='argmax_[0,scores];ties_noop',
    hyperparameters_fixed_before_training=True,outer_test_not_used_for_selection=True,frontends_and_gains_frozen=True,
    interpretation='Exploratory Val100 repeatedly developed; paired C/B and B/A, no fresh confirmation set',
    WF_success='mean_U_CI_lower>0;3/3_positive_seeds;>=4/5_positive_folds;other99_delta_vs_A>0;oracle_percentile_CI_upper<50;tail_not_worse_A',
    SF_success='paired_delta_vs_A_CI_lower>-0.002m',runtime='server selected by pre-training benchmark; A/B/C all same runtime')
(out/'plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
payload=out/'frozen_inputs.zip';manifest={};records={}
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
with zipfile.ZipFile(payload,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    def put(q,name):
        h=sha(q);manifest[name]=h;z.write(q,name)
    put(snap/'panel.json','panel.json')
    put(out/'plan.json','plan.json')
    for row in proof['proof']:
        q=Path(row['file']);assert sha(q)==row['sha256']
        name=str(q.relative_to(old)).replace('\\','/');put(q,name)
        r=dict(row);r['file']=name;records[name]=r
    for name in plan['models']:
        for f in (0,1,2):
            for part in ('train','test'):
                for sid in p['splits'][str(f)]['outer_'+part]:
                    q=snap/'features'/name/str(f)/part/(sid+'.npz');put(q,'outer_features/'+name+'/'+str(f)+'/'+part+'/'+q.name)
        for sid in p['scene_order']:
            for suffix in ('.npz','.json'):
                q=snap/'formal_reference/gains'/name/(sid+suffix);put(q,'gains/'+name+'/'+q.name)
    for q in (old/'audit').glob('*.json'):put(q,'source_audit/'+q.name)
    for f in (0,1,2):
        for q in (base/'work/nested_assets/parent_weights'/str(f)).glob('*.json'):put(q,'legacy_parent_metadata/'+str(f)+'/'+q.name)
    for q in (old/'motion').glob('*/model.json'):put(q,'new_parent_metadata/'+q.parent.name+'/'+q.name)
    z.writestr('feature_provenance.json',json.dumps(dict(passed=True,proof=list(records.values()),source='audited nested repair',old_snapshot_outer_folds=[0,1,2]),indent=2))
    z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,indent=2))
(out/'input_manifest.json').write_text(json.dumps(dict(files=manifest,payload_sha256=sha(payload),bytes=payload.stat().st_size),indent=2),encoding='utf-8')
print('FROZEN_INPUT_PAYLOAD_READY',len(manifest),payload.stat().st_size)
