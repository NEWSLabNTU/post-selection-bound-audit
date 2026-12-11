from pathlib import Path
import hashlib
import json
import zipfile

ROOT=Path(__file__).resolve().parents[1]
PACKAGE=ROOT/'outputs/swap_followup_v1'
RESULTS=ROOT/'outputs/swap_followup_confirm100_final_v1'


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


files=[p for p in PACKAGE.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
integrity={str(p.relative_to(PACKAGE)).replace('\\','/'):digest(p) for p in sorted(files)
               if p.name!='CODE_SHA256.json'}
(PACKAGE/'CODE_SHA256.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2),encoding='utf-8')
summary=json.loads((RESULTS/'summary.json').read_text(encoding='utf-8'))
audit=json.loads((RESULTS/'input_audit.json').read_text(encoding='utf-8'))
assert summary['status']=='complete' and summary['scenes']==100 and summary['recording_groups']==100
assert summary['swaps_per_model']==33624 and summary['selected_actions']==1724
assert audit['original_main_means_intervals_counts_recomputed'] is True
assert all(v is not None and v<1e-12 for v in summary['invariants'].values())
assert summary['within_model']['skillformer_v3']['one_outside_scenes']==4
assert all(summary['analysis_code_sha256'][k]==digest(PACKAGE/k) for k in summary['analysis_code_sha256'])
validation=dict(status='passed',tests=18,python39_syntax_checked=True,
    actual_confirmation100_end_to_end=True,scenes=100,recordings=100,swaps_per_model=33624,
    top5_actions=1724,all_original_primary_means_and_CIs_reproduced=True,
    input_and_matrix_audit=True,invariants=summary['invariants'],
    old50_end_to_end=False,old50_note='Original raw matrices not supplied; code uses audited original P1/P2 loaders. No fabricated old results.',
    training=False,model_inference=False,physical_weights_reloaded=False,
    figures='Both native SVG figures rendered and visually checked; tick overlap repaired.',
    optional_candidate_retraining_plan='32 metadata parents partitioned 20/6/6, not native-eligibility-verified')
(PACKAGE/'VALIDATION.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2),encoding='utf-8')
# Refresh the code manifest after adding delivery QA (code bytes unchanged).
files=[p for p in PACKAGE.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='CODE_SHA256.json']
(PACKAGE/'CODE_SHA256.json').write_text(json.dumps({str(p.relative_to(PACKAGE)).replace('\\','/'):digest(p)
    for p in sorted(files)},ensure_ascii=False,indent=2),encoding='utf-8')
archives=[]
for folder,name in [(PACKAGE,'swap_followup_v1.zip'),(RESULTS,'swap_followup_confirm100_results_v1.zip')]:
    path=ROOT/'outputs'/name
    if path.exists():raise ValueError('Delivery archive already exists: '+str(path))
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for p in sorted(folder.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                archive.write(p,str(p.relative_to(folder.parent)).replace('\\','/'))
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        assert all(n.startswith(folder.name+'/') for n in archive.namelist())
    archives.append(dict(path=str(path),bytes=path.stat().st_size,sha256=digest(path)))
(ROOT/'outputs/swap_followup_delivery_v1.json').write_text(json.dumps(archives,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(archives,ensure_ascii=False,indent=2))
