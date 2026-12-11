"""Strict adapter to the audited single-mode WayformerPL checkpoint."""
import numpy as np


def validate_budget(config_num_agents, metadata):
    if metadata.get('pipeline_variant') == 'local_token_aware_ego_in_NUM_AGENTS':
        expected = metadata['pipeline_config_NUM_AGENTS']
        if metadata.get('ego_slots') != 1 or metadata['K'] != expected-1:
            raise ValueError('Invalid local pipeline budget metadata')
    else:
        expected = metadata['K']  # original upstream pools
    if config_num_agents != expected:
        raise ValueError('Checkpoint NUM_AGENTS differs from extracted pipeline configuration')


class FrozenSkillFormer:
    def __init__(self, checkpoint, device='cpu', vae_weights=None, z_stats=None, seed=42):
        import torch
        from Wayformer.wayformer import WayformerPL
        self.torch = torch
        torch.manual_seed(seed)
        np.random.seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.benchmark = False
        torch.use_deterministic_algorithms(True)
        saved = torch.load(checkpoint, map_location='cpu', weights_only=False)
        config = saved['hyper_parameters']['config']
        if vae_weights:
            config.vae_weight_path = str(vae_weights)
        if z_stats:
            config.z_stats_path = str(z_stats)
        self.pl = WayformerPL.load_from_checkpoint(checkpoint, config=config,
                                                  map_location='cpu', weights_only=False, strict=True)
        self.pl.to(device).eval()
        self.pl.requires_grad_(False)
        self.device = torch.device(device)
        self.net = self.pl.model
        if self.net.z_mean.numel() != 8:
            raise ValueError('This diagnostic report requires the audited 8-dimensional skill model')
        self.normalized_available = bool(config.use_z_norm or z_stats)
        if z_stats:
            stats = torch.load(z_stats, map_location='cpu', weights_only=False)
            self.mean = torch.as_tensor(stats['mean'], device=self.device)
            self.std = torch.as_tensor(stats['std'], device=self.device).clamp(min=1e-4)
        else:
            self.mean, self.std = self.net.z_mean, self.net.z_std.clamp(min=1e-4)

    def bind(self, arrays, metadata):
        validate_budget(self.pl.config.NUM_AGENTS, metadata)
        self.arrays, self.metadata = arrays, metadata
        with self.torch.inference_mode():
            self.gt_skill = self.net.encode_gt_skill([self.mapping(tuple(range(min(metadata['K'], metadata['N']))))], self.device)
        return self

    def mapping(self, order):
        a = self.arrays
        return dict(agents=np.concatenate([a['ego'][None], a['pool'][list(order)]]),
                    matrix=a['matrix'], labels=a['labels'], token=self.metadata['scenario_token'])

    def score_mapping(self, mapping):
        torch = self.torch
        if self.pl.training or any(p.requires_grad for p in self.pl.parameters()):
            raise RuntimeError('Model must remain frozen and in eval mode')
        with torch.inference_mode():
            z = self.net.predict_skill([mapping], self.device)
            prediction = self.net.decoder.decode(z)
            gt = torch.as_tensor(mapping['labels'], device=self.device, dtype=torch.float32)[None, ..., :2]
            if prediction.shape != gt.shape:
                raise ValueError(f'Expected single fixed ego trajectory; got {prediction.shape}, {gt.shape}')
            distances = torch.linalg.vector_norm(prediction-gt, dim=-1)
            ade, fde = distances.mean().item(), distances[0, -1].item()
            if not np.isfinite([ade, fde]).all() or not torch.isfinite(z).all():
                raise ValueError('Nonfinite trajectory or skill prediction')
            result = dict(J=ade, minADE=ade, minFDE=fde, miss=float(fde > 2.),
                          z_pred=z[0].cpu().numpy().tolist(),
                          z_gt=self.gt_skill[0].cpu().numpy().tolist())
            if self.normalized_available:
                result['z_pred_norm'] = ((z-self.mean)/self.std)[0].cpu().numpy().tolist()
                result['z_gt_norm'] = ((self.gt_skill-self.mean)/self.std)[0].cpu().numpy().tolist()
            return result

    def __call__(self, order):
        return self.score_mapping(self.mapping(order))
