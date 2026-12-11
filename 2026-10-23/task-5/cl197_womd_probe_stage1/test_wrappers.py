"""Synthetic checks only; never import server workers or open experimental data."""
import ast,sys,unittest
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
sys.path[:0]=[str(HERE),str(ROOT/'cl172_additivity_and_cheap_estimators'),str(ROOT/'cl131_post_seed2_tools/tools'),str(ROOT/'cl155_seed2_posthoc_analyses')]
import statistics_core as C
from cl131 import semantics as S
from cl131.common import AGENT_FIELDS

class Checks(unittest.TestCase):
    def test_exclusion_is_exactly_bound_empty_mask(self):
        from input_exclusion import allowed_empty_mask
        path='/bound/unitraj/datasets/common_utils.py'
        ns={}
        exec(compile('def find_true_segments(mask):\n return [mask[i] for i in [0]]\n',path,'exec'),ns)
        try:ns['find_true_segments'](np.array([],dtype=bool))
        except IndexError as exc:
            detail=allowed_empty_mask(exc,path)
            self.assertEqual(detail['exception_type'],'IndexError')
            self.assertIsNone(allowed_empty_mask(exc,path+'other'))
        self.assertIsNone(allowed_empty_mask(ValueError('index 0 is out of bounds for axis 0 with size 0'),path))
        try:np.array([],dtype=bool)[0]
        except IndexError as exc:self.assertIsNone(allowed_empty_mask(exc,path))

    def test_all_scripts_parse(self):
        for p in HERE.glob('*.py'):ast.parse(p.read_bytes(),filename=str(p))

    def test_pairs_ties_and_distance_match(self):
        effects=np.array([4.,1.,4.,6.]);selected=np.array([1,0,0,1],bool)
        self.assertEqual(C.pair_probability(effects,selected,'in'),.875)
        self.assertEqual(C.pair_probability(effects,selected,'out'),.125)
        # Rank 2 is equally distant from ranks 1 and 3: choose the earlier rank 1.
        self.assertEqual(C.pair_probability([9.,5.,1.],[0,1,0],'in',matched=True,ranks=[1,2,3]),0.)
        self.assertIsNone(C.pair_probability([1.,2.],[1,1],'in'))

    def test_additive_holdout(self):
        D=np.arange(14.)[:,None]+np.arange(6.)[None,:]*2
        vals,fit=C.additive(D,123)
        self.assertAlmostEqual(vals['R2'],1.,places=12)
        self.assertAlmostEqual(vals['holdout_R2'],1.,places=12)
        self.assertLess(vals['interaction_rms'],1e-12)
        vals2,_=C.additive(np.zeros((14,4)),123)
        self.assertIsNone(vals2['R2']);self.assertEqual(vals2['holdout_undefined'],1.)

    def test_candidate_raw_and_abstention(self):
        D=np.full((14,32),-2.);deletions=np.full(14,-3.)
        vals=C.candidate_alignment(D,deletions,21)
        self.assertEqual(vals['alignment_raw_D'],-3.)
        for name in ['U1','U32','Uall']:self.assertEqual(vals['alignment_raw_'+name],-2.)
        self.assertEqual(vals['alignment_raw_U1_minus_D'],1.)
        for name in ['D','U1','U32','Uall']:self.assertEqual(vals['alignment_abstain_'+name],0.)

    def test_order_in_partial_and_full_slots(self):
        # Extract only the pure function, so this test cannot import GPU/server code.
        tree=ast.parse((HERE/'seed_worker.py').read_text())
        fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='order_inputs')
        env={'S':S,'np':np,'AGENT_FIELDS':AGENT_FIELDS}
        exec(compile(ast.Module(body=[fn],type_ignores=[]),'order_inputs','exec'),env)
        for n in [0,1,4,14]:
            s0={f:np.zeros((15,2),dtype=np.float32) for f in AGENT_FIELDS}
            for f in AGENT_FIELDS:s0[f][:n+1]=np.arange(1,n+2)[:,None]
            cand={f:np.zeros((0,2),np.float32) for f in AGENT_FIELDS}
            got=env['order_inputs'](s0,cand,n)
            for j,o in enumerate(range(1,n+1)):
                expected=[0]+[i for i in range(1,n+1) if i!=o]+[o]+list(range(n+1,15))
                for f in AGENT_FIELDS:np.testing.assert_array_equal(got[f][j],s0[f][expected])

    def test_registered_xy30_storage_preserves_scoring(self):
        from cl131 import ledger as L,scoring as SC
        class Adapter:
            def forward(self,trajs,masks,maps,map_masks,track):
                n=len(trajs);base=trajs[:,:,:,0].sum(axis=(1,2))
                t=np.broadcast_to(base[:,None,None,None],(n,6,60,5)).copy().astype(np.float32)
                t+=np.arange(60,dtype=np.float32)[None,None,:,None]/10
                return t,np.tile(np.array([1,0,0,0,0,0],np.float32),(n,1))
        shapes={'obj_trajs':(21,39),'obj_trajs_mask':(21,),'obj_trajs_pos':(21,3),'obj_trajs_last_pos':(3,)}
        arrays={}
        for f,shape in shapes.items():
            dtype=bool if f.endswith('_mask') else np.float32
            arrays['s0_'+f]=np.ones((15,)+shape,dtype=dtype)
            arrays['cand_'+f]=np.ones((1,)+shape,dtype=dtype)
        arrays.update(w_map_polylines=np.zeros((2,20,29),np.float32),w_map_polylines_mask=np.ones((2,20),bool),w_track_index_to_predict=np.array(0))
        meta=dict(window_id='synthetic',slot_ids=['ego']+['c%d'%i for i in range(14)],cand_ids=['outside'])
        full,side=L.run_window(Adapter(),meta,arrays,128,'full')
        small,side2=L.run_window(Adapter(),meta,arrays,128,'xy30')
        np.testing.assert_array_equal(small['traj'],full['traj'][:,:,:30,:2]);self.assertEqual(side,side2)
        ES=SC.load_ego_scorer(str(ROOT/'cl100_f3_scorer'))
        a,w=SC.score_window(ES,full,side,np.zeros((60,2)),np.ones(60,bool))
        a2,w2=SC.score_window(ES,small,side2,np.zeros((60,2)),np.ones(60,bool))
        self.assertEqual(a,a2);self.assertEqual(w,w2)

    def test_bootstrap_ratio_and_paired_difference(self):
        rows=[dict(window_index=i,L=2,n_occ=14,E=float(i+2),H=float(i+2)/4,Hcomb=float(i+2)/2,
                   Hdel=0.,W=1.,model_minus_CV=-1.,R2=.95,holdout_R2=.9) for i in range(8)]
        result=C.bootstrap(rows)
        self.assertEqual(result['H_over_E']['ci95'],[.25,.25])
        self.assertEqual(result['Hcomb_over_E']['ci95'],[.5,.5])
        self.assertEqual(result['model_minus_CV']['ci95'],[-1.,-1.])
        self.assertEqual(result,C.bootstrap(rows))

    def test_supplement02_bound_h_domains(self):
        sys.path.insert(0,str(ROOT/'cl152_seed2_oracle_descriptives'))
        import cl152_desc as DESC
        from cl131 import scoring as SC
        ES=SC.load_ego_scorer(str(ROOT/'cl100_f3_scorer'))
        for n,L in [(14,1),(3,0)]:
            slots=['ego']+['ctx%d'%j for j in range(n)]+[None]*(14-n)
            cands=['outside'] if L else []
            acts=S.enumerate_actions(slots,cands);count=len(acts)
            traj=np.zeros((count,6,60,5),np.float32);traj[0,...,0]=.1
            probs=np.zeros((count,6),np.float32);probs[:,0]=1
            for j,(kind,o,i) in enumerate(acts[1:],1):traj[j,...,0]=.098 if kind==1 else .0995
            arrays=dict(traj=traj,probs=probs,top1=np.zeros(count,np.int16),
                a_type=np.array([a[0] for a in acts]),o_slot=np.array([a[1] for a in acts]),i_index=np.array([a[2] for a in acts]))
            side=dict(window_id='synthetic',slot_ids=slots,cand_ids=cands)
            meta=dict(slot_ids=slots,cand_ids=cands,feat_ids=slots[1:n+1]+cands,
                vehicle_day='synthetic',recording_id='synthetic',N_w=n+L,ego_speed_t0_mps=0)
            feats=dict(feat_dist_t0_m=np.arange(1,n+L+1,dtype=float),feat_cur_valid=np.ones(n+L,bool))
            gt=np.zeros((60,2));mask=np.ones(60,bool)
            action_rows,_=SC.score_window(ES,arrays,side,gt,mask)
            desc,_=DESC.window_row(ES,arrays,side,meta,feats,gt,mask,action_rows,{'synthetic':'synthetic'},set())
            self.assertAlmostEqual(desc['H_top1'],.5 if L else 0.,places=4)
            self.assertAlmostEqual(desc['Hdel_top1'],2. if L else 0.,places=4)
            self.assertAlmostEqual(desc['Hcomb_top1'],2. if L else 0.,places=4)
            self.assertAlmostEqual(desc['Hdelall_top1'],2.,places=4)

if __name__=='__main__':unittest.main(verbosity=2)
