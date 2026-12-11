"""Synthetic-only I/O-adapter tests. All input readers are mocked.

Does not invoke prepare/run, read genuine caches, or write comparison outputs.
"""
import copy
import unittest
from contextlib import ExitStack
from unittest import mock

import numpy as np

import compare as adapter


class StoredGainTests(unittest.TestCase):
    def test_H_source_each_metric_and_no_new_baseline(self):
        info={'J0':10.,'baseline_metrics':{'minADE':2.},'new_forward_baseline':999.}
        gains={'J1':np.array([9.,8.]),'minADE':np.array([1.5,1.]),'D':np.array([77.,88.])}
        j0,delta=adapter.stored_gain(info,gains,'top1')
        self.assertEqual(j0,10.);self.assertTrue(np.array_equal(delta,[1.,2.]))
        j0,delta=adapter.stored_gain(info,gains,'minADE6')
        self.assertEqual(j0,2.);self.assertTrue(np.array_equal(delta,[.5,1.]))
        # A newly computed baseline and an unrelated D array cannot enter this expression.
        self.assertFalse(np.array_equal(delta,gains['D']))
        self.assertEqual(gains['J1'].tolist(),[9.,8.])

    def test_invalid_stored_J(self):
        for info,gains,metric in [
            ({'J0':float('nan')},{'J1':[1.]},'top1'),
            ({'J0':-1.},{'J1':[1.]},'top1'),
            ({'J0':1.},{'J1':[float('inf')]},'top1'),
            ({'J0':1.},{'J1':[-1.]},'top1'),
            ({'J0':1.},{'J1':[[1.]]},'top1'),
            ({'J0':1.},{'J1':[1.]},'unknown')]:
            with self.assertRaises(ValueError):adapter.stored_gain(info,gains,metric)


class MappingTests(unittest.TestCase):
    def test_one_based_cross_segment_mapping(self):
        # H uses out-major order; candidate #3 spans offsets 0 and 3.
        o=np.array([0,0,0,1,1,1]);i=np.array([2,3,4,2,3,4])
        x=adapter.matched_indices(o,i,[(2,3),(1,3)])
        self.assertEqual(x.dtype,np.dtype('int64'));self.assertEqual(x.tolist(),[0,3])
        x=adapter.matched_indices(o,i,[(1,5),(2,4)])
        self.assertEqual(x.tolist(),[2,4])

    def test_duplicate_and_missing_actions(self):
        for o,i,pairs in [([0,0],[2,2],[(1,3)]),
                          ([0,1],[2,2],[(1,3),(1,3)]),
                          ([0,1],[2,2],[(0,3)]),
                          ([0,1],[2,2],[(1,4)]),
                          ([0],[2,2],[(1,3)])]:
            with self.assertRaises(ValueError):adapter.matched_indices(o,i,pairs)


def fixture():
    """Three H windows; two T targets, one D target; a D-only source recording.

    wA matches candidate 3, also has unmatched natural candidate 4.
    wA2 has no matched candidate but natural candidate 4, which must be retained.
    """
    meta={'SF':{'K':2,'windows':3,'main':(2,1),'swap':(1,1)}}
    amap=dict(model=np.array('SF'),K=np.array(2),scene_ids=np.array(['wA','wA2','wB']),
              groups=np.array(['recA','recA','recB']),N=np.array([5,4,4]),
              n_w=np.array([6,4,4]),M_w=np.array([6,4,4]),c_w=np.array([3,2,2]),
              offsets=np.array([0,6,10,14]),legal_out_offsets=np.array([0,2,4,6]),
              legal_out_rank0=np.array([0,1,0,1,0,1]),
              out_rank0=np.array([0,0,0,1,1,1,0,0,1,1,0,0,1,1]),
              in_rank0=np.array([2,3,4,2,3,4,2,3,2,3,2,3,2,3]))
    split=[dict(role='T',has_target='1',recordings='recA',group_id='gA'),
           dict(role='D',has_target='1',recordings='recB',group_id='gB'),
           dict(role='D',has_target='0',recordings='sourceOnly',group_id='gSource')]
    scalars={
        'main':[dict(model='SF',role='main',window_id=s,rank=str(r),natural=str(n))
                for s,r,n in [('wA',3,1),('wA',4,1),('wA',5,0),('wA2',3,0),('wA2',4,1)]],
        'swap':[dict(model='SF',role='swap',window_id='wB',rank=str(r),natural=str(n))
                for r,n in [(3,1),(4,0)]]}
    pair={r:[dict(model='SF',role=r,window_id=s,o_rank=str(o),i_rank='3') for o in [1,2]]
          for r,s in [('main','wA'),('swap','wB')]}
    donor={r:[dict(window_id=s,recording=rec,group_id=g,i_rank='3')]
           for r,s,rec,g in [('main','wA','recA','gA'),('swap','wB','recB','gB')]}
    prep={};boots={}
    for role,rec,g in [('main','recA','gA'),('swap','recB','gB')]:
        prep[role]=dict(groups=[g],B=10000,bootstrap_sha256='toyhash')
        boots[role]=dict(groups=np.array([g]),recordings=np.array([rec]),recording_groups=np.array([g]),
                         group_draws=np.zeros((10000,1),dtype=np.int16))
    return dict(meta=meta,amap=amap,split=split,scalars=scalars,pair=pair,donor=donor,prep=prep,boots=boots)


def mocked_inputs(data):
    stack=ExitStack()
    def role(path):return 'swap' if '_swap.' in path.name else 'main'
    def read_npz(path):
        if path.name.startswith('action_map_'):return data['amap']
        if path.name.startswith('bootstrap_'):return data['boots'][role(path)]
        raise AssertionError('unexpected mocked npz '+str(path))
    def read_rows(path):
        if path.name.startswith('split_'):return data['split']
        if path.name.startswith('scalar_audit_'):return data['scalars'][role(path)]
        if path.name.startswith('pairs_'):return data['pair'][role(path)]
        if path.name.startswith('donors_'):return data['donor'][role(path)]
        raise AssertionError('unexpected mocked rows '+str(path))
    def read_json(path):
        if path.name.startswith('prepare_'):return data['prep'][role(path)]
        raise AssertionError('unexpected mocked json '+str(path))
    stack.enter_context(mock.patch.object(adapter,'EXPECTED',data['meta']))
    stack.enter_context(mock.patch.object(adapter,'read_npz',side_effect=read_npz))
    stack.enter_context(mock.patch.object(adapter,'read_rows',side_effect=read_rows))
    stack.enter_context(mock.patch.object(adapter,'read_json',side_effect=read_json))
    stack.enter_context(mock.patch.object(adapter,'sha',return_value='toyhash'))
    return stack


class StructureTests(unittest.TestCase):
    def test_build_structure_cartesian_product(self):
        d=fixture()
        with mocked_inputs(d):
            w=adapter.build_structure('SF')
        self.assertEqual(set(w),{'wA','wA2','wB'})
        self.assertEqual(w['wA']['M_H'],6)
        self.assertEqual(w['wA2']['n_H'],4)

    def test_corrupt_H_structure_stops(self):
        d=fixture();d['amap']['in_rank0'][1]=2
        with mocked_inputs(d):
            with self.assertRaises(ValueError):adapter.build_structure('SF')

    def test_main_natural_set_includes_unmatched_and_ineligible(self):
        d=fixture()
        with mocked_inputs(d):
            w=adapter.build_structure('SF')
            targets,recgroup,natural,pairs,groups,draws=adapter.role_structure('SF','main',w)
        self.assertEqual(set(targets),{'wA','wA2'})
        self.assertEqual(set(pairs),{'wA'})
        self.assertEqual(natural['wA'],{3,4})
        self.assertEqual(natural['wA2'],{4})
        self.assertEqual(groups,['gA'])
        self.assertEqual(draws.shape,(10000,1))

    def test_swap_excludes_source_only_D_group_from_target_bootstrap(self):
        d=fixture()
        with mocked_inputs(d):
            w=adapter.build_structure('SF')
            targets,recgroup,natural,pairs,groups,draws=adapter.role_structure('SF','swap',w)
        self.assertEqual(set(targets),{'wB'})
        self.assertEqual(recgroup,{'recB':'gB'})
        self.assertEqual(groups,['gB'])

    def test_scalar_cannot_cross_role_white_list(self):
        d=fixture();d['scalars']['main'].append(dict(model='SF',role='main',window_id='wB',rank='3',natural='1'))
        with mocked_inputs(d):
            w=adapter.build_structure('SF')
            with self.assertRaises(ValueError):adapter.role_structure('SF','main',w)

    def test_incomplete_scalar_and_nonnatural_match_stop(self):
        for mutation in ['incomplete','not_natural']:
            d=fixture()
            if mutation=='incomplete':d['scalars']['main'].pop()
            else:d['scalars']['main'][0]['natural']='0'
            with mocked_inputs(d):
                w=adapter.build_structure('SF')
                with self.assertRaises(ValueError):adapter.role_structure('SF','main',w)

    def test_pair_and_donor_identity_validation(self):
        for mutation in ['wrong_role','duplicate_pair','wrong_recording']:
            d=fixture()
            if mutation=='wrong_role':d['pair']['main'][0]['role']='swap'
            elif mutation=='duplicate_pair':d['pair']['main'][1]=copy.deepcopy(d['pair']['main'][0])
            else:d['donor']['main'][0]['recording']='recB'
            with mocked_inputs(d):
                w=adapter.build_structure('SF')
                with self.assertRaises(ValueError):adapter.role_structure('SF','main',w)

    def test_incomplete_frozen_group_table_stops(self):
        d=fixture();d['prep']['main']['groups']=['other'];d['boots']['main']['groups']=np.array(['other'])
        with mocked_inputs(d):
            w=adapter.build_structure('SF')
            with self.assertRaises(ValueError):adapter.role_structure('SF','main',w)


if __name__=='__main__':unittest.main(verbosity=2)
