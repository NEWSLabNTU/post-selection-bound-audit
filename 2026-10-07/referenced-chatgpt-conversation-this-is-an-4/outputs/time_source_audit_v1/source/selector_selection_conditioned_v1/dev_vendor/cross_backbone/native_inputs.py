"""Observable current-state sidecar for each native WF candidate domain."""
import importlib
import sys
from pathlib import Path
import numpy as np
from .common import read, write, require, load_npz, save_npz, sha, digest, commit, verify_commit
from .panel import panel, scene, require_alignment
from .legacy_core import valid_rows, rotate


def prepare(c):
    p = panel(c)
    require_alignment(c)
    rows = []
    helper = None
    for e in p['entries']:
        sid = e['scene_id']
        source = Path(c['sf_source']) / 'prepared' / sid / 'inputs.npz'
        sf = load_npz(source)
        s, w = scene(c, e, 'SF'), scene(c, e, 'WF')
        st, wt = s['metadata']['agent_tokens'], w['metadata']['agent_tokens']
        out = Path(c['run_root']) / 'native_inputs/WF' / (sid + '.npz')
        contract = digest([p['contract'], sid, sha(source), sha(Path(c['wf_pools_root']) / (sid + '.npz'))])
        if out.with_suffix('.json').exists():
            old = verify_commit(out.with_suffix('.json'), contract)
            rows.append(dict(scene_id=sid, N=len(wt), native_only=len(old['native_only_tokens']), reused=True))
            continue
        extra = set(wt) - set(st)
        raw = None
        if extra:
            if helper is None:
                project = Path(c['models']['WF']['project_root'])
                sys.path.insert(0, str(project))
                helper = importlib.import_module('utils.common_utils')
            from .extract_wayformer import scenario_for
            raw = scenario_for(e, c, helper)
            origin = raw.initial_ego_state.rear_axle
            rotation = np.pi / 2 - origin.heading
            current = {str(obj.track_token): obj for obj in raw.get_tracked_objects_at_iteration(0).tracked_objects}
        present = []
        for token, hist in zip(wt, w['arrays']['pool']):
            if token in st:
                j = st.index(token)
                columns = [0, 1, 2, 3, 5, 6, 7, 8]
                require(np.array_equal(hist[:, columns], sf['pool'][j][:, columns]), 'Common actor physical history changed')
                present.append(sf['present'][j].copy())
            else:
                valid = valid_rows(hist)
                h, t = hist[valid], sf['history_times'][valid]
                require(len(h) >= 2, 'Extra native candidate has insufficient history')
                vehicle = bool(h[-1, 6] == 1)
                obj = current.get(token)
                if obj is None:
                    velocity = (h[-1, :2] - h[-2, :2]) / (t[-1] - t[-2])
                    position = h[-1, :2] - t[-1] * velocity
                    present.append([*position, h[-1, 2], *velocity, 0., float(vehicle)])
                else:
                    require((obj.tracked_object_type.name == 'VEHICLE') == vehicle, 'Native candidate type mismatch')
                    pos = rotate([obj.center.x - origin.x, obj.center.y - origin.y], rotation)
                    vel = rotate([obj.velocity.x, obj.velocity.y], rotation)
                    present.append([*pos, float(obj.center.heading + rotation), *vel, 1., float(vehicle)])
        present = np.asarray(present, dtype=np.float32)
        arrays = dict(pool=w['arrays']['pool'], ego=w['arrays']['ego'], present=present,
                      history_times=sf['history_times'], ego_present=sf['ego_present'],
                      skill_eligible=(present[:, 5] == 1) & (present[:, 6] == 1))
        require(arrays['present'].shape == (len(wt), 7), 'Wrong WF input cardinality')
        save_npz(out, **arrays)
        commit(out.with_suffix('.json'), contract, [out], native_tokens=wt,
               original_SF_tokens=st, native_only_tokens=sorted(extra),
               past_current_only=True, future_GT_read=False)
        rows.append(dict(scene_id=sid, N=len(wt), native_only=len(extra)))
    write(Path(c['run_root']) / 'audit/native_feature_inputs.json',
          dict(contract=p['contract'], passed=True, model='WF', past_current_only=True, rows=rows))


def load(c, sid):
    path = Path(c['run_root']) / 'native_inputs/WF' / (sid + '.npz')
    record = read(path.with_suffix('.json'))
    p = panel(c, False)
    contract = digest([p['contract'], sid,
        sha(Path(c['sf_source']) / 'prepared' / sid / 'inputs.npz'),
        sha(Path(c['wf_pools_root']) / (sid + '.npz'))])
    verify_commit(path.with_suffix('.json'), contract)
    return load_npz(path), record
