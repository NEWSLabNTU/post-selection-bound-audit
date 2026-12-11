"""Standalone scientific plot: inner-locked curves versus descriptive OOF curves."""
from pathlib import Path
import json,csv,sys
ROOT=Path(__file__).absolute().parent
sys.path.insert(0,str(ROOT.parents[1]/'work/plot_deps'))
import plotly.graph_objects as go
from plotly.subplots import make_subplots

summary=json.loads((ROOT/'results/tables/summary.json').read_text(encoding='utf-8'))
descriptive=list(csv.DictReader((ROOT/'results/tables/descriptive_curves.csv').open(encoding='utf-8')))
fig=make_subplots(rows=2,cols=3,subplot_titles=['SF: mean U','SF: catastrophic / executed','SF: worst5% U','WF: mean U','WF: catastrophic / executed','WF: worst5% U'],horizontal_spacing=.09,vertical_spacing=.2)
colors={'R0':'#2672b1','R-sham':'#a073a8','R1':'#d45224'}
for row,model in enumerate(['SF','WF'],1):
    for arm,color in colors.items():
        for control in [False,True]:
            name=arm+'_score_control' if control else arm
            main=sorted([r for r in summary['main_curves'] if (r['model'],r['arm'])==(model,name)],key=lambda r:r['B_swap_retention'])
            primary=next(r for r in summary['main'] if (r['model'],r['arm'])==(model,name))
            for col,key,scale in [(1,'mean_U',1000),(2,'cat_executed',100),(3,'worst5',1000)]:
                fig.add_trace(go.Scatter(x=[100*r['B_swap_retention'] for r in main],y=[None if r[key] is None else r[key]*scale for r in main],mode='lines+markers',name=name+' inner-locked',legendgroup=name,showlegend=row==1 and col==1,line=dict(color=color,width=1.5 if control else 3,dash='dash' if control else 'solid'),marker=dict(size=5),customdata=[[r['target_retention']*100,r['overall_swap_rate']*100] for r in main],hovertemplate='B retention %{x:.1f}%<br>metric %{y:.3f}<br>inner target %{customdata[0]:.0f}%<br>overall swap %{customdata[1]:.1f}%<extra>%{fullData.name}</extra>'),row=row,col=col)
                fig.add_trace(go.Scatter(x=[primary['B_swap_retention']*100],y=[None if primary[key] is None else primary[key]*scale],mode='markers',name=name+' primary',legendgroup=name,showlegend=False,marker=dict(color=color,symbol='diamond' if control else 'star',size=7 if control else 13)),row=row,col=col)
    for arm in ['R0','R-sham','R1','score']:
        rr=[r for r in descriptive if (r['model'],r['arm'])==(model,arm)]
        for col,key,scale in [(1,'mean_U',1000),(2,'cat_executed',100),(3,'worst5',1000)]:
            fig.add_trace(go.Scatter(x=[float(r['B_swap_retention'])*100 for r in rr],y=[None if not r[key] else float(r[key])*scale for r in rr],mode='lines',name=arm+' descriptive OOF',legendgroup=arm if arm!='score' else 'score',showlegend=row==1 and col==1,line=dict(color=colors.get(arm,'#333333'),width=1,dash='dot'),opacity=.55),row=row,col=col)
    for col in range(1,4):
        fig.update_xaxes(title_text='Actual B-swap retention (%)',range=[0,103],row=row,col=col)
        fig.update_yaxes(title_text='Catastrophic / executed (%)' if col==2 else 'Utility (mm)',row=row,col=col)
        if col!=2:fig.add_hline(y=0,line_width=1,line_color='#777',row=row,col=col)
fig.update_layout(title='Selection-conditioned risk | solid/dash: inner-locked; dotted: descriptive OOF',height=960,width=1450,template='plotly_white',font=dict(size=12),legend=dict(orientation='h',y=-.18),margin=dict(b=180))
fig.write_html(ROOT/'risk_coverage.html',include_plotlyjs=True,full_html=True)
print('RC_PLOT_SAVED')
