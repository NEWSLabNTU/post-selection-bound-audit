# -*- coding: utf-8 -*-
import io,re
p='tools/build_report.py'; s=io.open(p,encoding='utf-8').read()
s=re.sub(r"TI=\{.*?\}\nAU=\{.*?\}","""TI={'zhang2025panicl':'PANICL: Mitigating Over-Reliance on Single Prompt in Visual In-Context Learning','he2026retrievalnotenough':'FreshCast: Timely and Complementary Retrieval for Frozen Time Series Forecasters',
'egusphere2026d393':'Enhancing hydrological hazard early warning: A 60-day streamflow forecasting framework integrating deep learning and process-based modeling',
'hess2025d2023':'Deep-learning-based sub-seasonal precipitation and streamflow ensemble forecasting over the source region of the Yangtze River',
'kang2008koreascience':'Pre- and Post-Processors of Ensemble Streamflow Prediction System（韩文）'}
AU={'zhang2025panicl':'Jiahao Zhang','egusphere2026d393':'Zhijie Liu','hess2025d2023':'Ningpeng Dong','kang2008koreascience':'Tae-Ho Kang'}""",s,flags=re.S)
s=s.replace("""t=[]
    for k in need:
        p=next""","""t=[]; t2=[]
    for k in need+[x for x in say if x not in need]:
        p=next""")
s=s.replace("        t.append('- %s（%s，%s；%s）：%s。'%(ti,au,q0.get('year',''),i0,say[k]))\n    V['CSTAR']='\\n'.join(t);","        (t if k in need else t2).append('- %s（%s，%s；%s）：%s。'%(ti,au,q0.get('year',''),i0,say[k]))\n    V['CSTAR']='\\n'.join(t); V['CNONE']='\\n'.join(t2);")
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p='records/main/sec3_unread.md'; s=io.open(p,encoding='utf-8').read()
if '{{CNONE}}' not in s: s=s.replace('- dauner2023parting（','{{CNONE}}\n- dauner2023parting（')
for k in ('dauner2023parting','liu2021robust','kothari2022safety','saadatnejad2022deposit','zhai2023admlp','li2023egostatus','chu2026diverse'):
    s=re.sub(r'- %s（(.*?)）：'%k,r'- \1：',s)
s=s.replace('- Diverse Yet Consistent，2026：','- Diverse Yet Consistent: Context-Guided Diffusion with Energy-Based Joint Refinement for Multi-Agent Motion Prediction，2026：').replace('- Towards Robust and Adaptive Motion Forecasting，2021：','- Towards Robust and Adaptive Motion Forecasting: A Causal Representation Perspective，2021：')
io.open(p,'w',encoding='utf-8',newline='\n').write(s); print('ok')
