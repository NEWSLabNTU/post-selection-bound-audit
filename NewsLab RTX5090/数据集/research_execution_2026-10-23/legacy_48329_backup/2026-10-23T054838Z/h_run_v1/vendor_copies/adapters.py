"""One frozen native backbone per process. GT never enters predict()."""
import importlib
import inspect
import sys
from abc import ABC, abstractmethod
from pathlib import Path
import numpy as np
from .common import require, sha


class BackboneAdapter(ABC):
    def __init__(self, k):
        self.k = k

    def get_K(self):
        return self.k

    def get_scene_id(self, scene):
        return scene['entry']['scene_id']

    def get_candidate_pool(self, scene):
        return tuple(scene['metadata']['agent_tokens'])

    def get_native_topk(self, scene):
        return tuple(scene['metadata'].get('native_order', self.get_candidate_pool(scene)))[:self.k]

    def ordered_ranks(self, scene, selected_agents):
        tokens = self.get_candidate_pool(scene)
        require(len(selected_agents) == len(set(selected_agents)) == self.k, 'Same-K invariant violated')
        require(set(selected_agents) <= set(tokens), 'Selected token outside candidate pool')
        native = tuple(scene['metadata'].get('native_order', tokens))
        require(set(native) == set(tokens), 'Native-order token domain changed')
        return tuple(tokens.index(t) for t in sorted(selected_agents, key=native.index))

    @abstractmethod
    def predict_subset(self, scene, selected_agents):
        pass

    def evaluate_subset(self, scene, selected_agents):
        prediction = self.predict_subset(scene, selected_agents)
        gt = scene['arrays']['labels'][:, :2]
        require(prediction.shape == gt.shape == (30, 2), 'Primary30-frame XY target changed')
        error = np.linalg.norm(prediction.astype(np.float64) - gt.astype(np.float64), axis=-1)
        return dict(J=float(error.mean()), FDE=float(error[-1]), prediction=prediction)

    def evaluate_subsets(self, scene, selected_subsets):
        return np.asarray([self.evaluate_subset(scene, selected)['J'] for selected in selected_subsets], dtype=np.float64)


def native_import(spec):
    root = Path(spec['project_root']).resolve()
    require(root.is_dir(), 'Native project missing: ' + str(root))
    for name in ('Wayformer', 'diagnostics'):
        existing = sys.modules.get(name)
        if existing is not None and getattr(existing, '__file__', None):
            require(root in Path(existing.__file__).resolve().parents,
                    'Native import collision. SF and WF must run in separate processes.')
    for name, expected in spec.get('source_sha256', {}).items():
        require(sha(root / name) == expected, 'Native source changed: ' + name)
    require(spec.get('checkpoint_sha256') and sha(spec['checkpoint']) == spec['checkpoint_sha256'],
            'Checkpoint absent or fingerprint changed')
    sys.path.insert(0, str(root))
    return root


class SkillFormerAdapter(BackboneAdapter):
    def __init__(self, spec, device='cuda:0', seed=42):
        super().__init__(18)
        native_import(spec)
        # Preserve the audited diagnostics wrapper's set assembly and deterministic latent path.
        from .legacy_adapter import SkillAdapter
        self.native = SkillAdapter(spec, device, seed)
        self.spec = spec

    def evaluate_subset(self, scene, selected_agents):
        # Preserve original float32 torch ADE arithmetic, but remove bind()'s
        # unnecessary GT skill encoding from the inference path.
        prediction = self.predict_tensor(scene, selected_agents)
        torch = self.native.torch
        with torch.inference_mode():
            gt = torch.as_tensor(scene['arrays']['labels'], device=self.native.model.device,
                                 dtype=torch.float32)[None, ..., :2]
            require(prediction.shape == gt.shape == (1, 30, 2), 'SF horizon/output changed')
            error = torch.linalg.vector_norm(prediction - gt, dim=-1)
        return dict(J=float(error.mean()), FDE=float(error[0, -1]), prediction=prediction[0].cpu().numpy())

    def predict_tensor(self, scene, selected_agents):
        ranks = self.ordered_ranks(scene, selected_agents)
        a = scene['arrays']
        mapping = dict(agents=np.concatenate([a['ego'][None], a['pool'][list(ranks)]]),
                       matrix=a['matrix'], token=scene['entry']['scenario_token'])
        native = self.native.model
        with self.native.torch.inference_mode():
            z = native.net.predict_skill([mapping], native.device)
            prediction = native.net.decoder.decode(z)
        require(bool(self.native.torch.isfinite(prediction).all()), 'Nonfinite SF prediction')
        return prediction

    def predict_subset(self, scene, selected_agents):
        return self.predict_tensor(scene, selected_agents)[0].cpu().numpy()


class WayformerAdapter(BackboneAdapter):
    def __init__(self, spec, device='cuda:0', seed=42):
        super().__init__(19)
        self.root = native_import(spec)
        import torch
        self.torch = torch
        torch.set_num_threads(4)
        torch.backends.cudnn.benchmark = False
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.use_deterministic_algorithms(True)
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        module = importlib.import_module('Wayformer.wayformer')
        require(self.root in Path(module.__file__).resolve().parents, 'Wrong WF package source')
        saved = torch.load(spec['checkpoint'], map_location='cpu', weights_only=False)
        require('config' in saved.get('hyper_parameters', {}), 'WF checkpoint has no saved native config')
        cfg = saved['hyper_parameters']['config']
        require(int(cfg.NUM_AGENTS) == 19 and int(cfg.DIM_T) == 20 and int(cfg.pred_horizon) == 30,
                'WF nativeK19/history20/future30 contract differs')
        self.model = module.WayformerPL.load_from_checkpoint(spec['checkpoint'], config=cfg,
                         map_location='cpu', weights_only=False, strict=True).to(device).eval().requires_grad_(False)
        require(not hasattr(self.model.model.decoder, 'vae'), 'WF source is latent SkillFormer')
        utils = importlib.import_module('Wayformer.utils')
        if 'config.USE_HISTORY' in inspect.getsource(utils):
            require(bool(utils.config.USE_HISTORY) == bool(cfg.USE_HISTORY), 'WF global USE_HISTORY differs from checkpoint')
        self.device = torch.device(device)
        self.spec = spec

    def mapping(self, scene, selected_agents):
        ranks = self.ordered_ranks(scene, selected_agents)
        a = scene['arrays']
        agents = np.concatenate([a['ego'][None], a['pool'][list(ranks)]])
        require(agents.shape == (20, 20, 9), 'WF input must contain1ego+19agents')
        return dict(agents=agents, matrix=a['matrix'], token=scene['entry']['scenario_token'])

    def predict_modes(self, scene, selected_agents, count=1):
        require(not self.model.training and all(not p.requires_grad for p in self.model.parameters()), 'WF not frozen')
        with self.torch.inference_mode():
            y = self.model.model.predict([self.mapping(scene, selected_agents)], self.device, num_query=count)
        y = y.detach().cpu().numpy()
        require(y.shape[:3] == (1, count, 30) and y.shape[3] >= 2 and np.isfinite(y).all(), 'Unexpected WF output')
        return y[0, :, :, :2]

    def predict_subset(self, scene, selected_agents):
        return self.predict_modes(scene, selected_agents, 1)[0]

    def evaluate_subsets(self, scene, selected_subsets):
        mappings = [self.mapping(scene, selected) for selected in selected_subsets]
        with self.torch.inference_mode():
            y = self.model.model.predict(mappings, self.device, num_query=1)
        predictions = y.detach().cpu().numpy()[:, 0, :, :2].astype(np.float64)
        target = scene['arrays']['labels'][None, :, :2].astype(np.float64)
        return np.linalg.norm(predictions - target, axis=-1).mean(-1)

    def predict_native_baseline(self, scene, count=1):
        mapping = dict(agents=scene['arrays']['baseline_agents'], matrix=scene['arrays']['matrix'],
                       token=scene['entry']['scenario_token'])
        with self.torch.inference_mode():
            y = self.model.model.predict([mapping], self.device, num_query=count)
        value = y.detach().cpu().numpy()[0, :, :, :2]
        return value[0] if count == 1 else value


def create(c, name):
    spec = c['models'][name]
    return (SkillFormerAdapter if name == 'SF' else WayformerAdapter)(spec, c['device'], c['inference_seed'])
