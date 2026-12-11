"""Saved metadata-only collection driver, after the four expected results pass."""
import json,time
from pathlib import Path
from run_probe_before import C,R,REMOTE,SSH,SCP,TARGET,OPTIONS,PYTHON,sha,save,command

if __name__=='__main__':
    matrix=json.loads((R/'fixture_matrix.after.json').read_bytes())
    assert matrix['rc']==0 and matrix['unchanged']
    paths=(Path(__file__),C/'collect_sequence.py',C/'run_probe_before.py')
    before={str(path):sha(path) for path in paths}
    save(R/'collect_sequence.before.json',dict(at=time.time(),scripts=before))
    rc=1
    try:
        command('sequence_nvidia_smi',[SSH,'-n','-T']+OPTIONS+[TARGET,'nvidia-smi'])
        command('upload_sequence_collector',[SCP]+OPTIONS+[str(C/'collect_sequence.py'),TARGET+':'+REMOTE+'/'])
        command('sequence_collection',[SSH,'-n','-T']+OPTIONS+[TARGET,'nice -n 19 ionice -c2 -n7 '+PYTHON+' -B '+REMOTE+'/collect_sequence.py'])
        value=json.loads((R/'sequence_collection.stdout.txt').read_bytes())
        save(R/'PRODUCTION_SEQUENCE.json',value)
        rc=0
    finally:
        after={str(path):sha(path) for path in paths}
        save(R/'collect_sequence.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after))
    assert before==after
    print(json.dumps(dict(rc=rc,scripts_unchanged=True,all_expected_orders_match=value['all_expected_orders_match'],after_distinct_sequence=[row['event'] for row in value['cases']['after_distinct']['sequence']])))
