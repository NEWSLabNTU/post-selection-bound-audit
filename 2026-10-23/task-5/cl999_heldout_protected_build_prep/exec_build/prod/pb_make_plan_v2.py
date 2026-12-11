"""v2 (CL999B supplement 04 item 2; supersedes pb_make_plan.py 330a5e3b): required --limit-bytes <positive integer>,
checked before anything is read or written; both plans get limit_bytes = that value (the writer uses it as its logical
limit, H5 limit and reservation). With --limit-bytes 40000000000 (the CL133 plan value) the output equals v1.
CL999B protected build, on 241: the inputs of the bound H5 driver run_cl133_b1.py for one batch, made on the H5 host
from the conversion list and the 243 scene digests (logic of CL968 make_s07_inputs.py, rows taken whole from the list).
usage: python -I -B pb_make_plan_v2.py ROWS_JSON SCENE_SUMS PLAN_CL133 PLAN_CL133_SHA ROOT OUTDIR --limit-bytes N
  ROWS_JSON    the Task D copy output (rows.cbound.json) pulled from 243
  SCENE_SUMS   '<sha256>  <name>' lines from 243: dataset_summary.pkl, dataset_mapping.pkl, scenarios/<name>.pkl
  PLAN_CL133   CL133 deploy/plan_cl133_b1.json (digest must equal PLAN_CL133_SHA)
  ROOT         the build root on 241 (scenes in ROOT/scenes, inputs in ROOT/inputs)
Writes into OUTDIR (each must not exist): manifest.json ({"batch_id": <plan batch_id>, "scenes": [...]} in the CL75
schema: recording_id, actual_anchor_timestamp_us, scenario_id = start_token, export_name, path = OLD_PREFIX +
'scenarios/' + export_name, sha256 = 243 sum); plan_a.json (output ROOT/h5, work ROOT/work) and plan_b.json (output
ROOT/h5_b, work ROOT/work_b), each the CL133 plan with exactly expected_scene_count, output_root, work_dir,
scenario_root, scene_manifest, dataset_mapping and limit_bytes set (limit_bytes differs only when N is not the plan value). Stops (exit 2) on: digest mismatch, output exists, start_token
not unique, scene names and sums differ, duplicate (recording, anchor) key. Prints counts and digests only.
"""
import hashlib, json, os, re, sys

args = sys.argv[1:]
if len(args) != 8 or args[6] != '--limit-bytes' or not re.fullmatch(r'[1-9][0-9]*', args[7]):
    print('STOP: usage: pb_make_plan_v2.py ROWS_JSON SCENE_SUMS PLAN_CL133 PLAN_CL133_SHA ROOT OUTDIR --limit-bytes <positive integer>')
    sys.exit(2)
rows_p, sums_p, plan_p, plan_sha, T, out = args[:6]
limit = int(args[7])
OLD_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/'


def stop(msg):
    print('STOP:', msg); sys.exit(2)


for n in ('manifest.json', 'plan_a.json', 'plan_b.json'):
    if os.path.lexists(os.path.join(out, n)):
        stop('output exists: ' + n)
raw = open(plan_p, 'rb').read()
if hashlib.sha256(raw).hexdigest() != plan_sha:
    stop('plan_cl133 digest')
plan = json.loads(raw)
rows = json.load(open(rows_p, encoding='utf-8'))['rows']
tok = [r['start_token'] for r in rows]
if len(set(tok)) != len(tok):
    stop('start_token not unique')
sums = {}
for l in open(sums_p, encoding='utf-8').read().splitlines():
    m = re.fullmatch(r'([0-9a-f]{64})  (\S+)', l)
    if not m or m.group(2) in sums:
        stop('bad or duplicate sum line')
    sums[m.group(2)] = m.group(1)
if 'dataset_summary.pkl' not in sums or 'dataset_mapping.pkl' not in sums:
    stop('summary or mapping digest missing')
names = {'sd_nuplan_v1.1_%s.pkl' % t for t in tok}
scen = {k[len('scenarios/'):] for k in sums if k.startswith('scenarios/')}
print('rows %d; scene files in sums %d; missing %d; extra %d' % (len(rows), len(scen), len(names - scen), len(scen - names)))
if names != scen:
    stop('scene names and sums differ')
scenes, keys = [], set()
for r in rows:
    n = 'sd_nuplan_v1.1_%s.pkl' % r['start_token']
    k = (r['recording_id'], r['actual_anchor_timestamp_us'])
    if k in keys or type(k[1]) is not int:
        stop('duplicate or non-int anchor key')
    keys.add(k)
    scenes.append({'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': r['actual_anchor_timestamp_us'],
                   'scenario_id': r['start_token'], 'export_name': n, 'path': OLD_PREFIX + 'scenarios/' + n,
                   'sha256': sums['scenarios/' + n]})
os.makedirs(out, exist_ok=True)


def write(name, data):
    with open(os.path.join(out, name), 'xb') as f:
        f.write(data)
    print('wrote %-14s %8d bytes  %s' % (name, len(data), hashlib.sha256(data).hexdigest()))
    return hashlib.sha256(data).hexdigest()


man_sha = write('manifest.json', json.dumps({'batch_id': plan['batch_id'], 'scenes': scenes}, indent=1, sort_keys=True).encode())
for tag, h5, work in (('a', 'h5', 'work'), ('b', 'h5_b', 'work_b')):
    new = dict(plan)
    new.update({'expected_scene_count': len(scenes), 'output_root': T + '/' + h5, 'work_dir': T + '/' + work,
                'scenario_root': T + '/scenes', 'limit_bytes': limit,
                'scene_manifest': {'path': os.path.join(out, 'manifest.json'), 'sha256': man_sha},
                'dataset_mapping': {'path': T + '/scenes/dataset_mapping.pkl', 'sha256': sums['dataset_mapping.pkl']}})
    changed = sorted(k for k in set(plan) | set(new) if plan.get(k) != new.get(k))
    print('plan_%s keys changed: %s' % (tag, ', '.join(changed)))
    write('plan_%s.json' % tag, json.dumps(new, indent=1, sort_keys=True).encode())
