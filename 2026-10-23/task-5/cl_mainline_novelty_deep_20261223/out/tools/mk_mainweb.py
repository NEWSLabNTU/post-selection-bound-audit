"""Write my own WebSearch calls (typed from the session record) as one log file."""
import io,json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S='standard'; X='extended'
W=[(S,10,'"Who are my neighbors" "perception model for selecting neighbors of pedestrians in crowds" Yang Shabo Qureshi Peters pdf'),
(S,10,'"ARNet: Adaptive Refinement Network Using Context Filter for Motion Forecasting" CVCI 2024'),
(S,10,'"Scalable Trajectory Prediction via Local Neighborhood Interactions" IEEE Open Journal of Intelligent Transportation Systems Tan pdf'),
(S,10,'Diaz "Regularizing ad hoc retrieval scores" CIKM 2005 pdf ciir umass'),
(S,10,'frozen trajectory predictor agent selection versus post-hoc output residual correction same information comparison motion forecasting'),
(S,10,'which neighboring agents to include input selection pretrained motion forecasting model "output correction" OR "residual correction" baseline trajectory prediction agent dropping test time'),
(X,10,'input selection vs output correction frozen model "same information" control "without changing the input" gain attributable post-processing baseline forecasting'),
(S,10,'Bouveresse Massart 1996 "Standardization of Near-Infrared Spectrometric Instruments" slope/bias correction of predicted values F-test decide whether piecewise direct standardization of spectra is necessary'),
(S,10,'calibration transfer NIR "slope and bias correction" sufficient without spectral standardization PDS not necessary same transfer standards comparison open access pdf'),
(S,10,'"slope/bias correction" "piecewise direct standardization" near-infrared "instead of" univariate correction predicted values sufficient when difference between instruments is simple thesis OR review pdf'),
(S,10,'near infrared calibration transfer study concludes slope/bias correction of predictions as good as spectral standardization (DS, PDS), "standardization was not necessary" OR "bias correction was sufficient" protein grain spectrometers'),
(S,10,'Fearn "Standardisation and calibration transfer for near infrared instruments: a review" slope bias adjustment of predictions versus correcting spectra when is simple correction enough'),
(X,9,'pretrained motion forecasting model maximum number of agents input truncated nearest neighbors swap agent choose which agents to feed improves prediction without retraining'),
(S,10,'trajectory prediction frozen model neighbor selection gain "bias correction" OR "bias prediction" output shift same features control experiment selecting agents versus correcting predicted trajectory'),
(S,10,'test-time agent subset selection trajectory transformer frozen Wayformer MTR input agents relevance "post-hoc" correction baseline arXiv 2026'),
(S,10,'Peisen Yang Tongji leave-one-agent-out sensitivity neighbor selection vehicle motion forecasting frozen forecaster preprint SSRN OR Preprints.org OR TechRxiv OR arXiv'),
(X,10,'which surrounding vehicles matter frozen trajectory predictor budget top-K agents oracle subset selection inference "selecting agents" improves ADE pretrained forecaster agent-removal negative influence neighbors 2025 2026'),
(X,9,'removing harmful agents from input of pretrained trajectory prediction model improves accuracy compared with correcting output offset preprint techrxiv OR preprints.org OR ssrn OR openreview')]
with io.open(os.path.join(R,'records','searchlog','main_web.jsonl'),'w',encoding='utf-8',newline='\n') as f:
    for m,n,q in W: f.write(json.dumps({'time':'2026-12-23','who':'main_web','kind':'search','scope':'1-4','channel':'websearch('+m+')','query':q,'from':None,'to':None,'hits':None,'returned':n,'status':'ok'},ensure_ascii=False)+'\n')
print(len(W))
