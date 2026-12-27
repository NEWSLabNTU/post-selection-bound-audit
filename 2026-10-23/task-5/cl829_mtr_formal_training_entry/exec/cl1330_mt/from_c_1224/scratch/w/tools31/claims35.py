"""claims35.tsv: kept rows of claims31.tsv plus the new ones."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
keep = {'C%d' % k for k in (15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 37, 39, 40, 43, 53)}
rows = [l for l in (F / 'claims31.tsv').read_text('utf-8').splitlines() if l.split('\t')[0] in keep]
A02 = 'cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md'
new = '''C05|exec|F:staged_r6.py
C06|exec|F:mtr_sink34.py
C07|exec|F:check_extra34.py
C08|exec|F:check_records34.py
C09|sha|F:projection_sign/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
C10|line|F:records/r6/jointA.txt|checks=
C11|line|F:records/r6/jointB.txt|checks=
C12|line|F:records/r6/refuse.txt|checks=
C14|line|F:records/r6/code.txt|checks=
C55|sha|cl1334_first_read_fields/REPLY03_MTR_WOMD_FIRST_READ_20261222.md
C56|sha|cl1334_first_read_fields/SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md
C57|line|%s|The pooled W4_FDE and W2_FDE rows contain point, mm and distinct-scene support
C58|line|F:records/r6/ade_recover.txt|window 12: 94 actions
C59|exec|F:endpoint34.py
C60|line|F:records/r6/ndpnet06.txt|checks=
C61|line|F:records/r6/reference06.txt|checks=
C62|exec|F:projection33.py
C63|exec|F:profile33.py
C64|line|F:records/r6/missing_absent.txt|checks=
C65|line|F:records/r6/missing_changed.txt|checks=
C66|line|F:records/r6/scale.txt|peak working set
C68|sha|F:ACCEPTANCE_PLAN_r6.md
C69|line|F:records/PLAN_DIGEST_r6.txt|ACCEPTANCE_PLAN_r6.md
C70|line|F:records/r6/records06.txt|checks=
C71|line|F:records/r6/endpointA.txt|checks=
C72|line|F:records/r6/endpointB.txt|checks=
C73|line|K:cl247_core.py|def cv_pred''' % A02
rows += [l.replace('|', '\t') for l in new.splitlines()]
(F / 'claims35.tsv').write_text('\n'.join(rows) + '\n', 'utf-8', newline='\n')
(F / 'claims35_extra.txt').write_text('''C74 | ruling | T5\\cl1017_ndp08_243_and_118_reuse\\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了"
N01 | nocode | 分级与范围说明
N04 | nocode | 本会话内的独立核对，回报留在会话记录里
N05 | nocode | 状态说明，08B 与两份 O_CERT 的文件未改
''', 'utf-8', newline='\n')
t = (F / 'assemble31.py').read_text('utf-8').replace('body31.md', 'body35.md').replace('records/claims31.txt', 'records/claims35.txt').replace('claims31_extra.txt', 'claims35_extra.txt').replace('assemble31.py', 'assemble35.py')
(F / 'assemble35.py').write_text(t, 'utf-8', newline='\n')
