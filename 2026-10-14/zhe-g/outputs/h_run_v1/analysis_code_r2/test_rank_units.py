"""Authorized r2 tests. Artificial data only; no real gains or forward values read."""
import sys, math, json, copy, csv, io, importlib.util, re
from fractions import Fraction
from pathlib import Path
import numpy as np
import analyze as an

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('original_analyze',HERE.parent/'analysis_code'/'analyze.py')
old=importlib.util.module_from_spec(spec); spec.loader.exec_module(old)

def artificial():
    definitions=[
        ([0,0,1],[1,1,2],[0,1],[0,0,1],2.,10.),
        ([0,2],[1,9],[0,2],[0,2],8.,20.),
        ([2],[1],[2],[2],10.,30.),
        ([3],[10],[3],[3],0.,0.)]
    wins=[]; rows=[]
    for w,(o,dec,legal,objects,bt,bm) in enumerate(definitions):
        wins.append(dict(sid='synthetic_%d'%w,o=np.array(o),dec=np.array(dec),legal=np.array(legal),
                         obj_rank0=np.array(objects),Jb=dict(top1=bt,minADE6=bm)))
        rows.append(dict(D=np.array([float(j+1+w) for j in range(len(o))]),
                         Dr=np.array([0.25*(j+1+w) for j in range(len(legal))]),
                         Dp=np.array([[0.1*(j+1)*(d+1)*(w+1) for j in range(len(objects))] for d in range(5)])))
    return wins,rows

ADDED={'mean_mm','abs_mean_mm','baseline_mean_m','baseline_mean_mm','relative','relative_pct','relative_status'}
def remove_added(tables):
    result=copy.deepcopy(tables)
    for kind,rows in result.items():
        for r in rows:
            for k in list(r):
                if k in ADDED or (kind=='delete' and k=='windows'): del r[k]
    return result

def run():
    wins,rows=artificial(); K=5
    original=old.rank_tables(wins,rows,K)
    for metric in ('top1','minADE6'):
        t=an.rank_tables(wins,rows,K); an.add_rank_units(wins,t,metric)
        assert json.dumps(remove_added(t),sort_keys=True)==json.dumps(original,sort_keys=True)
        for kind,rr in t.items():
            for r in rr:
                chosen=[]
                for w,x in enumerate(wins):
                    if kind=='swap':
                        pairs=list(zip(x['o'].tolist(),x['dec'].tolist()))
                        use=any((r['out_rank']=='all' or o+1==r['out_rank']) and
                                (r['in_decile']=='all' or d==r['in_decile']) for o,d in pairs)
                    else:
                        source=x['legal'] if kind=='delete' else x['obj_rank0']
                        use=(r['rank']-1) in source.tolist()
                    if use: chosen.append(w)
                assert r['windows']==len(chosen)
                if not chosen:
                    assert r['relative_status']=='no_windows'
                    assert r['baseline_mean_m'] is None and r['relative'] is None
                    continue
                exact=sum((Fraction(wins[w]['Jb'][metric]) for w in chosen),Fraction(0))/len(chosen)
                assert r['baseline_mean_m']==float(exact)
                key='abs_mean' if kind=='shift' else 'mean'
                assert r[key+'_mm']==r[key]*1000.
                assert r['baseline_mean_mm']==float(exact)*1000.
                if exact==0:
                    assert r['relative_status']=='undefined' and r['relative'] is None and r['relative_pct'] is None
                else:
                    assert math.isclose(r['relative'],float(Fraction(r[key])/exact),rel_tol=1e-14,abs_tol=1e-14)
                    assert r['relative_pct']==r['relative']*100.
        # Unequal event multiplicities must not weight the baseline by events.
        example=next(r for r in t['swap'] if r['out_rank']==1 and r['in_decile']==1)
        expected=5. if metric=='top1' else 15.
        assert example['windows']==2 and example['n']==3 and example['baseline_mean_m']==expected
        for rank in range(1,K+1):
            entries=[r for r in t['shift'] if r['rank']==rank]
            assert len({(r['windows'],r['baseline_mean_m']) for r in entries})==1
        text='\n'.join(an.render_rank_units(metric,t))+'\n'
        assert '分母基线均值 (mm)' in text and '相对值 (%)' in text
        assert '未定义（分母为 0）' in text and '—（仅计数）' in text
        # CSV columns and JSON fields contain explicit mm, relative, denominator and windows.
        for kind,rr in t.items():
            b=io.StringIO(); writer=csv.DictWriter(b,fieldnames=list(rr[0])); writer.writeheader(); writer.writerows(rr)
            header=next(csv.reader(io.StringIO(b.getvalue())))
            assert all(k in header for k in ('baseline_mean_m','baseline_mean_mm','relative','relative_pct','windows'))
            assert ('abs_mean_mm' if kind=='shift' else 'mean_mm') in header
        print('PASS rank units %s: exact equal-window denominators, mm/relative, empty/zero cells, preserved old fields, delta pairing, headers/rendering'%metric)
    tt=an.rank_tables(wins,rows,K); tm=copy.deepcopy(tt)
    an.add_rank_units(wins,tt,'top1'); an.add_rank_units(wins,tm,'minADE6')
    a=next(r for r in tt['swap'] if r['out_rank']==1 and r['in_decile']==1)
    b=next(r for r in tm['swap'] if r['out_rank']==1 and r['in_decile']==1)
    assert a['baseline_mean_m']==5. and b['baseline_mean_m']==15.
    assert math.isclose(a['relative'],3*b['relative'])
    print('PASS WF metric-specific denominators: distinct Top-1 and minADE@6 baselines')
    # Test a zero numerator with a positive denominator separately from undefined.
    z=an.rank_tables(wins,rows,K)
    for rr in z.values():
        for r in rr:
            if 'mean' in r and r['mean'] is not None: r['mean']=0.
            if 'abs_mean' in r and r['abs_mean'] is not None: r['abs_mean']=0.
    an.add_rank_units(wins,z,'top1')
    assert all(r['relative']==0. for rr in z.values() for r in rr if r['relative_status']=='ok')
    print('PASS zero numerator with positive baseline remains a defined zero')
    print('NEW TESTS 4  PASSED 4  FAILED 0')

if __name__=='__main__':
    assert sys.dont_write_bytecode
    run()
