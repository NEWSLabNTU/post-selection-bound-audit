# -*- coding: utf-8 -*-
import io
p='tools/build_report.py'; s=io.open(p,encoding='utf-8').read()
if "V['CSTAR']" not in s:
    s=s.replace("    V['QLIST']=rdx","""    import subprocess
    o=subprocess.run([sys.executable,'-I',os.path.join(R,'tools','denoms.py'),'-l'],capture_output=True).stdout.decode('utf-8','replace')
    need=[l.split()[2] for l in o.splitlines() if l.startswith('C*')]
    say={l.split('|')[0]:l.rstrip('\\n').split('|')[1] for l in io.open(os.path.join(M,'cstar.txt'),encoding='utf-8') if l.strip()}
    miss=[k for k in need if k not in say]
    if miss: print('CSTAR missing',miss)
    m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8')); t=[]
    for k in need:
        p=next((p for p in m['papers'].values() if k in p['keys']),None)
        if not p or k not in say: continue
        q0=p['opened_by'][0]; i=[x for x in p['ids'] if x][:1]; ti=TI.get(k,p['title']); au=AU.get(k,q0.get('first_author') or '')
        i0=(i[0] if i else ''); i0=('arXiv:'+i0) if re.match(r'^\\d{4}\\.\\d{4,5}$',i0) else i0
        t.append('- %s（%s，%s；%s）：%s。'%(ti,au,q0.get('year',''),i0,say[k]))
    V['CSTAR']='\\n'.join(t); V['UNREAD']=rdx('unread_list.md')
    V['QLIST']=rdx""",1)
    s=s.replace("def rdx(n):","""TI={'zhang2025panicl':'PANICL','he2026retrievalnotenough':'FreshCast: Timely and Complementary Retrieval for Frozen Time Series Forecasters'}
AU={}
def rdx(n):""",1)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p='records/main/sec3_unread.md'; s=io.open(p,encoding='utf-8').read()
a=s.index('- Neuro-Simulator'); b=s.index('\n\n### 3.4')
s=s[:a]+'- 下面几篇只有一侧，没有见到两侧比较：Neuro-Simulator（arXiv:2612.07028）、Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient（arXiv:2405.13152）、R-Pred（arXiv:2211.08609）、Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs（arXiv:2606.26424）、GEAR（arXiv:2609.13778）、Vehicle Trajectory Prediction via Neural Fusion of Multiple EKF-Based Trajectory Candidates（arXiv:2609.19813）、Velocity Re-estimation Amplifies Motion Forecasting Errors under Tracking Noise（arXiv:2612.02303）、Improving Multi-Agent Motion Prediction With Heuristic Goals and Motion Refinement（Conde 等，CVPR 2023 Workshop）。'+s[b:]
io.open(p,'w',encoding='utf-8',newline='\n').write(s); print('ok')
