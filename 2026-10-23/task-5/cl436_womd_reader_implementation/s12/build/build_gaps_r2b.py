"""CL436: gap table r2 (CL542 section 1 items 4 to 6). Correction 01's section 3 is inserted from the delivered bytes.

Replaces build_gaps_r2.py, which stopped before writing (record B07). Why: the correction's scan appendix, a quoted raw
output, repeats both anchors (ERR_B07_anchor_diagnostic.txt: lines 145 and 157, the appendix starts at 95). Change: the
anchors are looked up before the appendix heading only. Every check, including one match for each anchor, is kept.
"""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
COR = R / 'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md'
OLD, BODY, OUT = S / 'src/SECTION_RELEASE_GAPS.md', S / 'src/GAPS_BODY_r2.md', S / 'src/SECTION_RELEASE_GAPS_r2.md'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


raw = COR.read_bytes()
need(hashlib.sha256(raw).hexdigest() == 'aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9',
     'correction 01 differs from the delivered file')
full = raw.decode('utf-8')
need(full.count('\n## 附录') == 1, 'appendix anchor')
doc = full[:full.index('\n## 附录')]
need(doc.count('\n## 3 ') == 1 and doc.count('\n## 4 ') == 1, 'section anchors')
sec = doc[doc.index('\n## 3 ') + 1:doc.index('\n## 4 ')].rstrip('\n').split('\n')
quote = '\n'.join(('> ' + x.lstrip('#').strip()) if x.startswith('## ') else ('> ' + x).rstrip() for x in sec)
text = BODY.read_text(encoding='utf-8')
need(text.count('@@SECTION3@@') == 1 and text.count('@@R1_SHA@@') == 1, 'placeholders')
text = text.replace('@@R1_SHA@@', hashlib.sha256(OLD.read_bytes()).hexdigest()).replace('@@SECTION3@@', quote)
need(not OUT.exists(), 'output exists')
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(OUT.name, hashlib.sha256(OUT.read_bytes()).hexdigest(), '| lines quoted from correction 01:', len(sec))
