"""CL436 supplement 12 (item J of supplement 11): where ledger and truth are moved into the target agent's heading-aligned
frame, and the unit. Reads code only; runs none of it.

Every cited line is found by its text in a file whose digest is fixed here, and must occur the stated number of times.
Files that exist on 241 only are read from the saved readback (ssh log 1695, stdout digest checked against its meta).
Printed as file:line for the report. Semantics (which line feeds which) are the reading, not something this script proves.
"""
import hashlib
import json
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parent.parent
T5 = S.parents[1]
D = 'cl436_womd_reader_implementation/s12/stage/dev33/'
FILES = {
    'converter': ('cl193_womd_feasibility/sources/scenarionet/scenarionet/converter/waymo/utils.py',
                  'a4c286d831640c59df6e77f4f9a37972dd1b519b880c51382af5e3d437e3f097'),
    'base_dataset': ('cl208_womd_train_full_data/source_readback/base_dataset.py',
                     'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
    'autobot_dataset': ('cl193_womd_feasibility/sources/unitraj/unitraj/datasets/autobot_dataset.py',
                        '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41'),
    'autobot': ('cl208_womd_train_full_data/source_readback/autobot.py',
                'ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431'),
    'stage0_v2': ('cl196_womd_probe_stage0/window_candidates_stage0_v2.py',
                  '8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1'),
    'stage0_cl250': ('cl250_womd_eval_ledger_forward/window_candidates_cl250.py',
                     '2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a'),
    'prepare': ('cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py',
                '9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4'),
    'forward_r3': ('cl250_womd_eval_ledger_forward/forward_cl250_r3.py',
                   'c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21'),
    'forward_s3': ('cl250_womd_eval_ledger_forward/forward_cl250_s3.py',
                   '1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07'),
    'proto': ('cl193_womd_feasibility/sources/waymo/src/waymo_open_dataset/protos/scenario.proto',
              '10fc630afdea2cbf487da4cdff8ef010a0b12b782cffbbca88abb4c9fe5dbc11'),
    'spec': ('cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
             '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'),
}
PACKAGE = {'adapter': 'cl131/model_adapter.py', 'ledger': 'cl131/ledger.py', 'semantics': 'cl131/semantics.py',
           'provider': 'womdr/provider.py', 'seed_main': 'womdr/seed_main.py', 's1': 'womdr/projection_sign.py',
           'bindings': 'womdr/projection_bindings.py'}
STEPS = [
    ('source: WOMD fields copied without a scale', 'converter', [
        'obj_state["state"]["position"][step_count][0] = state.center_x',
        'obj_state["state"]["position"][step_count][1] = state.center_y',
        'obj_state["state"]["heading"][step_count] = state.heading']),
    ('common transform: window, target, centre', 'base_dataset', [
        "all_state = [state['position'], state['length']",
        'all_state = all_state[starting_fame:ending_fame]',
        "ret['current_time_index'] = self.config['past_len'] - 1",
        "if self.config['only_train_on_ego']:",
        "'track_index': [ret['sdc_track_index']],",
        'center_objects_list.append(obj_trajs_full[obj_idx, current_time_index])']),
    ('common transform: the two call sites (past, future) and the operation', 'base_dataset', [
        ('obj_trajs = self.transform_trajs_to_center_coords(', 1),
        ('obj_trajs_future = self.transform_trajs_to_center_coords(', 1),
        ('center_xyz=center_objects[:, 0:3],', 2),
        ('center_heading=center_objects[:, 6],', 2),
        'obj_trajs[:, :, :, 0:center_xyz.shape[1]] -= center_xyz[:, None, None, :]',
        'obj_trajs[:, :, :, 0:2] = common_utils.rotate_points_along_z(',
        ('angle=-center_heading', 2),
        'neighboring_polylines[:, :, 0:3] -= center_objects[:, None, 0:3]']),
    ('no other dataset override', 'autobot_dataset', ['class AutoBotDataset(BaseDataset):']),
    ('ledger inputs: history only, then the common transform', 'stage0_cl250', [
        'state[21:] = 0', 'output=super().get_agent_data(*args,**kwargs)',
        "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"]),
    ('ledger inputs: transformed arrays stored', 'prepare', [
        'starting_frame=[0] * len(converted), only_train_on_ego=True,',
        "INPUT_KEYS = {'max_num_agents': 15, 'past_len': 21, 'future_len': 60, 'remove_outliers': False}",
        'outputs = dataset.process(dataset.preprocess(scene))',
        "s0 = {f: np.asarray(native[f]) for f in AGENT_FIELDS}",
        "arrays.update({f'w_{f}': np.asarray(native[f]) for f in WINDOW_FIELDS})",
        "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"]),
    ('ledger forward, seeds 20261006 and 20261007', 'forward_r3', [
        "URI = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'",
        'result, side = L.run_window(adapter, meta, arrays, BATCH, store)',
        "assert sha256_file(Path(URI)/relative) == digest, 'training UniTraj source SHA mismatch'",
        "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"]),
    ('ledger forward, seed 20261008', 'forward_s3', [
        'result, side = L.run_window(adapter, meta, arrays, BATCH, store)',
        "assert sha256_file(Path(URI)/relative) == digest, 'training UniTraj source SHA mismatch'",
        "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"]),
    ('ledger model input and output: no transform', 'adapter', [
        "agents_in = torch.cat([agents_in[..., :2], agents_mask.unsqueeze(-1)], dim=-1)",
        "traj = out['predicted_trajectory'].float().cpu().numpy()"]),
    ('ledger stored: xy of the first 30 output frames', 'ledger', [
        "out['traj'] = traj if store == 'full' else np.ascontiguousarray(traj[:, :, :30, :2])"]),
    ('output frame follows from the training target (inference)', 'autobot', [
        'x_mean = pred_obs[:, :, 0]', 'y_mean = pred_obs[:, :, 1]',
        "ground_truth = torch.cat([inputs['center_gt_trajs'][..., :2], inputs['center_gt_trajs_mask'].unsqueeze(-1)],",
        'return Laplace(pred[:, :, :2], pred[:, :, 2:4],validate_args=False)']),
    ('truth: the same bound source and settings', 'provider', [
        'import window_candidates_stage0_v2 as ST',
        'if os.path.realpath(str(ST.UR)) != os.path.realpath(ur):',
        'conf.only_train_on_ego = True', 'conf.past_len = 21', 'ds.starting_frame = 0',
        "if sha256_bytes(raw) != loc['sha256']:",
        'out = self._dataset.process(self._dataset.preprocess(scene))',
        "g = np.asarray(o['center_gt_trajs'])",
        'gt = np.array(g[:30, :2], dtype=np.float64, copy=True)']),
    ('truth: bound dataset module', 'stage0_v2', [
        "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
        'output=super().get_agent_data(*args,**kwargs)']),
    ('truth: transformed future becomes the target', 'base_dataset', [
        'obj_trajs_future_state = obj_trajs_future[:, :, :, [0, 1, 7, 8]]',
        'center_gt_trajs = obj_trajs_future_state[center_obj_idxs, track_index_to_predict]']),
    ('reader: held in RAM without a transform', 'seed_main', [
        'truth[sid] = np.array(gt, dtype=np.float64, copy=True)']),
    ('S1: ledger and truth meet without a transform', 's1', [
        "base[i] = arrays['traj'][0, :, :30, :2]", 'ys[i] = truth[w]',
        "seed.add(w, arrays['traj'], arrays['probs'], ys[i], arrays['a_type'], int(ctx['scenes'][w]['L']),"]),
    ('unit: proto (box size in metres, heading in radians, velocity in m/s; centre without a stated unit)', 'proto', [
        '// Coordinates of the center of the object bounding box.', 'optional double center_x = 2;',
        '// The dimensions of the bounding box in meters.',
        '// The yaw angle in radians of the forward direction of the bounding box (the',
        '// The velocity vector in m/s. This vector direction may be slightly different']),
    ('unit: the reader specification', 'spec', ['in metres in the common anchor-heading coordinates']),
    ('the statement that a release would confirm', 'bindings', [
        "COORDINATE_SYSTEM = 'target agent heading-aligned at prediction time; first two coordinates in metres'"]),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


failed = 0


def check(cond, what):
    global failed
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


data, where = {}, {}
for key, (rel, digest) in FILES.items():
    data[key] = (T5 / rel).read_bytes()
    where[key] = rel
    check(sha(data[key]) == digest, 'digest %s %s' % (digest[:8], rel))
listed = {x[66:]: x[:64] for x in (S / 'stage/dev33.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]}
for key, rel in PACKAGE.items():
    data[key] = (T5 / D / rel).read_bytes()
    where[key] = 'dev33:' + rel
    check(sha(data[key]) == listed[rel], 'digest %s dev33:%s' % (listed[rel][:8], rel))

h = hashlib.sha256()
for p in sorted((T5 / D / 'cl131').iterdir(), key=lambda p: p.name):
    if p.name.endswith('.py'):
        h.update(p.name.encode() + b'\0' + hashlib.sha256(p.read_bytes()).digest())
check(h.hexdigest() == '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26',
      "the package's cl131 has the tools digest that prepare and both formal forwards require")

log = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/1695_10.4.42.241'
raw = (log / 'stdout.txt').read_bytes()
check(json.loads((log / 'meta.json').read_text(encoding='utf-8'))['stdout_sha256'] == sha(raw),
      'readback log 1695, stdout digest')
remote, cur = {}, None
for line in raw.decode('utf-8', 'replace').replace('\r\n', '\n').split('\n'):
    m = re.match(r'^== ([0-9a-f]{64})  (\S+)$', line)
    if m:
        cur = remote.setdefault((m.group(1), m.group(2)), {})
        continue
    if line.startswith('=='):
        cur = None
    m = re.match(r'^ *(\d+) (.*)$', line)
    if cur is not None and m:
        cur[int(m.group(1))] = m.group(2)
by_sha = {sha(v): v.decode('utf-8', 'replace').replace('\r\n', '\n').split('\n') for v in data.values()}
compared = differ = 0
for (digest, path), lines in remote.items():
    if digest in by_sha:
        for n, text in lines.items():
            compared += 1
            differ += by_sha[digest][n - 1].rstrip() != text.rstrip()
check(compared > 0 and not differ, 'lines shown on 241 against the local copies of equal digest: %d, different %d' % (
    compared, differ))

print('\n## citations')
for title, key, needles in STEPS:
    lines = data[key].decode('utf-8', 'replace').split('\n')
    print('-- %s | %s | %s' % (title, where[key], sha(data[key])))
    for item in needles:
        text, want = item if isinstance(item, tuple) else (item, 1)
        hit = [i + 1 for i, line in enumerate(lines) if text in line]
        check(len(hit) == want, 'line %s | %s' % (','.join(map(str, hit)), text[:120]))
common = [k for k in remote if k[1].endswith('/common_utils.py')]
check(len(common) == 1, 'rotation readback present')
for digest, path in common:
    cur = remote[(digest, path)]
    print('-- rotation (241 only) | %s | %s' % (path, digest))
    for text in ('def rotate_points_along_z(points, angle):', 'cosa, sina,', '-sina, cosa', 'points_rot = np.matmul(points, rot_matrix)'):
        hit = [n for n, line in cur.items() if text in line]
        check(len(hit) >= 1, 'line %s | %s' % (','.join(map(str, hit)), text))
print('## item J, code lines: failed %d' % failed)
print('not checked: no code was run; that a release names the same converted files as the ledger preparation; the unit of')
print('center_x/center_y, which the proto does not state (metres is an inference from the neighbouring fields and the spec).')
sys.exit(1 if failed else 0)
