# -*- coding: utf-8 -*-
from probe_access import probe, RAW
from urllib.parse import quote
import json,re
items=[('know_arxiv','https://export.arxiv.org/api/query?search_query='+quote('all:KnowMTP')+'&max_results=50','xml'),('know_openreview','https://openreview.net/pdf?id=UrAfgOOzMd','pdf'),('know_cvf_page','https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html','html'),('know_supp','https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf','pdf'),('resp_arxiv','https://export.arxiv.org/api/query?search_query='+quote('ti:"Interpretable Trajectory Prediction" AND all:responsibility')+'&max_results=50','xml'),('resp_oa','https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712','json')]
res=[]
for n,u,t in items:
 rec,data=probe('r3_'+n,u,t);res.append(rec)
 if t=='pdf' and rec['usable']:
  from pypdf import PdfReader
  p=RAW/('r3_'+n+'.pdf');rr=PdfReader(p)
  (RAW/('r3_'+n+'_fulltext.txt')).write_text('\n\n'.join(f'===== PDF PAGE {i+1} =====\n'+(v.extract_text() or '') for i,v in enumerate(rr.pages)),encoding='utf8')
 if t=='json' and isinstance(data,dict):print('OA_URL',data.get('open_access'),data.get('best_oa_location'))
 if t=='html' and isinstance(data,str):print('LINKS',re.findall(r'href=["\x27]([^"\x27]+)',data)[-20:])
(RAW/'r3_extra_sources.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf8')
