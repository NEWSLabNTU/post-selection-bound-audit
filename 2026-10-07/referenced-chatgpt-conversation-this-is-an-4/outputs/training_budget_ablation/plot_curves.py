"""Offline scientific Plotly learning curves; no CDN, no checkpoint selection."""
from pathlib import Path
import json,sys
here=Path(__file__).absolute().parent;workspace=here.parents[1]
sys.path.insert(0,str(workspace/'work/plot_deps'))
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from plotly.offline import get_plotlyjs

def main():
    plan=json.loads((here/'plan.json').read_text());root=Path(plan['run_root']);summary=json.loads((root/'tables/summary.json').read_text())
    steps=plan['checkpoints'];figures=root/'figures';figures.mkdir(parents=True,exist_ok=True)
    colors={'train':'#2473b9','test':'#df7625'};html=[]
    specs=[('mean_U','Mean utility (mm)',1000),('oracle_percentile','Oracle action percentile (lower better)',1),
        ('cat_action_recall_0p1','Catastrophic-action recall D < -0.1m (%)',100),
        ('cat_action_recall_0p5','Catastrophic-action recall D < -0.5m (%)',100),
        ('worst5pct_U','Worst 5% scene utility (mm)',1000),('worst10pct_U','Worst 10% scene utility (mm)',1000)]
    for name in ('SF','WF'):
        fig=make_subplots(rows=3,cols=2,subplot_titles=[s[1] for s in specs],vertical_spacing=.11,horizontal_spacing=.11)
        for part in ('train','test'):
            rows=[next(x for x in summary['curves'] if x['model']==name and x['part']==part and x['step']==step) for step in steps]
            label='Train (4 folds x 3 seeds / scene)' if part=='train' else 'OOF (3 seeds / scene)'
            for i,(key,title,scale) in enumerate(specs):
                rr=i//2+1;cc=i%2+1
                if key=='mean_U':
                    low=[x['U_CI95'][0]*scale for x in rows];high=[x['U_CI95'][1]*scale for x in rows]
                    fig.add_trace(go.Scatter(x=steps+steps[::-1],y=high+low[::-1],fill='toself',
                        fillcolor='rgba(36,115,185,.10)' if part=='train' else 'rgba(223,118,37,.10)',
                        line=dict(width=0),showlegend=False,hoverinfo='skip'),row=rr,col=cc)
                fig.add_trace(go.Scatter(x=steps,y=[x[key]*scale if x[key] is not None else None for x in rows],
                    mode='lines+markers',name=label,legendgroup=part,showlegend=i==0,
                    line=dict(color=colors[part],width=3),marker=dict(size=8,symbol='circle' if part=='train' else 'square'),
                    hovertemplate='Updates %{x}<br>'+title+': %{y:.3f}<extra>'+part+'</extra>'),row=rr,col=cc)
        fig.update_xaxes(type='log',tickmode='array',tickvals=steps,ticktext=[str(s) for s in steps],title_text='Updates',showgrid=True)
        fig.update_yaxes(showgrid=True,zeroline=True,zerolinecolor='#777',zerolinewidth=1)
        fig.update_layout(width=1300,height=1100,template='plotly_white',font=dict(family='Arial',size=13),
            title=dict(text=name+' fixed-budget selector: train-OOF learning curves',x=.5,y=.99),
            legend=dict(orientation='h',x=.5,xanchor='center',y=1.07),margin=dict(t=140,b=80,l=75,r=60))
        fig.add_annotation(text='Five predeclared checkpoints only. U band: 95% scene-bootstrap CI conditional on fitted models. No OOF checkpoint selection.',
            xref='paper',yref='paper',x=.5,y=-.075,showarrow=False,font=dict(size=11))
        fig.write_json(figures/(name+'_learning_curves.plotly.json'))
        # Each HTML is standalone and uses offline embedded Plotly, SVG traces.
        fig.write_html(figures/(name+'_learning_curves.html'),include_plotlyjs=True,full_html=True,
            config=dict(displaylogo=False,toImageButtonOptions=dict(format='svg',filename=name+'_learning_curves',width=1300,height=1100)))
        html.append(fig.to_html(include_plotlyjs=False,full_html=False,config=dict(displaylogo=False)))
    overview='<!doctype html><html><head><meta charset="utf-8"><title>SF/WF training-budget diagnosis</title><script>'+get_plotlyjs()+'</script></head><body style="margin:24px;font-family:Arial;color:#233244">'
    overview+='<h1>SF / WF training-budget learning curves</h1><p>CPU only. Frozen184D and original2BCE+RankNet. All30 trajectories reach1000 updates. OOF is diagnostic only; no best checkpoint is selected.</p>'
    overview+=''.join(html)+'</body></html>'
    (figures/'learning_curves.html').write_text(overview,encoding='utf-8')
    print('OFFLINE_SCIENTIFIC_LEARNING_CURVES_COMPLETE',flush=True)

if __name__=='__main__':main()
