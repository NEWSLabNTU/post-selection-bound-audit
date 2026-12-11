import json,csv,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
root=Path.cwd()
papers=json.loads((root/'work/papers.json').read_text(encoding='utf-8'))
out=root/'outputs/literature-review'
required=['paper','year','venue','task','relevance','cooperative','specific','budget','method','benchmark','conclusion','gap','relation','source']
assert len(papers)==32 and len({p['id'] for p in papers})==32
assert all(p.get(k) not in [None,''] for p in papers for k in required)
with (out/'核心文献对比.csv').open(encoding='utf-8-sig',newline='') as file:
    rows=list(csv.reader(file))
assert len(rows)==33 and all(len(r)==16 for r in rows)
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(out/'核心文献对比.xlsx') as z:
    sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    pane=sheet.find('.//s:pane',ns)
    table=ET.fromstring(z.read('xl/tables/table1.xml'))
    print('pane',pane.attrib)
    print('table',table.attrib)
    assert pane.get('xSplit')=='3' and pane.get('ySplit')=='6'
    assert table.get('ref')=='A6:O38'
    assert table.find('s:autoFilter',ns) is not None
    assert len(sheet.findall('.//s:sheetData/s:row',ns))>=36
md=(out/'研究问题与文献梳理.md').read_text(encoding='utf-8')
assert '<!-- FULL_TABLE -->' not in md
assert all(p['id'] in md for p in papers)
assert all(section in md for section in ['RQ1','RQ2','RQ3','A–D','最低可信实验协议'])
print(json.dumps({'papers':len(papers),'categories':{c:sum(p['category']==c for p in papers) for c in sorted({p['category'] for p in papers})},'complete_fields':True,'csv_rows':len(rows),'xlsx_filter_and_panes':True,'report_complete':True},ensure_ascii=False))
