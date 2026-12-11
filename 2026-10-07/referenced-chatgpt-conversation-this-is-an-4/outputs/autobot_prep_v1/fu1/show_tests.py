"""print a short summary of the three unit-test result files (tests_v2)"""
import json, sys
from pathlib import Path
T = Path(__file__).resolve().parent.parent / 'tests_v2'
for f in ['test_results.json', 'test_checkpoint_roundtrip_results.json', 'test_followup1_results.json']:
    try:
        d = json.loads((T / f).read_text()); print(f, 'passed', d['passed'], 'failed', d['failed'])
        for t in d['tests']:
            if not t['passed']: print('  FAIL', t['name'], t.get('error'), t.get('tb', '')[-900:])
    except Exception as e: print(f, 'ERR', e)
if len(sys.argv) > 1:
    d = json.loads((T / 'test_followup1_results.json').read_text())['records']
    print(json.dumps(d.get('loss_all_valid_vs_original'), indent=0)[:3000]); print(json.dumps(d.get('excluded_samples_cases'), indent=0)[:5000]); print(json.dumps(d.get('truncation'))[:2500]); print(json.dumps(d.get('hashseed_guard'))[:1500])
    print(json.dumps(d.get('sampler'))[:800]); print(json.dumps(d.get('sampler_resume'))); print(len(d.get('invalid_truth_cases', [])), 'invalid-truth cases')
