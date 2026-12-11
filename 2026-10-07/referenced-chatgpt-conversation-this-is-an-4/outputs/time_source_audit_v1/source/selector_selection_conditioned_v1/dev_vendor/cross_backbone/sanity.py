"""Native same-K, no-op replay, repeatability, ordering and GT-isolation gates."""
from copy import deepcopy
from pathlib import Path
import numpy as np
from .common import read, write, require, load_npz, sha
from .panel import panel, scene, require_alignment
from .adapters import create


def native(c, model):
    p = panel(c)
    require_alignment(c)
    adapter = create(c, model)
    rows = []
    for entry in p['entries']:
        s = scene(c, entry, model)
        base = adapter.get_native_topk(s)
        original = adapter.predict_subset(s, base)
        repeated = adapter.predict_subset(s, base)
        error = float(np.abs(original - repeated).max())
        require(error <= c['tolerances']['forward'], 'Repeat forward output differs')
        reverse = adapter.predict_subset(s, tuple(reversed(base)))
        require(np.array_equal(original, reverse), 'Canonical ordering is not restored')
        poisoned = deepcopy(s)
        poisoned['arrays']['labels'] = np.full((30, 3), np.nan, np.float32)
        require(np.array_equal(original, adapter.predict_subset(poisoned, base)), 'Future GT leaked into prediction')
        require(len(base) == len(set(base)) == adapter.get_K(), 'Native K changed')
        if model == 'WF':
            raw = adapter.predict_native_baseline(s)
            require(np.array_equal(raw, original), 'WF no-op does not reproduce native distance baseline output')
        else:
            # Replay both original tensor and original audited score wrapper.
            adapter.native.bind(s['arrays'], s['metadata'])
            old = adapter.native(tuple(range(18)))
            current = adapter.evaluate_subset(s, base)
            cache = load_npz(Path(c['sf_source']) / 'prepared' / entry['scene_id'] / 'gains.npz')
            require(abs(current['J'] - old['J']) <= c['tolerances']['forward'], 'SF native metric changed')
            require(abs(current['J'] - float(cache['J0'])) <= c['tolerances']['gain_replay'], 'SF original baseline cache differs')
            raw_mapping = dict(agents=s['arrays']['baseline_agents'], matrix=s['arrays']['matrix'], token=entry['scenario_token'])
            n = adapter.native.model
            with adapter.native.torch.inference_mode():
                raw = n.net.decoder.decode(n.net.predict_skill([raw_mapping], n.device))[0].cpu().numpy()
            require(np.array_equal(raw, original), 'SF no-op tensor output differs')
        # Storage permutation keeps immutable native-order metadata; membership unchanged.
        rng = np.random.default_rng(c['inference_seed'])
        permutation = rng.permutation(len(s['arrays']['pool']))
        permuted = deepcopy(s)
        tokens = tuple(s['metadata']['agent_tokens'])
        permuted['metadata']['native_order'] = list(tokens)
        permuted['metadata']['agent_tokens'] = [tokens[j] for j in permutation]
        permuted['arrays']['pool'] = s['arrays']['pool'][permutation]
        perm = adapter.predict_subset(permuted, base)
        require(np.array_equal(original, perm), 'Token storage permutation changed canonical subset output')
        raw_permutation = None
        native_minADE6 = None
        if model == 'WF':
            mapping = adapter.mapping(s, base)
            mapping['agents'][1:] = mapping['agents'][1:][rng.permutation(adapter.get_K())]
            with adapter.torch.inference_mode():
                raw_perm = adapter.model.model.predict([mapping], adapter.device, num_query=1)[0, 0, :, :2].cpu().numpy()
            raw_permutation = float(np.abs(original - raw_perm).max())
            modes = adapter.predict_modes(s, base, 6)
            native_modes = adapter.predict_native_baseline(s, 6)
            require(np.array_equal(modes, native_modes), 'WF original Top6 baseline modes differ')
            target = adapter.torch.as_tensor(s['arrays']['labels'][None], device=adapter.device)
            y = adapter.torch.as_tensor(modes[None], device=adapter.device)
            native_minADE6 = adapter.model.get_minADE_k(y, target)
            direct_minADE6 = float(np.linalg.norm(modes - s['arrays']['labels'][None, :, :2], axis=-1).mean(-1).min())
            require(abs(native_minADE6 - direct_minADE6) <= c['tolerances']['forward'], 'WF original evaluation metric parity fails')
        rows.append(dict(scene_id=entry['scene_id'], repeated_prediction_max_error=error,
                         native_noop_output_equal=True, future_GT_isolation=True,
                         canonical_storage_permutation_equal=True, raw_WF_token_permutation_max_error=raw_permutation,
                         native_same_panel_minADE6=native_minADE6))
    report = dict(contract=p['contract'], passed=True, model=model, checkpoint_sha256=sha(c['models'][model]['checkpoint']),
                  rows=rows, raw_permutation_interpretation='Diagnostic only: native models may have order sensitivity; canonical subset order is always restored.')
    write(Path(c['run_root']) / 'audit' / (model + '_native_sanity.json'), report)
    return report
