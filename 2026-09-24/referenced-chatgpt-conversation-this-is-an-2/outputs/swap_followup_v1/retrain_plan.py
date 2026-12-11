"""Outcome-independent candidate partition, not a training launcher."""
import hashlib
from pathlib import Path

from ._legacy.common import read_json,sha256,digest_json,write_json,write_csv
from ._legacy.result_checks import require
from .inputs import verify_signature,EXPECTED_CONFIRMATION_PANEL


def partition_candidates(plan,panel,seed=20261003):
    used={e['group'] for e in panel['entries']}
    excluded=set(plan['excluded_recordings'])|set(panel['excluded_recordings'])|used
    require(len(used)==100,'Require the full observed100 parent exclusion')
    rows=plan['groups']
    require(len({r['group'] for r in rows})==len(rows),'Duplicate inventory parent')
    remaining=[r for r in rows if r['group'] not in excluded]
    # This restriction makes the proposed 20/6/6 version explicit and immutable.
    require(len(remaining)==32,
        'Expected exactly 32 metadata candidate parents; report a new version if coverage differs')
    key=lambda r:hashlib.sha256((str(seed)+'|'+r['group']).encode()).hexdigest()
    ordered=sorted(remaining,key=lambda r:(key(r),r['group']))
    partitions=dict(train=ordered[:20],dev=ordered[20:26],fresh_test=ordered[26:])
    sets={k:{r['group'] for r in v} for k,v in partitions.items()}
    require(not (sets['train']&sets['dev'] or sets['train']&sets['fresh_test'] or
        sets['dev']&sets['fresh_test']),'Training roles overlap')
    require(not set.union(*sets.values()).intersection(excluded),'Training role uses excluded parent')
    return partitions,sorted(excluded)


def run(args):
    from .analysis import guard_output
    root=Path(args.workspace).resolve()
    dest=guard_output(args.output,[root])
    plan_path=root/'inventory/candidate_plan.json'
    panel_path=root/'panel/panel.json'
    plan=verify_signature(read_json(plan_path))
    panel=verify_signature(read_json(panel_path))
    require(panel['signature']==EXPECTED_CONFIRMATION_PANEL and
        plan['signature']==panel['candidate_plan_signature'],'Unexpected frozen inventory/panel')
    groups,excluded=partition_candidates(plan,panel)
    # Native validity is deliberately not inferred from database tags.
    content=dict(status='candidate_partition_only',ready_for_training=False,
        native_eligibility_verified=False,source_package='official nuPlan Val v1.1',
        experiment='custom Val-derived adaptation pilot; not official Val held-out training benchmark',
        partition_seed=20261003,partition_rule='SHA256(seed|parent); fixed 20 train / 6 dev / 6 fresh-test',
        roles=groups,all_excluded_parents=excluded,
        observed100_role='never train/dev/VAE/stats; follow-up benchmark only after training is frozen',
        input_plan_signature=plan['signature'],input_panel_signature=panel['signature'],
        input_plan_sha256=sha256(plan_path),input_panel_sha256=sha256(panel_path),
        design=dict(starting_checkpoint='frozen skillformer_v3; same starting weight bytes for C/A',
            VAE='same frozen VAE/statistics for both branches; not retrained',
            branches=dict(C='audited mini train only, continuing training',
                A='same mini train + ONLY assigned new train parents; fixed 1:1 sampling'),
            paired_stochastic_seeds=[20261003,20261004],
            update_budget='same number of optimizer updates per branch; set after a throughput smoke test',
            checkpoint_selection='fixed final update in all branches; dev outcomes for monitoring only',
            primary_accuracy='fresh-test ego XY ADE, same native budget and prediction rule',
            transfer_followup='old v3 source to C/A; full r1 and unchanged Top5% on observed100; exploratory',
            replication='at least two C/A seed pairs; shared initialization adaptation, not independent scratch runs'),
        required_before_training=['native feature eligibility and role-specific sample manifests',
            'audited mini train/dev cache and frozen source/weight/VAE hashes',
            'verified input budget from actual deployed source, without changing frozen100 pools',
            'fresh cache namespace keyed by sample manifest signature',
            'explicit fixed seeds, optimizer reset/resume policy, loss/batch/precision/update contract',
            'forward/backward smoke test and measured throughput/memory'],
        training_performed=False,model_inference_performed=False)
    signed=dict(content,signature=digest_json(content))
    dest.mkdir(parents=True,exist_ok=True)
    write_json(dest/'candidate_retraining_plan.json',signed)
    rows=[dict(role=role,group=r['group'],metadata_candidates=r['total_metadata_candidates'],
        saved_candidate_count=len(r['candidates']),native_eligibility='unverified')
        for role,values in groups.items() for r in values]
    write_csv(dest/'candidate_parent_roles.csv',rows)
    print('Candidate parents: 32 | train/dev/fresh-test: 20/6/6',flush=True)
    print('Observed100 parents and known mini parents excluded; outcome values not read.',flush=True)
    print('Native validity and training cache are NOT yet verified. No training launched.',flush=True)
    print('Plan:',dest/'candidate_retraining_plan.json',flush=True)
