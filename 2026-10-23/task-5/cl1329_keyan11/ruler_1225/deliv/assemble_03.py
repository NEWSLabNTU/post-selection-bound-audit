"""r3: draft_ruler_02.md (claim tags on two lines), prose_claims_03.txt (+C111, C112, N07, N08), [N07] on the generated heading. r2: reads prose_claims_02.txt (C04 line 16; C100, C101, C103, C106 as regex counts because the test output holds bare CR). Assemble the ruler-sheet delivery from the draft, the generated table-2 section and the two claims files
(research 11, 2026-12-25).  One wording fix to the generated section, applied here so that it is on record:
the sentence on what the eight main rows are relative to.  New file only.  usage: python -I -B assemble_01.py"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
draft = (HERE / 'draft_ruler_02.md').read_text(encoding='utf-8')
sec = (HERE / 't2_section_01.md').read_text(encoding='utf-8').rstrip('\n')
old = '主表八行是相对原生的量；十一条臂是“臂减校准”；事后上界相对原生、不经校准。'
new = ('主表八行里 B、W3、N6_S0、S_S0 相对原生，W4、W2、W1 是两臂之差，B_minus_W3 是两种校准之差；'
       '十一条臂是“臂减校准”；事后上界相对原生、不经校准 [N07]。')
assert sec.count(old) == 1
sec = sec.replace(old, new)
pc = (HERE / 'prose_claims_03.txt').read_text(encoding='utf-8').rstrip('\n')
tc = (HERE / 't2_claims_01.txt').read_text(encoding='utf-8').rstrip('\n')
for m in ('@@T2@@', '@@CLAIMS@@', '@@T2CLAIMS@@'):
    assert draft.count(m) == 1, m
out = draft.replace('@@T2@@', sec).replace('@@CLAIMS@@', pc).replace('@@T2CLAIMS@@', tc)
p = HERE / 'MAINLINE_RULER_SHEET_20261225_r3.md'
with open(p, 'x', encoding='utf-8', newline='\n') as f:
    f.write(out)
print('WROTE', p.name, len(out.encode('utf-8')), hashlib.sha256(out.encode('utf-8')).hexdigest())
