from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
keep = ('C60', 'C61', 'C66', 'C79', 'C68', 'C69', 'C58', 'C75')
out = []
for l in (F / 'claims38.tsv').read_text('utf-8').splitlines():
    if not l.strip():
        continue
    tag = l.split('\t')[0]
    if tag not in keep:
        for a, b in (('staged_r8', 'staged_r9'), ('projection33', 'projection39'), ('profile33', 'profile39'), ('endpoint36', 'endpoint39'), ('mtr_sink34', 'mtr_sink39'),
                     ('check_records38', 'check_records39'), ('check_extra38', 'check_extra39'), ('records/r8/', 'records/r9/')):
            l = l.replace(a, b)
    out.append(l)
out += ['C80\tsha\tcl1334_first_read_fields/SUPP05_MTR_WOMD_REGISTRATION_ALIGN_20261223.md',
        'C81\tsha\tcl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md',
        'C82\tsha\tF:ACCEPTANCE_PLAN_r9.md', 'C83\tline\tF:records/PLAN_DIGEST_r9.txt\tACCEPTANCE_PLAN_r9.md']
(F / 'claims39.tsv').write_text('\n'.join(out) + '\n', 'utf-8', newline='\n')
(F / 'claims39_extra.txt').write_bytes((F / 'claims38_extra.txt').read_bytes())
print(len(out))
