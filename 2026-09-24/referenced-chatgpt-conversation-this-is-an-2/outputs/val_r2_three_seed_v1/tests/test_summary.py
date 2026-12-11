import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
from val_r2_three_seed_v1 import workflow as w
from val_r2_three_seed_v1.common import save,load


class SummaryTests(unittest.TestCase):
    def test_same96_denominators_six_directions_random_and_paired_difference(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);groups=['g%03d'%i for i in range(100)]
            entries=[dict(scene_id='s%03d'%i,group=groups[i],N=20 if i<96 else 19) for i in range(100)]
            p={'entries':entries}
            c=dict(signature='synthetic',pools=str(root/'pools'),r2_calls_per_model=153*96,interpretation='synthetic test')
            draws=np.random.default_rng(1).integers(0,100,(2000,100))
            save(root/'r1_reference/bootstrap_plan.json',dict(groups=groups,draws=draws.tolist()))
            def pool(path):
                e=next(e for e in entries if e['scene_id']==Path(path).stem)
                return {},dict(agent_tokens=['a%02d'%i for i in range(e['N'])])
            def one(root,c,p,mid,e,meta):
                j=1.+w.IDS.index(mid)
                D=np.linspace(-.1,.1,18*(e['N']-18)).reshape(18,-1)*(1 if mid!=w.IDS[1] else -1)
                return D,j,dict(gains_sha256='mock')
            def two(root,c,mid,e,meta,j):
                save(root/'runs'/mid/e['scene_id']/'result.json',dict(test=True))
                if e['N']==19:return None,{}
                D=np.linspace(-.3,.3,153).reshape(153,1)*(1 if mid!=w.IDS[1] else -1)
                return D,dict(gains_sha256='mock')
            with patch.object(w,'verify',return_value=(c,p,{})),patch.object(w,'load_pool',side_effect=pool),patch.object(w,'r1',side_effect=one),patch.object(w,'load_r2',side_effect=two):
                w.summarize(root)
            s=load(root/'tables/summary.json')
            self.assertEqual(len(s['directions']),6)
            for d in s['directions'].values():
                self.assertEqual(d['exact_r2']['scenes'],96)
                self.assertEqual(d['r1_same96']['scenes'],96)
                self.assertEqual(d['structural_exclusions_from100'],4)
                for k in ('top5_gain_m','top5_excess_over_uniform_m','uniform_gain_m','uniform_gain_over_J0'):
                    self.assertEqual(d['exact_r2']['measures'][k]['valid_scenes'],96)
                u2=d['exact_r2']['measures']['top5_gain_m']['mean']
                u1=d['r1_same96']['measures']['top5_gain_m']['mean']
                self.assertAlmostEqual(d['paired_r2_minus_r1']['top5_gain_m']['mean'],u2-u1)
            # Source-positive selection on a reversed target must retain negative actual gain.
            self.assertLess(s['directions'][w.IDS[0]+'->'+w.IDS[1]]['exact_r2']['measures']['top5_gain_m']['mean'],0)
            for h in s['self_headroom'].values():
                self.assertEqual(h['all100']['additional_r2_m']['valid_scenes'],100)
                self.assertEqual(h['eligible96']['additional_r2_m']['valid_scenes'],96)
                self.assertAlmostEqual(h['all100']['additional_r2_m']['mean'],.96*h['eligible96']['additional_r2_m']['mean'])
            w.verify_tables(root,c)


if __name__=='__main__':unittest.main()
