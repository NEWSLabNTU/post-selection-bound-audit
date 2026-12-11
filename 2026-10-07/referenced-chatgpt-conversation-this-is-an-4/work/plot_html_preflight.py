from pathlib import Path
import sys
workspace=Path(__file__).absolute().parents[1];sys.path.insert(0,str(workspace/'work/plot_deps'))
import plotly.graph_objects as go
folder=workspace/'work/plot_preview';folder.mkdir(parents=True,exist_ok=True)
figure=go.Figure(go.Scatter(x=[50,100,250,500,1000],y=[0,1,2,2.5,3],mode='lines+markers'))
figure.update_layout(title='Renderer preflight only: synthetic values',width=1000,height=600,template='plotly_white')
figure.write_html(folder/'index.html',include_plotlyjs=True,full_html=True)
print('OFFLINE_HTML_RENDERER_READY')
