"""Standalone scientific learning curves; descriptive, no model selection."""
from pathlib import Path
import json,sys
from statistics import mean
root=Path(__file__).absolute().parent
sys.path.insert(0,str(root.parents[1]/'work/plot_deps'))
import plotly.graph_objects as go
from plotly.subplots import make_subplots
B=json.loads((root/'results/B.json').read_text());rows=B['per_event'];curves=B['per_fit_curve'];steps=[50,100,250,500,1000]
titles=['Catastrophic Top1: train BCE','Catastrophic Top1: train recall','Catastrophic Top1: risk percentile','Heldout: original weighted BCE','Heldout: fixed-veto utility (mm)','Train: catastrophic vs safe margin']
fig=make_subplots(rows=2,cols=3,subplot_titles=titles,vertical_spacing=.22,horizontal_spacing=.1)
colors={'R0':'#2374ab','R-sham':'#bc6c25','R1':'#2a9d8f'}
metrics=['weighted_positive_BCE','recall_logit0','risk_rank_percentile_in_train_BTop1']
for arm,color in colors.items():
 for i,key in enumerate(metrics):
  v=[]
  for step in steps:
   rr=[r for r in rows if r['arm']==arm and r['step']==step];by={}
   for r in rr:by.setdefault(r['scene_id'],[]).append(r[key])
   v.append(mean(mean(x) for x in by.values()))
  fig.add_trace(go.Scatter(x=steps,y=v,mode='lines+markers',name=arm,legendgroup=arm,showlegend=i==0,line=dict(color=color)),row=1,col=i+1)
 for i,key in enumerate(['val_weighted_BCE','val_diagnostic_U']):
  value=[mean(r[key] for r in curves if r['arm']==arm and r['step']==step)*(1000 if i==1 else 1) for step in steps]
  fig.add_trace(go.Scatter(x=steps,y=value,mode='lines+markers',name=arm,legendgroup=arm,showlegend=False,line=dict(color=color)),row=2,col=i+1)
 v=[]
 for step in steps:
  rr=[r for r in rows if r['arm']==arm and r['step']==step];by={}
  for r in rr:by.setdefault(r['scene_id'],[]).append(r['margin_vs_safe_median'])
  v.append(mean(mean(x) for x in by.values()))
 fig.add_trace(go.Scatter(x=steps,y=v,mode='lines+markers',name=arm,legendgroup=arm,showlegend=False,line=dict(color=color)),row=2,col=3)
fig.update_xaxes(title_text='Continuous training updates');fig.update_yaxes(type='log',row=1,col=1);fig.update_yaxes(range=[-.05,1.05],row=1,col=2);fig.update_yaxes(range=[0,103],row=1,col=3)
fig.update_layout(template='plotly_white',width=1350,height=850,title='WF frozen risk learning curves — diagnostic only; original checkpoints retained',margin=dict(t=110,b=135),font=dict(size=12))
fig.add_annotation(x=.5,y=-.19,xref='paper',yref='paper',showarrow=False,text='Train: equal weight over 3 dangerous scenes, 22 repeated action-model observations per step.<br>Heldout: descriptive fixed-B40 policy; actual risk stopping uses weighted BCE. Logit0 is a diagnostic cutoff.',font=dict(size=12))
fig.write_html(root/'learning_curves.html',include_plotlyjs=True,full_html=True)
print('STANDALONE_SCIENTIFIC_CURVES_HTML_READY')
