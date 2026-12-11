"""Capture the actual pre-TopK tensor without modifying training preprocessing."""
from pathlib import Path
import numpy as np

from .common import SCHEMA, SOURCE_REVISION, sha256, write_json


def first_seen_token_ids(observations, types):
    """Match local extract_agent_feature: preserve raw object order, not type grouping."""
    token_ids = {}
    for observation in observations:
        for obj in observation.tracked_objects:
            if obj.tracked_object_type in types and obj.track_token not in token_ids:
                token_ids[obj.track_token] = len(token_ids)
    return token_ids


def extract_scenario(scenario, directory, iteration=0):
    import torch
    from Wayformer.wf_dataset import (data_processor, sampled_tracked_objects_to_agents,
                                      sampled_tracked_ego_to_tensor, config)
    from Wayformer.utils import TrackedObjectType

    class CaptureProcessor(data_processor):
        def collect_agents(self):
            # Adapter for the user's audited token-aware local pipeline.
            anchor = self.scenario.get_ego_state_at_iteration(self.iteration)
            rot = -anchor.rear_axle.heading + np.pi / 2.0
            ego_x, ego_y = anchor.rear_axle.x, anchor.rear_axle.y
            observations = [frame.tracked_objects for frame in
                self.scenario.get_past_tracked_objects(iteration=self.iteration,
                    time_horizon=self.past_time_horizon, num_samples=self.num_past_poses)]
            ego_states = self.scenario.get_ego_past_trajectory(iteration=self.iteration,
                num_samples=self.num_past_poses, time_horizon=self.past_time_horizon)
            timestamps = list(self.scenario.get_past_timestamps(iteration=self.iteration,
                num_samples=self.num_past_poses, time_horizon=self.past_time_horizon))
            types = [TrackedObjectType.PEDESTRIAN, TrackedObjectType.VEHICLE, TrackedObjectType.BICYCLE]
            self.raw_token_ids = first_seen_token_ids(observations, types)
            extracted = sampled_tracked_objects_to_agents(observations, rot, ego_x, ego_y, timestamps)
            if not isinstance(extracted, tuple) or len(extracted) != 2:
                raise ValueError('This adapter requires the audited local (tensor, tokens) pipeline')
            agents_hist, raw_tokens = extracted
            if len(agents_hist) != len(raw_tokens):
                raise ValueError('Pre-TopK tensor/token mismatch')
            ego_hist = sampled_tracked_ego_to_tensor(ego_states, rot, ego_x, ego_y,
                isPast=True, past_timestamps=timestamps)
            distances = (agents_hist[:, :, :2] ** 2).sum(dim=-1)
            distances[(agents_hist[:, :, 0] == 0) & (agents_hist[:, :, 1] == 0)] = 1e8
            minimum = distances.min(dim=1).values
            order = minimum.argsort()  # exactly the upstream Torch call, on CPU
            self.pool = agents_hist[order].cpu().numpy().copy()
            self.dist2 = minimum[order].cpu().numpy().copy()
            self.original_indices = order.cpu().numpy().copy()
            self.pool_tokens = [str(raw_tokens[int(i)]) for i in self.original_indices]
            self.neighbor_budget = int(config.NUM_AGENTS)-1
            if self.neighbor_budget <= 0:
                raise ValueError('NUM_AGENTS must allow ego plus at least one neighbor')
            self.agent_tokens = ['ego'] + self.pool_tokens[:self.neighbor_budget]
            selected = agents_hist[order][:self.neighbor_budget]
            return torch.cat([ego_hist.unsqueeze(0), selected], dim=0).cpu().numpy()

    processor = CaptureProcessor(scenario, iteration)
    mapping = processor.build_mapping()
    # Independent unchanged processor comparison detects extraction drift.
    original_processor = data_processor(scenario, iteration)
    original_agents = original_processor.collect_agents()
    if not np.array_equal(original_agents, mapping['agents']):
        raise ValueError('Capture differs from original collect_agents baseline')
    if list(original_processor.agent_tokens) != processor.agent_tokens:
        raise ValueError('Capture baseline tokens differ from original pipeline')
    # Same observations and same raw ordering as local feature extraction.
    token_ids = processor.raw_token_ids
    reverse = {idx: token for token, idx in token_ids.items()}
    ids = processor.pool[:, 0, 4].astype(int)
    tokens = processor.pool_tokens
    if [reverse[int(idx)] for idx in ids] != tokens:
        raise ValueError('Returned tokens differ from independently reconstructed first-seen IDs')
    # Eligibility guarantees first-frame presence; interior ones are NOT repaired.
    if len(set(tokens)) != len(tokens):
        raise ValueError('Ambiguous track IDs in original features')
    scene_id = f'{scenario.token}__{iteration}'
    destination = Path(directory) / (scene_id + '.npz')
    if destination.exists() or destination.with_suffix('.json').exists():
        raise FileExistsError(f'Pool already exists: {destination}')
    destination.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(destination, pool=processor.pool, ego=mapping['agents'][0],
                        matrix=mapping['matrix'], labels=mapping['labels'],
                        baseline_agents=mapping['agents'], dist2=processor.dist2,
                        original_indices=processor.original_indices)
    write_json(destination.with_suffix('.json'), dict(
        schema=SCHEMA, upstream_reference_revision=SOURCE_REVISION,
        pipeline_variant='local_token_aware_ego_in_NUM_AGENTS', scene_id=scene_id,
        scenario_token=str(scenario.token), iteration=iteration,
        timestamp_us=int(mapping['timestamp_us']), K=processor.neighbor_budget,
        pipeline_config_NUM_AGENTS=int(config.NUM_AGENTS), ego_slots=1,
        baseline_tokens=processor.agent_tokens, baseline_tokens_equal=True,
        N=len(tokens), agent_tokens=tokens, first_seen_ids=ids,
        raw_type_filtered_tracks=len(token_ids), prefilter_cap=100,
        num_dropped_by_cap=max(0, len(token_ids)-100),
        distance_tie_count=len(processor.dist2)-len(np.unique(processor.dist2)),
        torch_version=torch.__version__, numpy_version=np.__version__,
        ordering='Original CPU torch.argsort on full pool; subsets preserve this total order',
        history_horizon=processor.past_time_horizon, history_samples=processor.num_past_poses,
        future_horizon=processor.future_time_horizon, future_samples=processor.num_future_poses,
        npz_sha256=sha256(destination), baseline_tensor_equal=True))
    return destination


def extract_physics(scenario, pool_metadata):
    """Legacy physical definitions, stored separately and never used by search.

    Future distance is to the fixed initial ego origin (not moving ego).
    Legacy six-second visibility and displacement/6 speed are retained explicitly.
    """
    iteration = pool_metadata['iteration']
    origin = scenario.get_ego_state_at_iteration(iteration).rear_axle
    futures = list(scenario.get_future_tracked_objects(iteration=iteration,
                                                     time_horizon=6., num_samples=60))
    wanted = set(pool_metadata['agent_tokens'])
    points = {token: [] for token in wanted}
    for frame in futures:
        for obj in frame.tracked_objects:
            if obj.track_token in wanted:
                points[obj.track_token].append([obj.center.x, obj.center.y])
    result = {}
    for token, coordinates in points.items():
        xy = np.asarray(coordinates)
        coverage = len(xy) / 60.
        row = dict(future_coverage=coverage, d_future_min=None, future_avg_speed=None)
        if coverage >= .8:
            row.update(d_future_min=float(np.linalg.norm(xy-[origin.x, origin.y], axis=1).min()),
                       future_avg_speed=float(np.linalg.norm(np.diff(xy, axis=0), axis=1).sum()/6.))
        result[token] = row
    return dict(scene_id=pool_metadata['scene_id'], agent_features=result,
                definitions='legacy: 6s/60 frames; >=80% visible; fixed initial ego origin; path_length/6')
