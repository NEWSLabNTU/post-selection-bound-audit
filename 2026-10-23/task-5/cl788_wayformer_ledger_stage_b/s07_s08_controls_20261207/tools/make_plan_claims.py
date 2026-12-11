"""Write the plan from its body by replacing @@CLAIMS@@ with sha claims computed from the named files (paths relative to task-5)."""
from pathlib import Path
from hashlib import sha256
import sys
T5 = Path(__file__).resolve().parents[3]
F = 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/'
S6 = 'cl788_wayformer_ledger_stage_b/s06_controls_20261205/'
CLAIMS = [
    ('C01', 'cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md'),
    ('C02', 'cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt'),
    ('C03', 'cl807_wayformer_noise_production/records/STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md'),
    ('C04', F + 'records/STEP1_READ_142_RAW.txt'),
    ('C05', F + 'tools/summarize_step1.py'),
    ('C06', F + 'records/STEP1_SUMMARY.json'),
    ('C07', F + 'tools/derive_seed_controls.py'),
    ('C08', F + 's07/DERIVE_MANIFEST.json'),
    ('C09', F + 's08/DERIVE_MANIFEST.json'),
    ('C10', F + 'records/DERIVE_S07_OUTPUT.txt'),
    ('C11', F + 'records/DERIVE_S08_OUTPUT.txt'),
    ('C12', F + 'cl137wf/cl137wf_s07.py'),
    ('C13', F + 'cl137wf/test_cl137wf_s07.py'),
    ('C14', S6 + 'EXECUTION_REQUEST.json'),
    ('C15', S6 + 'ACCEPTANCE_AND_EXECUTION_PLAN_r4.md'),
    ('C16', S6 + 'controls_s06.py'),
    ('C17', 'cl137_inplace_equivalence/cl137_inplace.py'),
    ('C18', 'cl137_inplace_equivalence/REPORT_CL137.md'),
    ('C19', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'),
    ('C20', S6 + 'records/final_01/execution/TERMINAL.json'),
    ('C21', S6 + 'records/final_01/execution/t3_EXIT.json'),
]
body, out = Path(sys.argv[1]), Path(sys.argv[2])
text = body.read_bytes().decode('utf-8')
if text.count('@@CLAIMS@@') != 1:
    raise ValueError('one claims marker required')
used = {c for c, _ in CLAIMS if '[' + c + ']' in text}
missing = [c for c, _ in CLAIMS if c not in used]
if missing:
    raise ValueError('claims not cited in the body: ' + repr(missing))
rows = ['%s | sha | %s | %s' % (c, p, sha256((T5 / p).read_bytes()).hexdigest()) for c, p in CLAIMS]
text = text.replace('@@CLAIMS@@', '```claims\n' + '\n'.join(rows) + '\n```')
with out.open('x', encoding='utf-8', newline='') as f:
    f.write(text)
print('PLAN', out.name, sha256(out.read_bytes()).hexdigest(), 'claims', len(rows))
