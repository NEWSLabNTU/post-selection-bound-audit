from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
out = []
for l in (F / 'claims39.tsv').read_text('utf-8').splitlines():
    if not l.strip():
        continue
    for a, b in (('staged_r9', 'staged_r10'), ('endpoint39', 'endpoint40'), ('mtr_sink39', 'mtr_sink40'), ('check_records39', 'check_records40'),
                 ('check_extra39', 'check_extra40'), ('records/r9/', 'records/r10/'), ('ACCEPTANCE_PLAN_r9', 'ACCEPTANCE_PLAN_r10'), ('PLAN_DIGEST_r9', 'PLAN_DIGEST_r10')):
        l = l.replace(a, b)
    out.append(l)
out += ['C84\tsha\tcl1334_first_read_fields/SUPP06_MTR_WOMD_ACTED_FLAGS_20261223.md',
        'C85\tline\tF:records/r10/acted06_fit.txt\tchecks=', 'C86\tline\tF:records/r10/acted07_fit.txt\tchecks=', 'C87\tline\tF:records/r10/acted08_fit.txt\tchecks=',
        'C88\tline\tF:records/r10/acted06_S.txt\tchecks=', 'C89\tline\tF:records/r10/acted06_N6.txt\tchecks=',
        'C90\tline\tF:records/r10/big06.txt\tchecks=', 'C91\tline\tF:records/r10/big_extra.txt\tCOMPLETE', 'C92\tline\tF:records/r10/big_menus.txt\tchecks=']
(F / 'claims40.tsv').write_text('\n'.join(out) + '\n', 'utf-8', newline='\n')
(F / 'claims40_extra.txt').write_bytes((F / 'claims39_extra.txt').read_bytes())
print(len(out))
