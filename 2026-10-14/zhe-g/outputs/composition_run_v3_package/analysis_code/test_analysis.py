"""Synthetic-only analysis tests. No server, real J, or previous gains are read.
r2: real city labels, type families, recomputed-budget source deletion, swap role, closed npz handles."""
import csv
import gzip
import itertools
import json
import math
import tempfile
import unittest
from pathlib import Path
import numpy as np
from scipy.stats import t
import cstats as cs
import analyze as an


class StatisticsTests(unittest.TestCase):
    def test_em_exhaustive(self):
        for v in [[-.3],[.2],[-.2,.3,.3,0],[1,-2,3,4,-1]]:
            for m in range(1,len(v)+1):
                expected=np.mean([max(0,max(v[i] for i in idx)) for idx in itertools.combinations(range(len(v)),m)])
                self.assertAlmostEqual(cs.E_M(v,m),expected,places=14)
        with self.assertRaises(ValueError):cs.E_M([1],2)

    def test_em_large_exact_rational(self):
        from fractions import Fraction
        v=[Fraction(i-700,10000) for i in range(1404)];N=len(v);M=64
        expected=sum(max(Fraction(0),x)*Fraction(math.comb(N-j-1,M-1),math.comb(N,M)) for j,x in enumerate(reversed(v)))
        self.assertAlmostEqual(cs.E_M([float(x) for x in v],M),float(expected),places=14)

    def test_ratio_of_sums_and_multiplicity(self):
        draws=np.array([[0,0],[1,1],[0,1]])
        C=cs.counts(draws,2);self.assertEqual(C.tolist(),[[2,0],[0,2],[1,1]])
        p,r=cs.ratio_cell([1,10],[1,100],[1,1],C)
        self.assertAlmostEqual(p['point'],11/101);self.assertFalse(math.isclose(p['point'],.55))
        self.assertTrue(np.allclose(r,[1,.1,11/101]))

    def test_zero_denominator_and_empty_draw(self):
        C=np.array([[1,1],[0,2],[2,0]])
        p,_=cs.ratio_cell([1,0],[1,0],[1,0],C)
        self.assertEqual(p['boot_no_windows'],1);self.assertIsNone(p['ci_low'])
        q,_=cs.ratio_cell([1,1],[0,0],[1,1],C)
        self.assertEqual(q['status'],'undefined');self.assertEqual(q['sum_num'],2)
        e,_=cs.ratio_cell([0,0],[0,0],[0,0],C)
        self.assertEqual(e['status'],'no_windows')

    def test_linearized_t_and_concentration(self):
        C=np.array([[1,1],[2,0],[0,2]])
        p,_=cs.ratio_cell([1,3],[1,1],[1,1],C,['A','B'])
        self.assertEqual(p['t_se'],1);self.assertEqual(p['t_df'],1)
        self.assertAlmostEqual(p['t_ci_low'],2-t.ppf(.975,1))
        self.assertEqual(p['G_c'],2);self.assertEqual(p['G_eff'],2);self.assertEqual(p['max_group_share'],.5)

    def test_weighted_quantile_and_bootstrap(self):
        v=np.array([1,2,5,8,8]);w=np.array([1,3,2,1,2.]);g=np.array([0,0,1,1,2])
        self.assertEqual(cs.weighted_quantile(v,w,.5),5)
        C=np.array([[1,1,1],[2,0,1],[0,3,0],[0,0,0]])
        for q in [.5,.9,.99]:
            result=cs.bootstrap_quantiles(v,w,g,C,q)
            for i,c in enumerate(C):
                expected=cs.weighted_quantile(v,w*c[g],q)
                if expected is None:self.assertTrue(np.isnan(result[i]))
                else:self.assertEqual(result[i],expected)

    def test_distribution_relative_and_upper_tail(self):
        v=np.array([-.1,.3,.5]);w=np.array([.5,.5,1.]);g=np.array([0,0,1]);C=np.array([[1,1],[2,0],[0,2]])
        out,reps=cs.distribution(v,w,g,C,np.array([1.,1.,2.]))
        self.assertAlmostEqual(out['signed']['point'],.3)
        self.assertAlmostEqual(out['abs']['point'],.35)
        self.assertAlmostEqual(out['positive_mean']['point'],.325)
        self.assertAlmostEqual(out['signed_relative']['point'],.2)
        self.assertAlmostEqual(out['P_pos']['point'],.75)
        self.assertEqual(out['P90']['point'],.5)
        self.assertAlmostEqual(reps['signed'][1],.1)

    def test_two_weightings_and_action_weights(self):
        ws=[dict(rec='A',group='g',sid='a'),dict(rec='A',group='g',sid='b'),dict(rec='B',group='h',sid='c')]
        A,D,P=an.aggregate(ws,[1,3,10],'recording',['g','h'],'group')
        self.assertEqual(A.tolist(),[2,10]);self.assertEqual(D.tolist(),[1,1])
        A,D,P=an.aggregate(ws,[1,3,10],'window',['g','h'],'group')
        self.assertEqual(A.tolist(),[4,10]);self.assertEqual(D.tolist(),[2,1])
        for w,v in zip(ws,[[1,3],[5,7,9],[11]]):
            w.update(n=len(v),real_top1=np.array(v,float),donor_top1=np.zeros(len(v)),baseline={'top1':2.})
        _,_,weights,_,_=an.action_arrays(ws,'top1',None,'recording',['g','h'],'group')
        self.assertTrue(np.allclose(weights,[.25,.25,1/6,1/6,1/6,1]))

    def test_slope_group_bootstrap(self):
        x=np.array([0,1,2,3.]);y=2+3*x;w=np.ones(4);g=np.array([0,0,1,1]);C=np.array([[1,1],[2,0],[0,2]])
        out=cs.weighted_slope(x,y,w,g,C)
        self.assertAlmostEqual(out['slope'],3);self.assertAlmostEqual(out['intercept'],2)
        self.assertAlmostEqual(out['ci_low'],3);self.assertAlmostEqual(out['ci_high'],3)

    def test_source_budget_kept(self):
        w=dict(sid='a',rec='A',group='g',city='boston',truncation='1-5',legal_truncation='1-5',full_c=2,legal_c=2,
               n=36,M=36,real_top1=np.arange(36)/100,donor_top1=np.arange(36)/200,baseline={'top1':1.},
               source=np.array(['x']*18+['y']*18),donors=[{'d_group_id':'x'},{'d_group_id':'y'}])
        z=an.source_diagnostics([w],'top1')
        main=[r for r in z['rows'] if r['budget']=='main']
        self.assertTrue(all(r['remaining_windows']==0 and r['lost_windows']==1 for r in main))
        f8=[r for r in z['rows'] if r['budget']=='M8']
        self.assertTrue(all(r['remaining_windows']==1 for r in f8))
        g1=[r for r in z['rows'] if r['budget']=='G1_remaining']
        self.assertTrue(all(r['remaining_windows']==1 and 'changed' in r['budget_rule'] for r in g1))
        rc=[r for r in z['rows'] if r['budget']=='main_recompute']
        self.assertTrue(rc and all(r['remaining_windows']==1 and r['lost_windows']==0 for r in rc))


def synth(root,model,role='main'):
    K=an.MODELS[model][0];tables=root/'tables';maps=root/'maps';tables.mkdir();maps.mkdir();(root/'formal').mkdir()
    target_role=an.ROLES[role][0]
    dd=[];R=[];sids=['w0','w1','w2']; c=[2,3,4]
    for wi,sid in enumerate(sids):
        for j in range(c[wi]):
            dd.append(dict(row_id=len(dd),model=model,role=role,window_id=sid,recording='r%d'%wi,group_id='g%d'%wi,
                           city='us-ma-boston' if wi<2 else 'sg-one-north',type='vehicle' if j%2==0 else 'pedestrian',i_rank=K+j+1,l_m=3,s='1/2',u=3,
                           E_m=1+j*.2,delta=.1+j*.1,d_group_id='d%d'%(j%2)))
    with gzip.open(tables/('donors_%s_%s.csv.gz'%(model,role)),'wt',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(dd[0]));wr.writeheader();wr.writerows(dd)
    with (tables/('split_%s.csv'%model)).open('w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=['group_id','recordings','role']);wr.writeheader()
        wr.writerows([dict(group_id='g%d'%i,recordings='r%d'%i,role=target_role) for i in range(4)])
    offs=np.cumsum([0]+[K*x for x in c]);inr=np.concatenate([np.tile(np.arange(K,K+x),K) for x in c])
    dec=np.concatenate([np.tile(10*np.arange(x)//x+1,K) for x in c])
    np.savez(maps/('action_map_%s.npz'%model),K=K,model=model,scene_ids=sids,N=np.array(c)+K,c_w=c,offsets=offs,in_rank0=inr,in_decile=dec)
    for wi,sid in enumerate(sids):
        base=dict(seq=0,stage='formal',ftype='baseline',sid=sid,rec='r%d'%wi,group_id='g%d'%wi,
                  donor_row_id=-1,o_rank=-1,i_rank=-1,J_top1=1+wi*.1,J_minADE6=.5+wi*.1 if model=='WF' else '',seconds=.01)
        R.append(base)
        for d in [d for d in dd if d['window_id']==sid]:
            for o in range(1,K+1):
                for typ in ['real','donor']:
                    r=base.copy();r.update(ftype=typ,donor_row_id=d['row_id'],o_rank=o,i_rank=d['i_rank'])
                    gain=.02+.001*o+.002*d['row_id'];gain*=1 if typ=='real' else .7
                    r['J_top1']=base['J_top1']-gain
                    if model=='WF':r['J_minADE6']=base['J_minADE6']-gain*.5
                    R.append(r)
    for i,r in enumerate(R,1):r['seq']=i
    with (root/'formal'/('records_%s_%s.csv'%(model,role))).open('w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=an.REC_FIELDS);wr.writeheader();wr.writerows(R)
    return tables,maps,R


class InterfaceTests(unittest.TestCase):
    def test_bootstrap_seed_model_independence_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,_=synth(p,'SF');meta=an.prepare(p,tables,maps,'SF',B=64)
            children=np.random.SeedSequence(20261014).spawn(2)[0].spawn(2)
            expected=np.random.Generator(np.random.PCG64(children[0])).integers(0,4,size=(64,4),dtype=np.int16)
            with np.load(p/'analysis_prepared/bootstrap_SF_main.npz') as a:
                self.assertTrue(np.array_equal(a['group_draws'],expected))  # r1 main stream unchanged
                self.assertFalse(np.array_equal(a['group_draws'],a['recording_draws']))
            self.assertTrue(meta[0]['single_recording_groups'])
            with self.assertRaises(ValueError):an.prepare(p,tables,maps,'SF',B=64)

    def test_frozen_mapping_completeness_and_prepare(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,R=synth(p,'SF')
            prepared=an.prepare(p,tables,maps,'SF',B=64)
            self.assertEqual(len(prepared[0]['groups']),4);self.assertEqual(prepared[0]['windows'],3)
            dd,pw=an.donor_data(tables,'SF',maps/'action_map_SF.npz')
            ws,n=an.load_records(p/'formal/records_SF_main.csv','SF',dd,pw)
            self.assertEqual(n,3+2*9*18);self.assertEqual(ws[0]['decile'].tolist()[:19],[1]*18+[6])
            target=p/'formal/records_SF_main.csv'
            with target.open('w',encoding='utf-8',newline='') as f:
                wr=csv.DictWriter(f,fieldnames=an.REC_FIELDS);wr.writeheader();wr.writerows(R[:-1])
            with self.assertRaises(ValueError):an.load_records(target,'SF',dd,pw)

    def test_end_to_end_synthetic_SF(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,_=synth(p,'SF');an.prepare(p,tables,maps,'SF',B=64)
            meta=an.analyze(p,tables,maps,'SF');self.assertEqual(meta['formal_records'],327)
            result=json.loads((p/'analysis/SF_main/results.json').read_text())
            main=[r for r in result['cells'] if r['family']=='main' and r['quantity']=='rho_donor']
            self.assertTrue(all(abs(r['point']-.7)<1e-12 for r in main))
            self.assertTrue((p/'analysis/SF_main/ANALYSIS_COMPLETE.json').exists())
            # r2: every city present in the data gets a non-empty city cell; absent cities are explicit no_windows.
            city={(r['cell'],r['weighting']):r for r in result['cells'] if r['family']=='city' and r['quantity']=='Delta_B'}
            for c in ['us-ma-boston','sg-one-north']:
                self.assertEqual(city[(c,'recording')]['status'],'ok');self.assertGreater(city[(c,'recording')]['n_windows'],0)
            self.assertEqual(city[('las_vegas','recording')]['status'],'no_windows')
            # r2: type cells partition the actions of each window.
            ty={r['cell']:r for r in result['cells'] if r['family']=='type' and r['quantity']=='rho_donor' and r['weighting']=='window'}
            self.assertEqual(set(ty),{'vehicle','pedestrian'});self.assertTrue(all(abs(r['point']-.7)<1e-12 for r in ty.values()))
            self.assertTrue(all('relative' in r['unit'] or r['unit'] in ['mm','probability'] for r in result['M1']))

    def test_end_to_end_synthetic_WF(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,_=synth(p,'WF');an.prepare(p,tables,maps,'WF',B=64)
            meta=an.analyze(p,tables,maps,'WF');self.assertEqual(meta['formal_records'],345)
            result=json.loads((p/'analysis/WF_main/results.json').read_text())
            self.assertEqual({r['metric'] for r in result['cells']},{'top1','minADE6'})
            main=[r for r in result['cells'] if r['family']=='main' and r['quantity']=='rho_donor']
            self.assertTrue(all(abs(r['point']-.7)<1e-12 for r in main))
            d=[r for r in result['M1'] if r['family']=='main' and r['quantity']=='real_signed_relative' and r['weighting']=='recording']
            self.assertEqual(len(d),2)
            # Own metric denominator: Top-1 and minADE6 relative gains must differ.
            self.assertFalse(math.isclose(d[0]['point'],d[1]['point']))


class ReviewR2Tests(unittest.TestCase):
    def test_unknown_city_label_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,_=synth(p,'SF')
            f=tables/'donors_SF_main.csv.gz'
            with gzip.open(f,'rt',encoding='utf-8') as h:rr=list(csv.DictReader(h))
            rr[0]['city']='boston'
            with gzip.open(f,'wt',encoding='utf-8',newline='') as h:
                wr=csv.DictWriter(h,fieldnames=list(rr[0]));wr.writeheader();wr.writerows(rr)
            with self.assertRaises(ValueError):an.donor_data(tables,'SF',maps/'action_map_SF.npz')

    def test_type_cell_budget_is_cell_size(self):
        K=18;n_v,n_p=3,1
        w=dict(sid='a',rec='A',group='g',city='us-ma-boston',truncation='1-5',legal_truncation='1-5',full_c=4,legal_c=4,
               n=K*(n_v+n_p),M=64,baseline={'top1':1.},type=np.array(['vehicle']*(K*n_v)+['pedestrian']*(K*n_p)),
               real_top1=np.linspace(0,.1,K*(n_v+n_p)),donor_top1=np.zeros(K*(n_v+n_p)))
        ws,a,b,j,det=an.cell_quantities([w],'top1',lambda w:w['type']=='pedestrian')
        self.assertEqual(det[0]['n_actions'],K*n_p);self.assertEqual(det[0]['M'],K*n_p)
        self.assertAlmostEqual(a[0],max(0,w['real_top1'][-K:].max()))

    def test_swap_role_streams_and_end_to_end(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);tables,maps,_=synth(p,'SF',role='swap')
            meta=an.prepare(p,tables,maps,'SF',B=64,role='swap')
            exp=np.random.Generator(np.random.PCG64(np.random.SeedSequence(20261014,spawn_key=(0,2)))).integers(0,4,size=(64,4),dtype=np.int16)
            main=np.random.Generator(np.random.PCG64(np.random.SeedSequence(20261014,spawn_key=(0,0)))).integers(0,4,size=(64,4),dtype=np.int16)
            with np.load(p/'analysis_prepared/bootstrap_SF_swap.npz') as a:
                self.assertTrue(np.array_equal(a['group_draws'],exp));self.assertFalse(np.array_equal(a['group_draws'],main))
            self.assertEqual(meta[0]['target_split_role'],'D')
            out=an.analyze(p,tables,maps,'SF','swap');self.assertEqual(out['role'],'swap')
            self.assertTrue((p/'analysis/SF_swap/ANALYSIS_COMPLETE.json').exists())


if __name__=='__main__': unittest.main(verbosity=2)
