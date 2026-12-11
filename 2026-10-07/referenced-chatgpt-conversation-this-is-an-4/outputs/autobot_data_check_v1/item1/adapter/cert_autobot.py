"""autobot_cert_v1 step 3 (new env autobot_v1). Usage: python cert_autobot.py cpu | gpu
cpu : scenario construction, ScenarioNet conversion, UniTraj preprocessing (memory + disk), checks 1-6, 8, 10-12, disk/time measurement
gpu : random-init AutoBot (seed 20261013) forward only, checks 7 and 9
No source file of UniTraj / ScenarioNet / nuplan-devkit is modified; the custom-set dataset is a subclass defined here."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
os.environ.setdefault('WANDB_MODE', 'disabled'); os.environ['OMP_NUM_THREADS'] = '4'; os.environ['MKL_NUM_THREADS'] = '4'; os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
import copy, csv, hashlib, inspect, json, pickle, sqlite3, textwrap, time, types
from pathlib import Path
import numpy as np

B = Path('/root/autodl-tmp'); A = B / 'autobot_cert_v1'; OUT = A / 'cert'; REPOS = A / 'repos'; WORK = A / 'work'
MAPROOT = (B / 'wf_risk_cd_gpu_v3/inputs/maps').resolve(); DEVDIR = (B / 'data_expansion_audit_v1/new_data/ordinary_development').resolve()
part = json.loads((B / 'data_expansion_audit_v1/NEW_DATA_PARTITION.json').read_text())
ALLOW = set(part['development_groups']); DENY = set(part['sealed_confirmation_groups']); assert len(ALLOW) == 80 and len(DENY) == 20 and not ALLOW & DENY
group_of = lambda p: '_'.join(Path(p).name.split('_')[:2]); OPENED = set(); _connect = sqlite3.connect
def guarded_connect(database, *a, **k):
    """All sqlite opens of this process (and forked workers): read-only; DBs must be development (allow-list) and not sealed (deny-list)."""
    s = str(database); s = s[5:].split('?')[0] if s.startswith('file:') else s; p = Path(s).resolve(); k.pop('uri', None)
    if MAPROOT in p.parents: return _connect('file:' + str(p) + '?mode=ro', *a, uri=True, **k)
    g = group_of(p)
    assert p.suffix == '.db' and p.parent == DEVDIR and g in ALLOW, 'DB not in allow-list: ' + str(p)
    assert g not in DENY, 'DB in deny-list: ' + g
    OPENED.add(str(p)); return _connect('file:' + str(p) + '?mode=ro', *a, uri=True, **k)
sqlite3.connect = guarded_connect
_cpu = os.cpu_count; os.cpu_count = lambda: 8          # UniTraj uses cpu_count()//2 worker processes; keep it small (no source change)

MODEL_KEYS = ['obj_trajs', 'obj_trajs_mask', 'track_index_to_predict', 'map_polylines', 'map_polylines_mask']   # read by AutoBotEgo.forward
def jdump(name, obj): (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o)), encoding='utf-8')

def stub_package(name, path):
    """Import sub-modules without executing the package __init__ (which imports every model incl. MTR CUDA ops)."""
    m = types.ModuleType(name); m.__path__ = [str(path)]; sys.modules[name] = m

def build_cfg(data_dir=None, cache_dir=None):
    from omegaconf import OmegaConf
    base = OmegaConf.load(REPOS / 'UniTraj/unitraj/configs/config.yaml'); method = OmegaConf.load(REPOS / 'UniTraj/unitraj/configs/method/autobot.yaml')
    base = OmegaConf.to_container(base); base.pop('defaults', None); default = dict(base); default.update(OmegaConf.to_container(method))
    over = dict(past_len=21, future_len=30, only_train_on_ego=True, remove_outliers=False, load_num_workers=0, use_cache=False, overwrite_cache=True, store_data_in_memory=False,
                max_data_num=[None], starting_frame=[0], debug=True)
    if data_dir: over.update(train_data_path=[str(data_dir)], val_data_path=[str(data_dir)], cache_path=str(cache_dir))
    merged = dict(default); merged.update(over); merged['method'] = OmegaConf.to_container(method)
    diff = {k: dict(default=default.get(k, '<absent>'), used=v) for k, v in over.items() if default.get(k, '<absent>') != v}
    return OmegaConf.create(merged), diff

def make_dataset_classes():
    from unitraj.datasets.base_dataset import BaseDataset
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    src = textwrap.dedent(inspect.getsource(BaseDataset.get_agent_data))
    line = "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
    assert src.count(line) == 1, 'native Top-K line not found exactly once'
    new_src = src.replace(line, "topk_idxs = self._select(object_dist_to_center, valid_past_mask, max_num_agents)").replace('def get_agent_data(', 'def get_agent_data_custom(', 1)
    (OUT / 'generated_get_agent_data_custom.py').write_text('# verbatim copy of BaseDataset.get_agent_data with ONE line replaced by a selection hook\n' + new_src, encoding='utf-8')
    import unitraj.datasets.base_dataset as bd
    ns = dict(vars(bd)); exec(compile(new_src, 'generated_get_agent_data_custom', 'exec'), ns)

    class MemoryDataset(AutoBotDataset):
        """Original code path, only without the disk loader (load_data is skipped)."""
        def __init__(self, config):
            self.is_validation = True; self.config = config; self.data_loaded_memory = []; self.file_cache = {}; self.starting_frame = 0; self.mask_after_topk = None
        def get_agent_data(self, *a, **k):
            r = super().get_agent_data(*a, **k); self.mask_after_topk = np.array(r[1], copy=True); return r
        def run(self, sd):
            return self.postprocess(self.process(self.preprocess(copy.deepcopy(sd))))

    class CustomSetDataset(MemoryDataset):
        """custom=None -> native selection through the copied body (records slot ids); custom=[tokens] -> ego + given tokens in the given order."""
        custom = None; slot_ids = None; slot_dist = None; n_valid_past = None; valid_ids = None
        def process(self, internal_format):
            self._ids = np.array(internal_format['track_infos']['object_id'], dtype=object); self._types = np.array(internal_format['track_infos']['object_type']); self._sdc = internal_format['sdc_track_index']
            return super().process(internal_format)
        def get_agent_data(self, *a, **k):
            r = ns['get_agent_data_custom'](self, *a, **k); self.mask_after_topk = np.array(r[1], copy=True); return r
        def _select(self, dist, valid_past_mask, max_num_agents):
            ids = self._ids[valid_past_mask]; self.valid_ids = list(ids); self.valid_types = list(self._types[valid_past_mask]); assert dist.shape[0] == 1
            if self.custom is None: idx = np.argsort(dist, axis=-1)[:, :max_num_agents]
            else:
                pos = {t: i for i, t in enumerate(ids)}; idx = np.array([[pos['ego']] + [pos[t] for t in self.custom]]); assert idx.shape[1] <= max_num_agents
            self.slot_ids = [ids[i] for i in idx[0]]; self.slot_types = [int(self.valid_types[i]) for i in idx[0]]; self.slot_dist = [float(dist[0, i]) for i in idx[0]]
            self.all_dist_sorted = np.sort(dist[0]).tolist(); return idx
    return MemoryDataset, CustomSetDataset

def equal_records(a, b):
    """elementwise exact equality of two UniTraj records; returns list of differing keys."""
    bad = []
    for k in sorted(set(a) | set(b)):
        if k not in a or k not in b: bad.append(k + ':missing'); continue
        x, y = a[k], b[k]
        if isinstance(x, (bytes, np.bytes_)): x = x.decode()
        if isinstance(y, (bytes, np.bytes_)): y = y.decode()
        if isinstance(x, np.ndarray) or isinstance(y, np.ndarray):
            x, y = np.asarray(x), np.asarray(y)
            if x.shape != y.shape or x.dtype != y.dtype or not np.array_equal(x, y, equal_nan=(x.dtype.kind == 'f')): bad.append(k)
        elif not (x == y): bad.append(k)
    return bad

def phase_cpu():
    assert os.environ.get('CUDA_VISIBLE_DEVICES') == ''
    W = json.loads((OUT / 'windows_sfwf_frames.json').read_text())['windows']; WORK.mkdir(exist_ok=False)
    import_log = {'package __init__ bypass': 'unitraj.models and unitraj.datasets are registered as namespace stubs (their __init__ imports every model/dataset; see logs_import_tests*.txt)'}
    stub_package('unitraj.models', REPOS / 'UniTraj/unitraj/models'); stub_package('unitraj.datasets', REPOS / 'UniTraj/unitraj/datasets')
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
    from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
    from nuplan.database.nuplan_db.lidar_pc import LidarPc
    fields = ['token', 'next_token', 'prev_token', 'ego_pose_token', 'lidar_token', 'scene_token']
    def nullsafe(cls, row):
        keys = set(row.keys()); d = {f: (row[f].hex() if f in keys and row[f] is not None else None) for f in fields}; d.update({f: row[f] if f in keys else None for f in ['filename', 'timestamp']}); return cls(**d)
    native_from_db_row = LidarPc.from_db_row; import_log['LidarPc.from_db_row replaced in-process by the null-safe adapter used by the existing pipeline (data.py:54-57)'] = True
    LidarPc.from_db_row = classmethod(nullsafe)
    from scenarionet.converter.nuplan.utils import convert_nuplan_scenario
    from scenarionet.converter.utils import write_to_directory
    MAPVER = json.loads((B / 'selector_selection_conditioned_v1/development/plan.json').read_text())['map_version']
    cfg, diff = build_cfg(WORK / 'sn/val/nuplan_cert', WORK / 'cache'); jdump('config_diff.json', diff)
    from omegaconf import OmegaConf
    (OUT / 'config_used.yaml').write_text(OmegaConf.to_yaml(cfg), encoding='utf-8')
    MemoryDataset, CustomSetDataset = make_dataset_classes(); mem = MemoryDataset(cfg); cus = CustomSetDataset(cfg)
    rows = []; scenarios = []; sds = {}; records = {}; counts = dict(anchors_in=len(W)); t_conv = []
    for w in W:
        sid = w['scene_id']; r = dict(scene_id=sid, group=w['group'], city=w['city']); rows.append(r)
        assert w['group'] in ALLOW and w['group'] not in DENY
        con = sqlite3.connect(w['file']); mapname = con.execute('SELECT map_version FROM log').fetchone()[0]; con.close()
        try:
            sc = NuPlanScenario(data_root=str(Path(w['file']).parent), log_file_load_path=w['file'], initial_lidar_token=w['past_tokens'][0], initial_lidar_timestamp=w['past_timestamps_us'][0], scenario_type='unknown',
                                map_root=str(MAPROOT), map_version=MAPVER, map_name=mapname, scenario_extraction_info=ScenarioExtractionInfo('unknown', 5.1, 0.0, 0.5), ego_vehicle_parameters=get_pacifica_parameters())
            toks = list(sc._lidarpc_tokens); ts = [int(sc.get_time_point(i).time_us) for i in range(len(toks))]
        except Exception as e:
            r.update(stage_failed='scenario', error=repr(e)[:300]); continue
        exp_tok = w['past_tokens'] + [w['anchor_token']] + w['future_tokens']; exp_ts = w['past_timestamps_us'] + [w['anchor_timestamp_us']] + w['future_timestamps_us']
        r.update(scenario_frames=len(toks), database_interval=sc.database_interval, frame20_is_anchor=bool(len(toks) > 20 and toks[20] == w['anchor_token'] and ts[20] == w['anchor_timestamp_us']),
                 history_tokens_equal=toks[:20] == w['past_tokens'], history_timestamps_equal=ts[:20] == w['past_timestamps_us'],
                 scoring_tokens_equal=toks[21:51] == w['future_tokens'], scoring_timestamps_equal=ts[21:51] == w['future_timestamps_us'],
                 frames_0_50_all_equal=(toks[:51] == exp_tok and ts[:51] == exp_ts), max_step_ms=float(np.max(np.diff(ts[:51])) / 1e3), min_step_ms=float(np.min(np.diff(ts[:51])) / 1e3),
                 seconds_from_shard_start_to_first_frame=(ts[0] - w['shard_first_timestamp_us']) / 1e6, seconds_from_last_scoring_frame_to_shard_end=(w['shard_last_timestamp_us'] - ts[50]) / 1e6 if len(ts) > 50 else None)
        e20 = sc.get_ego_state_at_iteration(20); r['ego_center_to_rear_axle_m'] = float(np.hypot(e20.center.x - e20.rear_axle.x, e20.center.y - e20.rear_axle.y))
        t0 = time.time()
        try: sd = convert_nuplan_scenario(sc, 'v1.1')
        except Exception as e:
            r.update(stage_failed='convert', error=repr(e)[:300]); continue
        t_conv.append(time.time() - t0); r['convert_seconds'] = t_conv[-1]; r['sd_id'] = sd['id']; scenarios.append(sc); sds[sid] = sd
        # ---- check 6 material: no front padding, ego valid on all 51 frames
        ego = sd['tracks']['ego']['state']; r.update(sd_length=int(sd['length']), ego_valid_frames_0_50=int(np.asarray(ego['valid'])[:51].sum()), front_padding_triggered=bool(int(sd['length']) < 51))
        # ---- memory path (original code) and custom path
        try: out = mem.run(sd)
        except Exception as e:
            r.update(stage_failed='unitraj_memory', error=repr(e)[:300]); continue
        if out is None or len(out) != 1:
            r.update(stage_failed='unitraj_memory', error='records=%s' % (None if out is None else len(out))); continue
        rec = out[0]; records[sid] = rec; mask_topk = mem.mask_after_topk[0]
        r['remove_outliers_false_mask_unchanged'] = bool(np.array_equal(rec['obj_trajs_mask'], mask_topk))
        cus.custom = None; nat = cus.run(sd)[0]; native_slots = list(cus.slot_ids); native_types = list(cus.slot_types); dist_sorted = cus.all_dist_sorted
        r['copied_body_native_equals_original'] = not equal_records(rec, nat)
        cus.custom = [t for t in native_slots if t != 'ego']; idt = cus.run(sd)[0]; bad = equal_records(rec, idt)
        r.update(identity_custom_equals_original=not bad, identity_differing_keys=';'.join(bad), native_slot0_is_ego=native_slots[0] == 'ego', native_real_slots=len(native_slots))
        # ---- check 8/11 material (ids, types, valid frames only)
        ut_ids = [t for t in cus.valid_ids if t != 'ego']; ut_type = dict(zip(cus.valid_ids, cus.valid_types)); sf, wf = set(w['SF_tokens']), set(w['WF_tokens']); ut = set(ut_ids)
        m = np.asarray(rec['obj_trajs_mask']); slot_valid = m.sum(1)[:len(native_slots)]
        r.update(ut_candidates_non_ego=len(ut), ut_candidates_type0=sum(ut_type[t] == 0 for t in ut_ids), SF_tokens=len(sf), WF_tokens=len(wf), SF_not_in_UT=len(sf - ut), WF_not_in_UT=len(wf - ut),
                 UT_not_in_SF=len(ut - sf), UT_not_in_SF_type0=sum(ut_type[t] == 0 for t in ut - sf), UT_not_in_SF_dynamic=sum(ut_type[t] != 0 for t in ut - sf), UT_not_in_WF=len(ut - wf), UT_not_in_WF_dynamic=sum(ut_type[t] != 0 for t in ut - wf),
                 top14_static=sum(1 for t, ty in zip(native_slots[1:], native_types[1:]) if ty == 0), top14_history_lt2=int((slot_valid[1:] < 2).sum()), top14_not_valid_at_current=int((m[1:len(native_slots), -1] == 0).sum()),
                 top14_in_SF=sum(t in sf for t in native_slots[1:]), top14_in_WF=sum(t in wf for t in native_slots[1:]),
                 distance_ties_among_candidates=int((np.diff([d for d in dist_sorted if d < 1e9]) == 0).sum()), tie_at_cutoff=bool(len(dist_sorted) > 15 and dist_sorted[14] == dist_sorted[15] and dist_sorted[14] < 1e9))
        # ---- check 5 perturbations (in memory): future traffic lights, ScenarioNet ego velocity, route flag
        sd2 = copy.deepcopy(sd); lights = 0
        for v in sd2['dynamic_map_states'].values():
            st = v['state']['object_state']
            for i in range(21, len(st)): st[i] = 'TRAFFIC_LIGHT_RED' if st[i] != 'TRAFFIC_LIGHT_RED' else 'TRAFFIC_LIGHT_GREEN'; lights += 1
        sd2['tracks']['ego']['state']['velocity'] = np.asarray(sd2['tracks']['ego']['state']['velocity']) + 7.0; routes = 0
        for v in sd2['map_features'].values():
            if isinstance(v, dict) and 'is_sdc_route' in v: v['is_sdc_route'] = not v['is_sdc_route']; routes += 1
        per = mem.run(sd2)[0]
        r.update(perturbed_light_states=lights, perturbed_route_flags=routes, perturb_model_inputs_bitwise_equal=all(np.array_equal(np.asarray(rec[k])[..., :2] if k in ('obj_trajs', 'map_polylines') else rec[k], np.asarray(per[k])[..., :2] if k in ('obj_trajs', 'map_polylines') else per[k]) for k in MODEL_KEYS),
                 perturb_other_keys_changed=';'.join(equal_records(rec, per)))
    counts.update(scenario_built=sum('scenario_frames' in r for r in rows), converted_in_memory=len(sds), unitraj_memory_records=len(records))
    # ---- disk path: ScenarioNet writer -> UniTraj loader/cache -> dataloader
    t0 = time.time(); snroot = WORK / 'sn/val/nuplan_cert'; snroot.parent.mkdir(parents=True)
    write_to_directory(convert_func=convert_nuplan_scenario, scenarios=scenarios, output_path=str(snroot), dataset_version='v1.1', dataset_name='nuplan', overwrite=False, num_workers=1)
    t_write = time.time() - t0; pk = sorted(p for p in snroot.rglob('sd_*.pkl')); counts['scenario_files_written'] = len(pk)
    from scenarionet.common_utils import read_dataset_summary
    _, summary_list, mapping = read_dataset_summary(str(snroot)); counts['dataset_summary_entries'] = len(summary_list)
    os.chdir(WORK); from unitraj.datasets.autobot_dataset import AutoBotDataset
    t0 = time.time(); ds = AutoBotDataset(config=cfg, is_validation=True); t_cache = time.time() - t0; counts['cache_records'] = len(ds)
    from torch.utils.data import DataLoader
    loader = DataLoader(ds, batch_size=1, shuffle=False, num_workers=0, collate_fn=ds.collate_fn); counts['dataloader_batches'] = len(loader)
    id2sid = {r['sd_id']: r['scene_id'] for r in rows if 'sd_id' in r}; seen = set(); disk = {}
    for i in range(len(ds)):
        rec = ds[i]; sid = id2sid[rec['scenario_id']]; seen.add(sid); disk[sid] = rec
    for r in rows:
        sid = r['scene_id']
        if sid in records:
            if sid in disk: bad = equal_records(records[sid], disk[sid]); r.update(disk_equals_memory=not bad, disk_differing_keys=';'.join(bad))
            else: r.update(disk_equals_memory=False, disk_differing_keys='missing in cache')
    nb = 0
    for batch in loader:
        sid = id2sid[batch['input_dict']['scenario_id'][0]]; nb += 1
        for k in MODEL_KEYS: assert np.array_equal(np.asarray(batch['input_dict'][k][0]), np.asarray(disk[sid][k])), ('dataloader differs from cache record', sid, k)
    counts['dataloader_items_checked'] = nb; ds.close_files()
    counts['count_mismatch_notes'] = [dict(scene_id=r['scene_id'], stage=r['stage_failed'], error=r.get('error')) for r in rows if 'stage_failed' in r] + [dict(scene_id=s, stage='cache', error='not in cache') for s in records if s not in disk]
    # ---- save model inputs for the GPU phase (inputs only; file stays inside this audit dir)
    with (WORK / 'records_for_forward.pkl').open('wb') as f: pickle.dump({s: records[s] for s in records}, f)
    sizes = dict(scenarionet_pkl_bytes=[p.stat().st_size for p in pk], scenarionet_dir_bytes=sum(p.stat().st_size for p in snroot.rglob('*') if p.is_file()), cache_dir_bytes=sum(p.stat().st_size for p in (WORK / 'cache').rglob('*') if p.is_file()),
                 cache_records=len(ds), convert_seconds=t_conv, write_to_directory_seconds=t_write, unitraj_cache_build_seconds=t_cache, unitraj_tmp_bytes=sum(p.stat().st_size for p in (WORK / 'tmp').rglob('*') if p.is_file()) if (WORK / 'tmp').exists() else 0)
    jdump('counts_cpu.json', dict(counts=counts, import_log=import_log, sizes=sizes, db_opened=sorted(OPENED)))
    keys = []
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with (OUT / 'cert_windows.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(json.dumps(dict(counts=counts, import_log=import_log, sizes={k: (v if not isinstance(v, list) else [round(float(np.mean(v)), 3), len(v)]) for k, v in sizes.items()}), ensure_ascii=False, default=str))
    def frac(k): return '%d/%d' % (sum(bool(r.get(k)) for r in rows), len(rows))
    for k in ['frame20_is_anchor', 'history_tokens_equal', 'scoring_tokens_equal', 'frames_0_50_all_equal', 'identity_custom_equals_original', 'copied_body_native_equals_original', 'disk_equals_memory', 'remove_outliers_false_mask_unchanged', 'perturb_model_inputs_bitwise_equal', 'native_slot0_is_ego']: print(k, frac(k))
    print('front padding', sum(bool(r.get('front_padding_triggered')) for r in rows), 'failed', [(r['scene_id'], r.get('stage_failed'), r.get('error')) for r in rows if 'stage_failed' in r][:5])

def phase_gpu():
    import subprocess, torch
    used = int(subprocess.check_output(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits']).decode().split()[0]); apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader']).decode().split()
    assert used < 200 and not apps, 'GPU not idle'
    torch.set_num_threads(4); torch.use_deterministic_algorithms(True); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.backends.cudnn.benchmark = False
    stub_package('unitraj.models', REPOS / 'UniTraj/unitraj/models'); stub_package('unitraj.datasets', REPOS / 'UniTraj/unitraj/datasets')
    from unitraj.models.autobot.autobot import AutoBotEgo
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    cfg, _ = build_cfg(); recs = pickle.loads((WORK / 'records_for_forward.pkl').read_bytes()); sids = sorted(recs)
    torch.manual_seed(20261013); np.random.seed(20261013); model = AutoBotEgo(cfg).eval().requires_grad_(False).cuda()
    nparam = sum(p.numel() for p in model.parameters()); collate = AutoBotDataset.collate_fn
    def batch_of(ids, perm=None):
        items = [dict(recs[s]) for s in ids]
        if perm is not None:
            for it in items:
                n = it['obj_trajs'].shape[0]; order = np.r_[0, 1 + perm[:n - 1]] if n > 1 else np.array([0])
                for k in ['obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos', 'obj_trajs_future_state', 'obj_trajs_future_mask']: it[k] = np.ascontiguousarray(it[k][order])
        b = collate(None, items); b['input_dict'] = {k: (v.cuda() if torch.is_tensor(v) else v) for k, v in b['input_dict'].items()}; return b
    def fwd(ids, perm=None):
        with torch.inference_mode(): out, _ = model(batch_of(ids, perm))
        return out['predicted_trajectory'][..., :2].float().cpu().numpy(), out['predicted_probability'].float().cpu().numpy()
    rows = []; ref = {}
    for s in sids:
        runs = [fwd([s]) for _ in range(3)]; t0, p0 = runs[0]; ref[s] = (t0[0], p0[0])
        dt = max(float(np.abs(t - t0).max()) for t, _ in runs[1:]); dp = max(float(np.abs(p - p0).max()) for _, p in runs[1:]); tops = [int(np.argmax(p[0])) for _, p in runs]
        rows.append(dict(scene_id=s, output_traj_shape=list(t0.shape), prob_sum=float(p0.sum()), repeat_max_traj_diff_m=dt, repeat_max_prob_diff=dp, top1=tops[0], top1_identical_3_runs=len(set(tops)) == 1,
                         finite=bool(np.isfinite(t0).all() and np.isfinite(p0).all())))
    by = {r['scene_id']: r for r in rows}
    for i in range(0, len(sids), 8):
        ids = sids[i:i + 8]; t, p = fwd(ids)
        for j, s in enumerate(ids): by[s].update(batch8_size=len(ids), batch8_vs_batch1_traj_diff_m=float(np.abs(t[j] - ref[s][0]).max()), batch8_vs_batch1_prob_diff=float(np.abs(p[j] - ref[s][1]).max()), batch8_top1_switch=bool(int(np.argmax(p[j])) != by[s]['top1']))
    rng = np.random.default_rng(20261013); perm = rng.permutation(14)
    for s in sids:
        n_real = int((recs[s]['obj_trajs_mask'].sum(1) > 0).sum()); t, p = fwd([s], perm)
        by[s].update(real_slots=n_real, shuffle_traj_diff_m=float(np.abs(t[0] - ref[s][0]).max()), shuffle_prob_diff=float(np.abs(p[0] - ref[s][1]).max()), shuffle_top1_changed=bool(int(np.argmax(p[0])) != by[s]['top1']))
    peak = torch.cuda.max_memory_allocated() / 2 ** 20
    with (OUT / 'cert_forward.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    mx = lambda k: max(r[k] for r in rows)
    res = dict(windows=len(rows), seed=20261013, parameters=nparam, torch=torch.__version__, device=torch.cuda.get_device_name(), settings='eval, inference_mode, use_deterministic_algorithms(True), TF32 off, CUBLAS_WORKSPACE_CONFIG=:4096:8, default float32 matmul precision',
               shuffle_permutation=perm.tolist(), all_finite=all(r['finite'] for r in rows), repeat_max_traj_diff_m=mx('repeat_max_traj_diff_m'), repeat_max_prob_diff=mx('repeat_max_prob_diff'), top1_identical=sum(r['top1_identical_3_runs'] for r in rows),
               criterion7_passed=bool(mx('repeat_max_traj_diff_m') <= 1e-5 and mx('repeat_max_prob_diff') <= 1e-6 and all(r['top1_identical_3_runs'] for r in rows)),
               batch8_max_traj_diff_m=mx('batch8_vs_batch1_traj_diff_m'), batch8_max_prob_diff=mx('batch8_vs_batch1_prob_diff'), batch8_top1_switches=sum(r['batch8_top1_switch'] for r in rows),
               shuffle_max_traj_diff_m=mx('shuffle_traj_diff_m'), shuffle_max_prob_diff=mx('shuffle_prob_diff'), shuffle_top1_changes=sum(r['shuffle_top1_changed'] for r in rows), peak_gpu_MiB=peak, gpu_before=dict(used_MiB=used, apps=apps))
    jdump('counts_gpu.json', res); print(json.dumps(res, ensure_ascii=False))

if __name__ == '__main__':
    {'cpu': phase_cpu, 'gpu': phase_gpu}[sys.argv[1]]()
