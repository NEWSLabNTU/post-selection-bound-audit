"""Check every plotted measurement against committed summary; no browser needed."""
from bootstrap import *
import numpy as np
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);s=read(root/'tables/summary.json');plots=root/'figures'
    specs=[('mean_U',1000),('oracle_percentile',1),('cat_action_recall_0p1',100),('cat_action_recall_0p5',100),('worst5pct_U',1000),('worst10pct_U',1000)]
    traces_checked=0;bands_checked=0
    for name in plan['models']:
        f=read(plots/(name+'_learning_curves.plotly.json'));traces=[t for t in f['data'] if t.get('mode')=='lines+markers']
        assert len(traces)==12
        for part in ('train','test'):
            actual=[t for t in traces if t['legendgroup']==part];assert len(actual)==6
            for trace,(key,scale) in zip(actual,specs):
                rows=[next(x for x in s['curves'] if x['model']==name and x['part']==part and x['step']==step) for step in plan['checkpoints']]
                expected=[x[key]*scale for x in rows]
                assert trace['x']==plan['checkpoints'] and np.array_equal(trace['y'],expected);traces_checked+=1
        bands=[t for t in f['data'] if t.get('fill')=='toself'];assert len(bands)==2
        for part,band in zip(('train','test'),bands):
            rows=[next(x for x in s['curves'] if x['model']==name and x['part']==part and x['step']==step) for step in plan['checkpoints']]
            expected=[x['U_CI95'][1]*1000 for x in rows]+[x['U_CI95'][0]*1000 for x in rows[::-1]]
            assert band['x']==plan['checkpoints']+plan['checkpoints'][::-1] and np.array_equal(band['y'],expected)
            bands_checked+=1
        html=(plots/(name+'_learning_curves.html')).read_text(encoding='utf-8')
        assert 'Plotly.newPlot' in html and 'plotly.js v2.35.2' in html
    write(root/'audit/figure_data_audit.json',dict(passed=True,measurement_traces_checked=traces_checked,confidence_bands_checked=bands_checked,
        checkpoints=[50,100,250,500,1000],data_match_committed_summary=True,offline_embedded_plotly=True,
        browser_visual_QA_performed=False,browser_preview_access='permission_denied_no_bypass'))
    print('FIGURE_TRACE_DATA_AUDIT_PASSED',traces_checked)
if __name__=='__main__':main()
