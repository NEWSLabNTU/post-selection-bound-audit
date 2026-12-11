import json
from pathlib import Path

here=Path(__file__).resolve().parent
out=here/'results_supp01'
out.mkdir(exist_ok=True)
allowed={'conversion_summary.json','candidate_summary.json','label_join_summary.json','scenario_mapping_gate.json','selected_truncation_summary.json','remote_detail_hashes.json','cost_and_exclusion_metadata.json','tensor_crosscheck_summary.json'}
found=set()
for log in sorted((here/'phase_b/ssh_log').glob('*/stdout.txt')):
    for line in log.read_text(encoding='utf-8',errors='replace').splitlines():
        if not line.startswith('RESULT_JSON '): continue
        row=json.loads(line.split(' ',1)[1])
        assert row['name'] in allowed
        (out/row['name']).write_text(json.dumps(row['value'],indent=2),encoding='utf-8')
        found.add(row['name'])
print('Saved aggregate results:',','.join(sorted(found)))
