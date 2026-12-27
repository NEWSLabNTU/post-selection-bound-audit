"""Label-free native Wayformer assembly and digest-bound checkpoint loading."""
import io
import os
from pathlib import Path
import re

import numpy as np
import torch

from .history import FUTURE, FUTURE_FIELDS, MODES, PAST, SLOTS
from .storage import digest

PROBABILITY_TOLERANCE = 1e-6


def configure_evaluation(device):
    if torch.device(device).type == 'cuda' and os.environ.get('CUBLAS_WORKSPACE_CONFIG') != ':4096:8':
        raise ValueError('CUDA evaluation requires prebound CUBLAS_WORKSPACE_CONFIG=:4096:8')
    torch.set_float32_matmul_precision('highest')
    torch.use_deterministic_algorithms(True, warn_only=False)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def load_wayformer_checkpoint(factory, path, expected_sha256, *, config_sha256, source_sha256, device='cpu'):
    """The release caller binds the Wayformer factory/config/source before calling."""
    for value in (expected_sha256, config_sha256, source_sha256):
        if not re.fullmatch(r'[0-9a-f]{64}', value):
            raise ValueError('checkpoint, config, and source require pinned SHA-256 values')
    content = Path(path).read_bytes()
    observed = digest(content)
    if observed != expected_sha256:
        raise ValueError(f'checkpoint SHA differs: expected {expected_sha256}, observed {observed}')
    configure_evaluation(device)
    # Only deserialize the exact checkpoint identity supplied by the approved caller.
    payload = torch.load(io.BytesIO(content), map_location='cpu', weights_only=False)
    if payload['cl89_meta']['epoch_completed'] != 150:
        raise ValueError('Wayformer scoring requires the fixed final epoch 150')
    model = factory()
    model.load_state_dict(payload['state_dict'], strict=True)
    identity = {'checkpoint_sha256': observed, 'epoch': 150, 'config_sha256': config_sha256,
                'source_sha256': source_sha256, 'model': 'Wayformer'}
    return WayformerAdapter(model, identity, device)


def validate_prediction(trajectory, probability, top1, count):
    if (trajectory.shape != (count, MODES, FUTURE, 5) or probability.shape != (count, MODES)
            or top1.shape != (count,) or trajectory.dtype != np.float32 or probability.dtype != np.float32
            or top1.dtype != np.int16):
        raise ValueError('expected full float32 six-mode Wayformer predictions and int16 Top-1')
    if not np.isfinite(trajectory).all() or not np.isfinite(probability).all():
        raise ValueError('nonfinite prediction')
    if (np.any(probability < 0) or np.any(probability > 1)
            or np.any(np.abs(probability.sum(axis=1, dtype=np.float64) - 1) > PROBABILITY_TOLERANCE)):
        raise ValueError('invalid six-mode probabilities')
    if not np.array_equal(np.argmax(probability, axis=1), top1):
        raise ValueError('Top-1 differs from first maximum in stored order')


def verify_softmax_once(logits, probability):
    expected = torch.softmax(logits, dim=-1).to(torch.float32).cpu().numpy()
    if probability.dtype != expected.dtype or probability.tobytes() != expected.tobytes():
        raise ValueError('probability is not the single native softmax of the supplied logits')


class WayformerAdapter:
    def __init__(self, model, identity, device='cpu'):
        configure_evaluation(device)
        self.device = torch.device(device)
        self.model = model.to(device=self.device, dtype=torch.float32).eval()
        self.identity = {**identity, 'device': str(self.device), 'precision': 'float32/highest',
                         'deterministic': True, 'torch': str(torch.__version__)}

    def history_batch(self, fields):
        """Ignore incoming future values and manufacture typed all-zero placeholders."""
        boundary = {}
        dtypes = {'obj_trajs': torch.float32, 'obj_trajs_mask': torch.bool,
                  'map_polylines': torch.float32, 'map_polylines_mask': torch.bool,
                  'track_index_to_predict': torch.int64}
        for key, dtype in dtypes.items():
            boundary[key] = torch.as_tensor(np.ascontiguousarray(fields[key]), dtype=dtype, device=self.device)
        batch = boundary['obj_trajs'].shape[0]
        zeros = {
            'center_gt_trajs': ((batch, FUTURE, 4), torch.float32),
            'center_gt_trajs_mask': ((batch, FUTURE), torch.bool),
            'center_gt_final_valid_idx': ((batch,), torch.int64),
            'obj_trajs_future_state': ((batch, SLOTS, FUTURE, 4), torch.float32),
            'obj_trajs_future_mask': ((batch, SLOTS, FUTURE), torch.bool),
        }
        for key in FUTURE_FIELDS:
            shape, dtype = zeros[key]
            boundary[key] = torch.zeros(shape, dtype=dtype, device=self.device)
        return boundary

    def forward(self, fields):
        if (any(m.training for m in self.model.modules()) or not torch.are_deterministic_algorithms_enabled()
                or torch.get_float32_matmul_precision() != 'highest'):
            raise ValueError('Wayformer must stay in deterministic highest evaluation mode')
        with torch.inference_mode():
            boundary = self.history_batch(fields)
            agents, mask = boundary['obj_trajs'], boundary['obj_trajs_mask']
            road, road_mask = boundary['map_polylines'], boundary['map_polylines_mask']
            idx = boundary['track_index_to_predict']
            batch = agents.shape[0]
            if (agents.shape != (batch, SLOTS, PAST, 39) or mask.shape != agents.shape[:-1]
                    or road.shape != (batch, 384, 30, 29) or road_mask.shape != road.shape[:-1]
                    or idx.shape != (batch,) or (idx != 0).any()):
                raise ValueError('model history shape or native target index differs')
            row = torch.arange(batch, device=self.device)
            history = {
                'ego_in': torch.cat((agents[row, idx], mask[row, idx].unsqueeze(-1)), dim=-1),
                'agents_in': torch.cat((agents, mask.unsqueeze(-1)), dim=-1).transpose(1, 2),
                'roads': torch.cat((road, road_mask.unsqueeze(-1)), dim=-1),
            }
            # The upstream _forward consumes only these three inputs; forward also evaluates loss.
            prediction = self.model._forward(history)
            trajectory = prediction['predicted_trajectory'].to(torch.float32).cpu().numpy()
            logits = prediction['predicted_probability']
            probability = torch.softmax(logits, dim=-1).to(torch.float32).cpu().numpy()
        top1 = np.argmax(probability, axis=1).astype(np.int16)
        validate_prediction(trajectory, probability, top1, batch)
        return trajectory, probability, top1
