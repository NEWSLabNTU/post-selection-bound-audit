import json
from pathlib import Path
import tempfile
import unittest
import numpy as np

from swap_followup_v1.inputs import verify_signature
from swap_followup_v1._legacy.common import digest_json
from swap_followup_v1._legacy.result_checks import load_result
from swap_followup_v1.analysis import guard_output,check_original


class InputGuards(unittest.TestCase):
    def test_signed_manifest_tamper_rejected(self):
        value=dict(scenes=100)
        signed=dict(value,signature=digest_json(value))
        verify_signature(signed)
        signed['scenes']=99
        with self.assertRaises(ValueError):verify_signature(signed)

    def test_gain_bytes_tamper_rejected_before_statistics(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder=root/'m'/'s';folder.mkdir(parents=True)
            entry=dict(scene_id='s',pool_sha256='p',metadata_sha256='m')
            result=dict(status='complete',scene_id='s',model='m',signature='run',
                panel_signature='panel',pool_sha256='p',metadata_sha256='m',
                mode_rule='single_or_highest_model_score',gains_sha256='bad')
            (folder/'result.json').write_text(json.dumps(result),encoding='utf-8')
            np.savez(folder/'gains.npz',D=np.array([[0.]]),out_tokens=['o'],in_tokens=['i'])
            with self.assertRaisesRegex(ValueError,'checksum mismatch'):
                load_result(root,'m',entry,{},dict(signature='panel'),dict(signature='run'))

    def test_nonempty_and_nested_output_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'input';source.mkdir()
            with self.assertRaises(ValueError):guard_output(source/'new',[source])
            with self.assertRaises(ValueError):guard_output(root,[source])
            output=root/'out';output.mkdir();(output/'old').write_text('keep')
            with self.assertRaises(ValueError):guard_output(output,[source])

    def test_prior_endpoint_changed_rejected(self):
        from swap_followup_v1._legacy.statistics import MEASURES
        value=dict(top5_beneficial_scenes=1,top5_harmful_scenes=0,top5_numerical_tie_scenes=0,
            measures={k:dict(mean=.2,valid_scenes=1,descriptive_recording_bootstrap_ci95=[.1,.3]) for k in MEASURES})
        summary=dict(directions={k:value for k in ('skillformer_v3->skillformer_v2','skillformer_v3->direct_wayformer')})
        changed=json.loads(json.dumps(value));changed['measures']['top5_gain_m']['mean']=.21
        with self.assertRaises(ValueError):check_original(summary,{k:changed for k in summary['directions']})

    def test_missing_original_summary_direction_rejected(self):
        with self.assertRaisesRegex(ValueError,'directions'):
            check_original(dict(directions={}),{})


if __name__=='__main__':unittest.main()
