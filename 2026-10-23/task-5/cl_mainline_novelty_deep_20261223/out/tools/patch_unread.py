# -*- coding: utf-8 -*-
import io,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p=os.path.join(R,'tools','unread.py'); s=io.open(p,encoding='utf-8').read()
a="L=[]\nfor v in seen.values(): v['state']=st(v['why'])"
assert s.count(a)==1
s=s.replace(a,"""DROP=re.compile('|'.join(l.strip() for l in io.open(os.path.join(M,'unread_drop.txt'),encoding='utf-8') if l.strip()))
hit={k:v['title'] for k,v in seen.items() if DROP.search(v['title'])}; print('listed in 3.1 or 3.2, or duplicate:',len(hit))
for k in hit: del seen[k]
seen['2401.10313']={'id':'arXiv:2401.10313','title':'Hacking Predictors Means Hacking Cars: Using Sensitivity Analysis to Identify Trajectory Prediction Vulnerabilities for Autonomous Driving Security','why':'body saved, not read'}
"""+a)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p=os.path.join(R,'tools','build_report.py'); s=io.open(p,encoding='utf-8').read()
a="'kang2008koreascience':'Pre- and Post-Processors"
assert s.count(a)==1
s=s.replace(a,"""'turmakhan2026cascaded':'Cascaded Retrieval with Cross-Modal Query Refinement for Efficient Visual Document Search','guo2026onlineresidual':'Deploying Embodied Model with Online Residual Imitation',
'tang2026preferenceflow':'PreferenceFlow: Test-Time Guidance of Flow-Matching Robot Policies from Human Interventions','sepsis2026harmon':'A machine learning model for in-hospital mortality prediction in patients with sepsis-related myocardial injury',
'zhou2026qgf':'Test-Time Gradient Guidance of Flow Policies in Reinforcement Learning','safetta2026':'SAFE-TTA: Selective Agreement-Aware Fusion for Enhanced Test-Time Augmentation',
"""+a)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
