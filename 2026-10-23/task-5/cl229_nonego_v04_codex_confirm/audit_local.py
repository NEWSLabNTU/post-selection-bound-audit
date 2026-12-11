"""CL229 local hash/text audit only; never imports or runs experiment code."""
from pathlib import Path
import hashlib
import json
import re
import difflib

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

paths = [
    None, None,
    'cl133_dev_to_241_and_783/tools/base_dataset_provenance_cl133.py',
    'cl133_dev_to_241_and_783/deploy/inputs/autobot_read_config.json',
    'cl135_seed2_formal_labelfree/results/s7/cache_v2/HEADER.json',
    'cl135_seed2_formal_labelfree/results/s7/cache_v2/WINDOWS.jsonl',
    'cl135_seed2_formal_labelfree/results/sevena/dev_scene_manifest_241paths.json',
    'cl63_serial_driver/dev_inputs/dev_scene_manifest.json',
    'cl63_serial_driver/dev_inputs/dev_targets_ego.csv.gz',
    'cl189_cross_seed_wrappers/ckpt/seed2_epoch=100-b32f9d9371c094e85.ckpt',
    'cl189_cross_seed_wrappers/ckpt/seed3_epoch=100-b64f61b32ff894cdf.ckpt',
    'cl131_post_seed2_tools/phase_b/bound_seed2.json',
    None, None,
    'cl152_seed2_oracle_descriptives/results/out/window_quantities.csv',
    'cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv',
    'D:/Codex/NewsLab RTX5090/数据集/split_registration_v2/splits/development_v2_full_recordings.csv',
] + ['cl131_post_seed2_tools/tools/cl131/' + n + '.py' for n in
     ['cache_build','common','ledger','native_rows','scoring','semantics','model_adapter','invariants']] + [
    'cl100_f3_scorer/ego_scorer.py',
    'cl100_f3_scorer/reference_predictors.py',
    'cl173_label_converter/v1_1/code/inputs/stat_inference.py',
    'cl152_seed2_oracle_descriptives/cl152_desc.py',
    'cl169_seed3_posthoc_replication/cl169_store.py',
    'cl172_additivity_and_cheap_estimators/cl172_analysis.py',
    'cl172_additivity_and_cheap_estimators/cl172_run.py',
    'cl172_additivity_and_cheap_estimators/cl172_sampler.py',
    'cl168_cross_seed_s2_s3/cl168_cross.py',
    'cl176_cross_seed_additivity/cl176_cross.py',
    'cl189_cross_seed_wrappers/wrap_cl168.py',
    'cl189_cross_seed_wrappers/wrap_cl176.py',
    'cl225_nonego_feasibility/s0_readonly_stats.sh',
]
v3 = (ROOT/'cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_3_DRAFT.md').read_text(encoding='utf-8')
v4 = (ROOT/'cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_4_DRAFT.md').read_text(encoding='utf-8')
def table_hashes(t):
    return re.findall(r'`([0-9a-f]{64})`', t.split('## 2.')[1].split('**数值协议**')[0])
expected = table_hashes(v4)
assert len(paths) == len(expected) == 38
rows = []
for i, (p, want) in enumerate(zip(paths, expected), 1):
    got = sha(ROOT/p) if p else None
    rows.append(dict(index=i, path=p, expected=want, actual=got, match=(got == want) if p else None))
    print(i, 'MATCH' if got == want else ('REMOTE' if p is None else 'MISMATCH'), p, got or want)
assert all(r['match'] is not False for r in rows)
extra_paths = [
    'cl229_nonego_v04_codex_confirm/PROMPT_CL229_nonego_v04_codex_confirm.md',
    'cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_2_DRAFT.md',
    'cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_3_DRAFT.md',
    'cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v0_4_DRAFT.md',
    'cl227_nonego_registration_cross_review/REVIEW_CL227.md',
    'cl228_nonego_v03_confirm/REVIEW_CL228.md',
    'cl133_dev_to_241_and_783/SHA256SUMS_CL133.txt',
    'cl178_b6_ego_vs_nonego/REPORT_CL178.md',
]
extras = [dict(path=p, actual=sha(ROOT/p)) for p in extra_paths]
for r in extras:
    print('EXTRA', r['path'], r['actual'])
changes=[]
a,b=v3.splitlines(keepends=True),v4.splitlines(keepends=True)
for tag,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if tag != 'equal':
        changes.append(dict(tag=tag, old_start=i+1, old_end=j, new_start=k+1, new_end=l,
                            old=''.join(a[i:j]), new=''.join(b[k:l])))
evidence=dict(table=rows, extra=extras, v3_count=len(table_hashes(v3)), v4_count=len(expected),
              changes=changes, diff=''.join(difflib.unified_diff(a,b,fromfile='v0.3',tofile='v0.4',n=0)))
with (OUT/'AUDIT_EVIDENCE.json').open('x',encoding='utf-8',newline='\n') as f:
    json.dump(evidence,f,ensure_ascii=False,indent=2)
print('COUNTS', evidence['v3_count'], evidence['v4_count'], 'local',sum(p is not None for p in paths),'remote', paths.count(None), 'diff blocks', len(changes))
