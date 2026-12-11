"""Standalone scientific RC plots; descriptive lines never choose deployment thresholds."""
from pathlib import Path
import sys,csv,json
ROOT=Path(__file__).absolute().parent
sys.path.insert(0,str(ROOT.parents[1]/'work/plot_deps'))
import plotly.graph_objects as go
from plotly.subplots import make_subplots
summary=json.loads((ROOT/'results/tables/summary.json').read_text(encoding='utf-8'))
descriptive=list(csv.DictReader((ROOT/'results/tables/descriptive_curves.csv').open(encoding='utf-8')))
colors={'score_veto':'#1f77b4','risk_veto':'#d62728'}
fig=make_subplots(rows=2,cols=3,subplot_titles=['SF: mean U','SF: catastrophic / executed','SF: worst5% U','WF: mean U','WF: catastrophic / executed','WF: worst5% U'],horizontal_spacing=.09,vertical_spacing=.19)
for row,model in enumerate(['SF','WF'],1):
    for kind in ['score','risk']:
        arm=kind+'_veto';main=[r for r in summary['main_curves'] if r['model']==model and r['arm']==arm];main.sort(key=lambda r:r['B_swap_retention'] or 0)
        desc=[r for r in descriptive if r['model']==model and r['kind']==kind]
        for col,key,dkey,scale in [(1,'mean_U','mean_U',1000),(2,'cat_executed','cat_executed',100),(3,'worst5','worst5',1000)]:
            fig.add_trace(go.Scatter(x=[100*r['B_swap_retention'] for r in main],y=[None if r[key] is None else scale*r[key] for r in main],mode='lines+markers',name=arm+' · inner-locked',legendgroup=kind,showlegend=row==1 and col==1,line=dict(color=colors[arm],width=3),customdata=[[r['target_retention']*100,r['overall_swap_rate']*100] for r in main],hovertemplate='B retention %{x:.1f}%<br>value %{y:.3f}<br>inner target %{customdata[0]:.0f}%<br>overall swaps %{customdata[1]:.1f}%<extra>%{fullData.name}</extra>'),row=row,col=col)
            fig.add_trace(go.Scatter(x=[float(r['coverage'])*100 for r in desc],y=[None if not r[dkey] else float(r[dkey])*scale for r in desc],mode='lines',name=arm+' · descriptive OOF',legendgroup=kind,showlegend=row==1 and col==1,line=dict(color=colors[arm],width=1,dash='dot'),opacity=.55),row=row,col=col)
            primary=next(r for r in summary['main'] if r['model']==model and r['arm']==arm)
            fig.add_trace(go.Scatter(x=[primary['B_swap_retention']*100],y=[None if primary[key] is None else primary[key]*scale],mode='markers',name=arm+' · primary operating point',legendgroup=kind,showlegend=row==1 and col==1,marker=dict(color=colors[arm],symbol='star',size=15,line=dict(color='white',width=1))),row=row,col=col)
            fig.update_xaxes(title_text='B-swap retention (%)',range=[0,103],row=row,col=col)
            fig.update_yaxes(title_text='Catastrophic (%)' if col==2 else 'Utility (mm)',row=row,col=col)
            if col!=2:fig.add_hline(y=0,line_color='#777',line_width=1,row=row,col=col)
fig.update_layout(height=850,width=1350,title='Risk veto: inner-locked main curves and descriptive OOF curves',template='plotly_white',legend=dict(orientation='h',y=-.15),margin=dict(b=140),font=dict(size=13))
fig.write_html(ROOT/'risk_coverage.html',include_plotlyjs=True,full_html=True)
print('RC_PLOT_SAVED')
