from bootstrap import *
plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');proof=read(root/'feature_provenance.json')
for row in proof['proof']:
    s=p['splits'][str(row['fold'])];ids=set(row['donor_train_ids'])
    assert sha(row['file'])==row['sha256'] and ids<=set(s['outer_train']) and not ids&set(s['outer_test'])
    assert row['scene_id'] not in ids
    if row['inner'] is not None:
        val=set(s['inner'][row['inner']]['predict_ids']);assert not val&ids
        assert len(ids)==(40 if row['part']=='train' else 60)
assert len(proof['proof'])==3600
write(root/'audit/feature_domains_preselection.json',dict(passed=True,verified_feature_files=3600,
    inner_val_excluded_from_all_inner_donor_training=True,outer_test_excluded_from_all_donor_training=True,
    current_legacy_parent_replayed_scenes=300))
print('ALL3600_NESTED_FEATURE_DOMAINS_PASSED')
