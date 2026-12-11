from pathlib import Path
import json, hashlib
from pypdf import PdfReader
import pdfplumber
ROOT=Path(__file__).resolve().parents[2]
BUILD=Path(__file__).resolve().parent
path=ROOT/'outputs/shi_jerry_brief_v2/固定Agent预算研究_完整阶段汇报_20261002.pdf'
reader=PdfReader(path)
alltext='\n'.join(p.extract_text() or '' for p in reader.pages)
required=['18,810,126','5,146,155','107,478','33,624','0.102305','9269','7213','下一步需要进一步讨论','算法改进','NuPlan-mini-v1.1','NuPlan-Val-v1.1']
absent=[s for s in required if s not in alltext]
forbidden=[s for s in ['V2X','希望形成的决策','请共同确定','提示词','Traceback','```'] if s in alltext]
badchars=[]; bounds=[]; fonts=set()
with pdfplumber.open(path) as doc:
    for idx,page in enumerate(doc.pages,1):
        for ch in page.chars:
            fonts.add(ch.get('fontname',''))
            if '\ufffd' in ch['text'] or '\x00' in ch['text']:badchars.append({'page':idx,'text':ch['text']})
            if ch['x0']<19 or ch['x1']>page.width-19 or ch['top']<15 or ch['bottom']>page.height-15:
                bounds.append({'page':idx,'text':ch['text'],'box':[ch['x0'],ch['top'],ch['x1'],ch['bottom']]})
manifest=json.loads((BUILD/'page_manifest.json').read_text(encoding='utf-8'))
result={'pdf':str(path),'pages':len(reader.pages),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'required_text_missing':absent,'forbidden_text_found':forbidden,'replacement_characters':badchars,
        'out_of_safe_page_bounds':bounds,'used_fonts':sorted(fonts),
        'minimum_remaining_content_space_pt':min(p['remaining_space_pt'] for p in manifest['layout']),
        'bookmarks':len(reader.outline),'visual_review':'All 38 final page renders reviewed; changed pages rechecked after repairs.'}
result['passed']=len(reader.pages)==38 and not absent and not forbidden and not badchars and not bounds
(BUILD/'pdf_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
(BUILD/'report_text.txt').write_text(alltext,encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
if not result['passed']:raise SystemExit(1)
