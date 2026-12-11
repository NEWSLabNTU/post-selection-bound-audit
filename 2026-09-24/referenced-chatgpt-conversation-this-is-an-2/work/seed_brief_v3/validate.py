from pathlib import Path
import json
import pdfplumber
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[2]
pdf=ROOT/'outputs/shi_jerry_brief_v3/固定Agent预算研究_完整阶段汇报_20261003_三seed更新.pdf'
r=PdfReader(pdf)
text='\n'.join(p.extract_text() or '' for p in r.pages)
required=['100,872','3,920','20261005','−10.16','0.1335','88.1%','18,810,126','107,478','下一步需要进一步讨论']
assert len(r.pages)==46 and all(t in text for t in required)
bad=[]
with pdfplumber.open(pdf) as d:
    for i,p in enumerate(d.pages,1):
        for c in p.chars:
            if '\ufffd' in c['text'] or '\x00' in c['text'] or c['x0']<19 or c['x1']>p.width-19 or c['top']<15 or c['bottom']>p.height-15:
                bad.append(dict(page=i,char=c['text']))
assert not bad,bad
manifest=json.loads((Path(__file__).parent/'page_manifest.json').read_text(encoding='utf-8'))
result=dict(pages=46,added_section_pages=[31,38],updated_conclusion_page=39,all_required_data_present=True,no_missing_glyphs_or_margin_overflows=True,minimum_remaining_space_pt=min(p['remaining_space_pt'] for p in manifest['layout']),bookmarks=len(r.outline))
(Path(__file__).parent/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
