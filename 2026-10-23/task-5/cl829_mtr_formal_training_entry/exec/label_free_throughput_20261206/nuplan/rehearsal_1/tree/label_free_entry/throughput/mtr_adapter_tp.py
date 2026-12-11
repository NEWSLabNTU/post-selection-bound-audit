"""No-loss MTR entry; capture the same NMS call, never recompute its selection.

TP (CL829 throughput, derived from C05 mtr_adapter.py 34b715e8): (1) `future_fill` lets the S4 synthetic
future-independence check fill the decoder's placeholder future fields with a nonzero synthetic value; the default
None keeps C05's zeros.  (2) make_adapter_formal wraps a model that the formal training route already built and
loaded (formal_model_tp.py) instead of constructing MotionTransformer from a JSON file.  Everything else is C05.
"""
import importlib
import importlib.util
import json
import sys
from pathlib import Path
from threading import Lock

import numpy as np
import torch

NMS_LOCK = Lock()


def load_file(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Adapter:
    def __init__(self, model, nms_module, prediction_entry, identity, device):
        self.model = model.to(device).eval()
        self.nms = nms_module
        self.entry = prediction_entry
        self.identity = identity
        self.device = device
        self.batch_sizes = []
        self.future_fill = None  # TP: None = C05 zeros; a float = synthetic nonzero placeholder (S4 check only)

    def forward(self, agents, window, meta):
        b = len(agents['obj_trajs'])
        inputs = {k: torch.from_numpy(np.array(v, copy=True)).to(self.device)
                  for k, v in agents.items()}
        for key in ('map_polylines', 'map_polylines_mask', 'map_polylines_center'):
            v = window['w_' + key]
            inputs[key] = torch.from_numpy(np.array(np.broadcast_to(v, (b,) + v.shape), copy=True)).to(self.device)
        inputs['track_index_to_predict'] = torch.zeros(b, dtype=torch.long, device=self.device)
        inputs['center_objects_type'] = np.repeat(meta['center_objects_type'], b)
        inputs['dataset_name'] = np.repeat(meta['dataset_name'], b)
        # Decoder copies these fields in eval; prediction does not need real futures.
        f = int(self.model.motion_decoder.num_future_frames)
        if self.future_fill is None:
            inputs.update(center_gt_trajs=torch.zeros((b, f, 4), device=self.device),
                          center_gt_trajs_mask=torch.zeros((b, f), dtype=torch.bool, device=self.device),
                          center_gt_final_valid_idx=torch.zeros(b, dtype=torch.long, device=self.device),
                          obj_trajs_future_state=torch.zeros((b, 32, f, 4), device=self.device),
                          obj_trajs_future_mask=torch.zeros((b, 32, f), dtype=torch.bool, device=self.device))
        else:  # TP: synthetic nonzero future, all-valid masks, last index; never real observations
            v = float(self.future_fill)
            inputs.update(center_gt_trajs=torch.full((b, f, 4), v, device=self.device),
                          center_gt_trajs_mask=torch.ones((b, f), dtype=torch.bool, device=self.device),
                          center_gt_final_valid_idx=torch.full((b,), f - 1, dtype=torch.long, device=self.device),
                          obj_trajs_future_state=torch.full((b, 32, f, 4), v, device=self.device),
                          obj_trajs_future_mask=torch.ones((b, 32, f), dtype=torch.bool, device=self.device))
        batch = {'input_dict': inputs, 'batch_size': b}
        capture = []
        with NMS_LOCK, torch.inference_mode():
            original = self.nms.batch_nms

            def record(*args, **kwargs):
                result = original(*args, **kwargs)
                raw_t = kwargs.get('pred_trajs', args[0] if args else None)
                raw_p = kwargs.get('pred_scores', args[1] if len(args) > 1 else None)
                capture.append((raw_t.detach().clone(), raw_p.detach().clone(),
                                tuple(x.detach().clone() for x in result)))
                return result

            self.nms.batch_nms = record
            try:
                output = self.entry(self.model, batch)
            finally:
                self.nms.batch_nms = original
            if len(capture) != 1:
                raise ValueError('Expected exactly one actual NMS invocation per decoder forward')
            raw_t, raw_p, (kept_t, kept_p, kept_ids) = capture[0]
            logits, decoder_t = self.model.motion_decoder.forward_ret_dict['pred_list'][-1]
            if not torch.equal(raw_t, decoder_t) or not torch.equal(raw_p, logits.softmax(-1)):
                raise ValueError('NMS inputs do not match raw final decoder output')
            if not torch.equal(output['predicted_trajectory'], kept_t) or not torch.equal(output['predicted_probability'], kept_p):
                raise ValueError('Captured NMS is not the conventional prediction return')
            rows = torch.arange(b, device=raw_t.device)[:, None]
            if not torch.equal(raw_t[rows, kept_ids], kept_t) or not torch.equal(raw_p[rows, kept_ids], kept_p):
                raise ValueError('Actual NMS raw-ID mapping differs')
            result = {'traj': raw_t[:, :, :30, :2].cpu().numpy(),
                      'probs': raw_p.cpu().numpy(),
                      'kept_ids': kept_ids.cpu().numpy(),
                      'kept_traj': kept_t[:, :, :30, :2].cpu().numpy()}
        if result['traj'].shape != (b, 64, 30, 2) or result['probs'].shape != (b, 64) or result['kept_ids'].shape != (b, 6):
            raise ValueError('MTR 64-query / six-return / 30-frame contract differs')
        if not all(np.isfinite(result[k]).all() for k in ('traj', 'probs', 'kept_traj')):
            raise ValueError('Nonfinite prediction')
        if (result['probs'] < 0).any() or not np.allclose(result['probs'].sum(-1), 1, rtol=0, atol=1e-6):
            raise ValueError('Invalid softmax probabilities')
        result['top1'] = result['probs'].argmax(-1).astype(np.int16)
        self.batch_sizes.append(b)
        return result


class SyntheticDecoder(torch.nn.Module):
    """Stand-in, not trained MTR. Uses the actual bound motion_utils.batch_nms."""
    num_future_frames = 60

    def __init__(self, nms):
        super().__init__()
        self.nms = nms
        self.forward_ret_dict = {}

    def forward(self, batch):
        x = batch['input_dict']['obj_trajs']
        mask = batch['input_dict']['obj_trajs_mask']
        b = x.shape[0]
        context = (x[:, :, -1, 0] * mask[:, :, -1]).sum(-1)
        q = torch.arange(64, device=x.device, dtype=x.dtype)
        t = torch.arange(1, 61, device=x.device, dtype=x.dtype) / 10
        trajectories = torch.zeros((b, 64, 60, 7), device=x.device, dtype=x.dtype)
        trajectories[..., 0] = t[None, None, :] + q[None, :, None] * 3 + context[:, None, None] * 0.001
        trajectories[..., 1] = q[None, :, None] * 0.1
        logits = (-q / 10).repeat(b, 1)
        logits[:, 1] = logits[:, 0]  # demonstrate independent exact-tie Top-1.
        self.forward_ret_dict['pred_list'] = [(logits, trajectories)]
        batch['pred_list'] = self.forward_ret_dict['pred_list']
        kept_t, kept_p, _ = self.nms.batch_nms(pred_trajs=trajectories, pred_scores=logits.softmax(-1),
                                            dist_thresh=2.5, num_ret_modes=6)
        batch['pred_trajs'], batch['pred_scores'] = kept_t, kept_p
        return batch


class SyntheticMTR(torch.nn.Module):
    def __init__(self, nms):
        super().__init__()
        self.context_encoder = torch.nn.Identity()
        self.motion_decoder = SyntheticDecoder(nms)


def make_adapter(root, mode, seed, checkpoint=None, checkpoint_sha=None, config=None,
                 config_sha=None, unitraj_root=None, device='cpu', precision='highest'):
    from cl131.common import sha256_file
    sys.path.insert(0, str(root / 'cl722_mtr_trial_dispatch'))
    from trial_eval import mtr_predictions
    torch.set_float32_matmul_precision(precision)
    identity = {'seed': seed, 'mode': mode, 'device': device, 'torch': torch.__version__,
                'matmul_precision': precision, 'prediction_entry': 'trial_eval.mtr_predictions',
                'entry_sha256': sha256_file(str(root / 'cl722_mtr_trial_dispatch/trial_eval.py'))}
    if mode == 'synthetic':
        source = root / 'cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py'
        nms = load_file('mtr_entry_synthetic_motion_utils', source)
        model = SyntheticMTR(nms)
        identity.update(checkpoint_sha256=None, checkpoint='NONE: synthetic stand-in', nms_source_sha256=sha256_file(str(source)))
    else:
        if not all((checkpoint, checkpoint_sha, config, config_sha, unitraj_root)):
            raise ValueError('Real MTR requires designated checkpoint/config paths and SHA-256 values, plus source root')
        if sha256_file(checkpoint) != checkpoint_sha or sha256_file(config) != config_sha:
            raise ValueError('Checkpoint/config binding mismatch')
        if not device.startswith('cuda') or not torch.cuda.is_available():
            raise RuntimeError('Bound MTR native attention/knn path requires a later released CUDA environment')
        torch.cuda.set_device(torch.device(device))
        sys.path.insert(0, str(Path(unitraj_root).resolve()))
        module = importlib.import_module('unitraj.models.mtr.MTR')
        cfg = json.loads(Path(config).read_text(encoding='utf-8'))
        if cfg['max_num_agents'] != 32 or cfg['past_len'] != 21 or cfg['future_len'] != 60:
            raise ValueError('Not the registered MTR dimensions')
        intention = Path(cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'])
        if not intention.is_absolute():
            intention = Path(unitraj_root) / 'unitraj' / intention
        cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'] = str(intention.resolve(strict=True))
        identity['intention_points_sha256'] = sha256_file(str(intention))
        model = module.MotionTransformer(cfg)
        state = torch.load(checkpoint, map_location='cpu', weights_only=False)
        model.load_state_dict(state['state_dict'], strict=True)
        nms = module.motion_utils
        identity.update(checkpoint_sha256=checkpoint_sha, checkpoint=str(checkpoint), config_sha256=config_sha,
                        mtr_source_sha256=sha256_file(module.__file__), nms_source_sha256=sha256_file(nms.__file__))
    return Adapter(model, nms, mtr_predictions, identity, device)


def make_adapter_formal(root, seed, model, mtr_module, formal_identity, device, precision):
    """TP: the model was built by the formal training route and strictly loaded from the designated checkpoint
    (formal_model_tp.build); this keeps C05's prediction entry, identity fields and Adapter unchanged."""
    from cl131.common import sha256_file
    sys.path.insert(0, str(root / 'cl722_mtr_trial_dispatch'))
    from trial_eval import mtr_predictions
    torch.set_float32_matmul_precision(precision)
    if not device.startswith('cuda') or not torch.cuda.is_available():
        raise RuntimeError('Bound MTR native attention/knn path requires CUDA')
    torch.cuda.set_device(torch.device(device))
    nms = mtr_module.motion_utils
    identity = {'seed': seed, 'mode': 'real', 'device': device, 'torch': torch.__version__,
                'matmul_precision': precision, 'prediction_entry': 'trial_eval.mtr_predictions',
                'entry_sha256': sha256_file(str(root / 'cl722_mtr_trial_dispatch/trial_eval.py')),
                'mtr_source_sha256': sha256_file(mtr_module.__file__), 'nms_source_sha256': sha256_file(nms.__file__)}
    identity.update(formal_identity)
    return Adapter(model, nms, mtr_predictions, identity, device)
