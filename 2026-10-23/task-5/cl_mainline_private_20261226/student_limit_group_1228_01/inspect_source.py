from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import re
p=Path(r"C:\Users\12254\Downloads\事後選擇上界的審計：論文與投稿討論.pptx")
dg=sha256(p.read_bytes()).hexdigest()
print("PPT input sha",dg,"expected 023039b42cc734bffb87a37ee8d37114c0e3e4cac6f7df5b19acd3fa3e2b133a")
assert dg=="023039b42cc734bffb87a37ee8d37114c0e3e4cac6f7df5b19acd3fa3e2b133a"
p0=Path(__file__).resolve().parents[1]/"student_bar_review_1228_01"
rc=(p0/"CLAIMS_STUDENT_BAR_REVIEW_20261228_r2.txt").read_text(encoding="utf-8-sig")
assert rc.strip().endswith("RESULT: PASS") and "b2b4b0ec85105bb6555849950f7dd6afef3ae5f4e24ef4b01cfd0745382b336a" in rc.lower()
print("prior review digest and disposition",rc.strip().splitlines()[-1],"expected RESULT: PASS")
for f,d in [["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],["cl_mainline_private_20261226\\student_bar_review_1228_01\\STUDENT_BAR_REVIEW_20261228_r2.md","b2b4b0ec85105bb6555849950f7dd6afef3ae5f4e24ef4b01cfd0745382b336a"],["cl_mainline_private_20261226\\student_bar_review_1228_01\\records\\pilot.txt","5cf981c93c6fb6571f7810e960e55d0dc8728d3aa3da5a8f80d9b70ce7bdfd49"],["cl_mainline_private_20261226\\student_bar_review_1228_01\\records\\pilot_detail.txt","1cedc54bf97f5ffe2f9cdf660959f9c3ed5015f14b31202425572e5c61eedad4"]]:
    v=sha256(Path(f).read_bytes()).hexdigest()
    print('text',f,v,'expected',d)
    assert v==d
with ZipFile(p) as z:
    deck=ET.fromstring(z.read('ppt/presentation.xml'))
    print("size",deck.find("{*}sldSz").attrib)
    slides=sorted([t for t in z.namelist() if re.fullmatch(r"ppt/slides/slide[0-9]+.xml",t)],key=lambda t:int(re.search(r"(\d+)",t)[0]))
    for i,fn in enumerate(slides,1):
        tree=ET.fromstring(z.read(fn))
        def txt(t):return ''.join((el.text or '') for el in t.iter() if el.tag.endswith("}t"))
        ss=tree.find('.//{*}spTree')
        print(i, 'images',len(list(ss.iterfind('.//{*}pic'))), ' '.join(txt(el) for el in ss if txt(el))[:1000])
        if i in (1,2,4):
            for el in list(ss)[:10]:
                style=el.find('.//{*}rPr')
                pos=el.find('.//{*}xfrm')
                print(" ",el.tag.split('}')[-1],(txt(el))[:12],[(k,round(float(v)/9525,1)) for c in list(pos) for k,v in c.attrib.items() if v.lstrip('-').isdigit()] if pos is not None else [],style.attrib if style is not None else "",[t.attrib.get("typeface") for t in style if "typeface" in t.attrib] if style is not None else [])
print("RESULT: PASS")