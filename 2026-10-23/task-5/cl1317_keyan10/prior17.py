"""Read existing PC administrative exit lines only. Never execute the smoke or comparison."""
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'cl829_mtr_formal_training_entry/exec'
for k in ('reference_smoke_a_r2','reference_smoke_b_r2','reference_smoke_c_r3','reference_comparison_identical','reference_comparison_repair_resume'):
    path=root/'records'/k/'remote.txt'
    lines=path.read_text(encoding='utf-8').splitlines()
    assert lines[-1]=='SSH_EXIT=0'
    if k.startswith('reference_smoke_'):
        results=[json.loads(l) for l in lines if l.startswith('{') and '"completed_epochs"' in l]
        assert len(results)==1 and results[0]['completed_epochs']==2 and results[0]['exit_code']==0
        assert 'cl829-reference-smoke-'+k.split('_')[2] in results[0]['lineage']
        fact='two epochs closed'
    else:
        results=[json.loads(l) for l in lines if l.startswith('{') and '"comparison_epoch"' in l]
        assert len(results)==1 and results[0]['result']=='PASS' and results[0]['comparison_epoch']==2
        fact=results[0]['mode']+' PASS'
    print(k,fact,lines[-2],lines[-1],hashlib.sha256(path.read_bytes()).hexdigest())
print('Prior history only. Historical path retained in C. Restore to the original paths before any separately permitted historical replay.')
