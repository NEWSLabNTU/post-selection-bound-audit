"""Check that the gate cannot leave production parameters/modes frozen on failure."""
import contextlib
import sys
import types
import unittest
from unittest.mock import patch
from controlled_seed_extension_v1 import runtime


class Tensor:
    shape = (2, 30, 2)
    dtype = 'float32'
    def detach(self): return self
    def cpu(self): return self
    def __sub__(self, other): return self
    def abs(self): return self
    def max(self): return 0.0


class Parameter:
    def __init__(self, flag): self.requires_grad = flag
    def requires_grad_(self, flag): self.requires_grad = flag


class Model:
    def __init__(self):
        self.training = True
        self.vae = types.SimpleNamespace(training=False)
        self.ps = [Parameter(True), Parameter(False)]
        self.device = 'cuda:0'
        self.model = self
    def parameters(self): return iter(self.ps)
    def modules(self): return iter([self, self.vae])
    def eval(self):
        self.training = self.vae.training = False
        return self
    def requires_grad_(self, flag):
        for p in self.ps: p.requires_grad_(flag)
        return self
    def predict(self, batch, device):
        assert not self.training and not any(p.requires_grad for p in self.ps)
        return Tensor()
    def state_dict(self): return {'parameter': Tensor()}


class RoundtripTests(unittest.TestCase):
    def execute(self, factory, equal=True):
        model = Model()
        torch = types.SimpleNamespace(
            inference_mode=contextlib.nullcontext, equal=lambda a, b: equal,
            isfinite=lambda t: types.SimpleNamespace(all=lambda: True),
            cuda=types.SimpleNamespace(empty_cache=lambda: None))
        adapter_module = types.SimpleNamespace(FrozenSkillFormer=factory)
        with patch.dict(sys.modules, {'torch': torch, 'diagnostics.model': adapter_module}), \
             patch.object(runtime, 'sha', return_value='test-checkpoint'):
            try:
                result = runtime.roundtrip('test.ckpt', model,
                    [dict(agents=0, matrix=0, token='a')] * 2,
                    {'native': {'vae': 'vae', 'z_stats': 'z'}}, 'cuda:0')
                return result
            finally:
                self.assertEqual([p.requires_grad for p in model.ps], [True, False])
                self.assertTrue(model.training)
                self.assertFalse(model.vae.training)

    @staticmethod
    def adapter(*args, **kwargs):
        model = Model().eval().requires_grad_(False)
        return types.SimpleNamespace(pl=model, net=model, device=model.device)

    def test_success_restores_predictor_and_frozen_vae_flags(self):
        result = self.execute(self.adapter)
        self.assertEqual(result['absolute_tolerance'], 1e-6)
        self.assertTrue(result['exact_state_tensors_equal'])

    def test_loader_failure_restores_flags(self):
        def fail(*args, **kwargs): raise ValueError('loader failed')
        with self.assertRaisesRegex(ValueError, 'loader failed'):
            self.execute(fail)

    def test_state_mismatch_stops_and_restores_flags(self):
        with self.assertRaisesRegex(ValueError, 'state tensor differs'):
            self.execute(self.adapter, equal=False)


if __name__ == '__main__':
    unittest.main()
