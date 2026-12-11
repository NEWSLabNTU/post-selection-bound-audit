"""CL968 supplement 07: build the inputs of the 241 job from bound files (runs on the PC; writes 4 new files).
usage: python -I -B make_s07_inputs.py CBOUND CBOUND_SHA S05_ROWS S05_ROWS_SHA R19_CONSOLE PLAN_CL133 PLAN_CL133_SHA OUT_DIR
  CBOUND      dev2915.cbound.json (supplement 07 item 3: the anchor list is taken from it)
  S05_ROWS    s05_rows.json, the 55 rows supplement 05 converted (the rows behind out_h0_a); used only to pick the rows
  R19_CONSOLE records/r19_243_console.txt: source-side sha256 of out_h0_a (lines between '== SUMS BEGIN' and '== SUMS END')
  PLAN_CL133  CL133 deploy/plan_cl133_b1.json (d64482cc), the plan the bound driver run_cl133_b1.py reads
Writes into OUT_DIR (each must not exist):
  s07_rows.json      {"source_list_sha256", "selection", "rows"}: the cbound rows whose start_token is one of the
                     s05 rows' start_token, unchanged, cbound order. Every s05 row must equal its cbound row.
  manifest_s07.json  {"batch_id": "dev-v1", "scenes": [...]} in the CL75 manifest schema the driver checks
                     (recording_id, actual_anchor_timestamp_us, scenario_id, export_name, path, sha256);
                     scenario_id = start_token; export_name = sd_nuplan_v1.1_<start_token>.pkl; sha256 = the 243 source
                     sum of scenarios/<export_name>; path = the driver's OLD_PREFIX + 'scenarios/' + export_name (the
                     driver re-roots this prefix to plan scenario_root in memory; the files are read from there).
  s07_pull_sums.txt  sha256sum -c format, paths relative to the 241 scenes dir: dataset_summary.pkl,
                     dataset_mapping.pkl, scenarios/<55 names>.
  plan_s07.json      plan_cl133_b1.json with exactly these keys changed: expected_scene_count, output_root, work_dir,
                     scenario_root, scene_manifest, dataset_mapping. batch_id stays 'dev-v1' (the records are dev anchors).
Stops (exit 2) on: digest mismatch, output exists, an s05 row absent from cbound or different from it, start_token not
unique, a scene name missing from or extra in the sums, sums count != 57, or duplicate (recording, anchor) keys.
Prints counts, changed plan keys and output digests; never a recording name.
"""
import hashlib, json, os, re, sys

cb_p, cb_sha, s5_p, s5_sha, r19_p, plan_p, plan_sha, out = sys.argv[1:9]
OLD_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/'
T = '/home/thsxw/cl968_h5rehearsal'
NAMES = ('s07_rows.json', 'manifest_s07.json', 's07_pull_sums.txt', 'plan_s07.json')


def stop(msg):
    print('STOP:', msg); sys.exit(2)


def bound(p, want, label):
    raw = open(p, 'rb').read()
    got = hashlib.sha256(raw).hexdigest()
    print('%-10s sha256 %s %s' % (label, got, 'match' if got == want else 'MISMATCH (expected %s)' % want))
    if got != want:
        stop(label + ' digest')
    return raw


for n in NAMES:
    if os.path.lexists(os.path.join(out, n)):
        stop('output exists: ' + n)
cb = json.loads(bound(cb_p, cb_sha, 'cbound'))['rows']
s5 = json.loads(bound(s5_p, s5_sha, 's05_rows'))['rows']
plan = json.loads(bound(plan_p, plan_sha, 'plan_cl133'))
tok = [r['start_token'] for r in cb]
if len(set(tok)) != len(tok):
    stop('cbound start_token not unique')
by_tok = {r['start_token']: r for r in cb}
want = set()
for r in s5:
    c = by_tok.get(r['start_token'])
    if c is None or c != r:
        stop('an s05 row is absent from cbound or differs from it')
    want.add(r['start_token'])
rows = [r for r in cb if r['start_token'] in want]
print('cbound rows %d; s05 rows %d; picked %d (all equal to their cbound row)' % (len(cb), len(s5), len(rows)))

lines = open(r19_p, encoding='utf-8-sig').read().splitlines()
i, j = lines.index('== SUMS BEGIN'), lines.index('== SUMS END')
sums = {}
for l in lines[i + 1:j]:
    m = re.fullmatch(r'([0-9a-f]{64})  (\S+)', l)
    if not m or m.group(2) in sums:
        stop('bad or duplicate sum line')
    sums[m.group(2)] = m.group(1)
if len(sums) != 57 or 'dataset_summary.pkl' not in sums or 'dataset_mapping.pkl' not in sums:
    stop('sums count %d or summary/mapping missing' % len(sums))
names = {'sd_nuplan_v1.1_%s.pkl' % r['start_token'] for r in rows}
scen = {k[len('scenarios/'):] for k in sums if k.startswith('scenarios/')}
print('scene files in sums %d; names predicted from rows %d; missing %d; extra %d'
      % (len(scen), len(names), len(names - scen), len(scen - names)))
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
    print('wrote %-18s %8d bytes  %s' % (name, len(data), hashlib.sha256(data).hexdigest()))
    return hashlib.sha256(data).hexdigest()


write('s07_rows.json', json.dumps({'source_list_sha256': cb_sha,
                                   'selection': 'rows of dev2915.cbound.json whose start_token is one of the 55 rows '
                                                'supplement 05 converted (s05_rows.json %s); unchanged, list order' % s5_sha,
                                   'rows': rows}, indent=1, sort_keys=True).encode())
man_sha = write('manifest_s07.json', json.dumps({'batch_id': 'dev-v1', 'scenes': scenes}, indent=1, sort_keys=True).encode())
order = ['dataset_summary.pkl', 'dataset_mapping.pkl'] + sorted(k for k in sums if k.startswith('scenarios/'))
write('s07_pull_sums.txt', ''.join('%s  %s\n' % (sums[k], k) for k in order).encode())
new = dict(plan)
new.update({'expected_scene_count': len(scenes), 'output_root': T + '/h5', 'work_dir': T + '/work',
            'scenario_root': T + '/scenes',
            'scene_manifest': {'path': T + '/inputs/manifest_s07.json', 'sha256': man_sha},
            'dataset_mapping': {'path': T + '/scenes/dataset_mapping.pkl', 'sha256': sums['dataset_mapping.pkl']}})
changed = sorted(k for k in set(plan) | set(new) if plan.get(k) != new.get(k))
print('plan keys changed: %s' % ', '.join(changed))
write('plan_s07.json', json.dumps(new, indent=1, sort_keys=True).encode())
