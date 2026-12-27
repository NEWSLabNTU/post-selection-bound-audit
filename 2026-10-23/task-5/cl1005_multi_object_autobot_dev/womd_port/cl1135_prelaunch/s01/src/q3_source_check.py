"""Q-3 of ruling CL1145 (read only, no GPU): the two source files that were read are the ones the formal config points to on 241,
and every line the conclusion rests on says what the conclusion says.  Must fail: same table, one file with one byte changed.
usage: python -I -B q3_source_check.py CONFIG_REAL CONFIG_REAL_SHA SHA_COMMON_AS_READ SHA_BASE_AS_READ"""
import hashlib
import json
import re
import sys

raw = open(sys.argv[1], 'rb').read()
if hashlib.sha256(raw).hexdigest() != sys.argv[2]:
    raise SystemExit('config digest')
D = json.loads(raw)['real']['unitraj_root'] + '/unitraj/datasets/'
READ = {'common_utils.py': sys.argv[3], 'base_dataset.py': sys.argv[4]}
LINES = [  # file, line, text it must hold
    ('common_utils.py', 197, 'if mask[indices[i]]]'), ('common_utils.py', 194, 'indices = np.concatenate(([0], change_points, [len(mask)]))'),
    ('base_dataset.py', 756, 'find_true_segments(in_range_mask[i])'), ('base_dataset.py', 752, 'in_range_mask = (abs(polyline_segment_x) < map_range)'),
    ('base_dataset.py', 749, 'all_polylines[:, polyline_index[0]:polyline_index[1]]'), ('base_dataset.py', 748, "polyline_dict.get('polyline_index'"),
    ('base_dataset.py', 727, "map_infos['all_polylines'].copy()"), ('base_dataset.py', 715, 'center_objects[:, None, 0:3]'), ('base_dataset.py', 718, 'angle=-center_objects[:, 6]'),
    ('base_dataset.py', 667, 'center_objects_list.append(obj_trajs_full[obj_idx, current_time_index])'), ('base_dataset.py', 660, 'obj_trajs_full[obj_idx, current_time_index, -1] == 0'),
    ('base_dataset.py', 315, "ret['current_time_index'] = self.config['past_len'] - 1"), ('base_dataset.py', 318, "if self.config['only_train_on_ego']:"), ('base_dataset.py', 320, "'track_index': [ret['sdc_track_index']]"),
    ('base_dataset.py', 158, "map_feat = scenario['map_features']"), ('base_dataset.py', 211, 'for k, v in map_feat.items()'), ('base_dataset.py', 273, 'cur_polyline = np.zeros((0, 7)'), ('base_dataset.py', 275, "cur_info['polyline_index'] = (point_cnt, point_cnt + len(cur_polyline))"),
    ('base_dataset.py', 282, "map_infos['all_polylines'] = polylines"), ('base_dataset.py', 416, "center_objects=center_objects, map_infos=info['map_infos']"), ('common_utils.py', 445, 'np.arange(0, max_distance, step)'), ('common_utils.py', 18, 'polyline_pre[0] = polyline[0]')]
RANDOM = re.compile(r'np\.random|random\.|torch\.rand|randn|shuffle|set_seed|set_random_seed')


def judge(src):
    out = {'file_is_the_one_bound': {f: hashlib.sha256(b).hexdigest() == READ[f] for f, b in src.items()}}
    t = {f: b.decode('utf-8', 'replace').split('\n') for f, b in src.items()}
    out['lines_hold'] = {'%s:%d' % (f, n): w in t[f][n - 1] for f, n, w in LINES}
    return out, all(out['file_is_the_one_bound'].values()) and all(out['lines_hold'].values())


def enclosing(text, n):
    for i in range(n, 0, -1):
        m = re.match(r'(\s*)def (\w+)', text[i - 1])
        if m and len(m.group(1)) < len(text[n - 1]) - len(text[n - 1].lstrip()):
            return m.group(2)
    return 'module'


src = {f: open(D + f, 'rb').read() for f in READ}
res, good = judge(src)
for f in READ:
    print(D + f, hashlib.sha256(src[f]).hexdigest(), 'same as read:', res['file_is_the_one_bound'][f])
print('lines', sum(res['lines_hold'].values()), 'of', len(LINES), 'hold;', [k for k, v in res['lines_hold'].items() if not v])
for f in READ:
    t = src[f].decode('utf-8').split('\n')
    for n, x in enumerate(t, 1):
        if RANDOM.search(x):
            print('random number use  %s:%d in %s(): %s' % (f, n, enclosing(t, n), x.strip()[:100]))
bad = dict(src)
bad['common_utils.py'] = src['common_utils.py'].replace(b'[len(mask)]', b'[len(mask )]', 1)
r2, g2 = judge(bad)
print('must fail, one file changed -> accepted:', g2, '| file bound:', r2['file_is_the_one_bound'])
print('Q-3 SOURCES', 'ACCEPTED' if good and not g2 else 'NOT ACCEPTED')
sys.exit(0 if good and not g2 else 1)
