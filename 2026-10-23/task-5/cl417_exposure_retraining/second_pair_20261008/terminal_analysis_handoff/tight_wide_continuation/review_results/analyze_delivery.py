"""One-off offline analysis of delivered safe keys, summaries and numerical contrasts.
Does not access servers, DBs, coordinates or raw labels. No production changes.
Run from the project root: python <this file>. Output: recomputation.json beside this file.
"""
from pathlib import Path
import base64, collections, gzip, hashlib, io, json, sys, tarfile

ROOT = Path(__file__).resolve().parents[5]
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'executor_delivery'
TERMINAL = HERE.parent.parent
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
delivery = read(DATA / 'TIGHT_WIDE_DELIVERY.json')
problems = []
identities = {}
for name, ref in delivery['local_artifacts'].items():
    path = Path(ref['path'])
    identities[name] = sha(path)
    if identities[name] != ref['sha256'] or path.stat().st_size != ref['bytes']:
        problems.append(['artifact_identity', name])
raws = {}
for rid, entry in delivery['raw_ssh'].items():
    for name in ('meta.json', 'request.txt', 'stdout.txt', 'stderr.txt'):
        if sha(Path(entry[name]['path'])) != entry[name]['sha256']:
            problems.append(['ssh_identity', rid, name])
    raws[rid] = {'scope': entry['scope'], 'start': entry['start_pc_taipei'], 'end': entry['end_pc_taipei']}
shell = (DATA / 'run_db_anchor_census_243.sh').read_text(encoding='utf-8')
encoded = shell.split("<<'PAYLOAD'\n", 1)[1].split('\nPAYLOAD', 1)[0]
with tarfile.open(fileobj=io.BytesIO(base64.b64decode(encoded)), mode='r:gz') as archive:
    authority_bytes = archive.extractfile('inputs/authority.json').read()
    authority = json.loads(authority_bytes)
    roster = json.load(archive.extractfile('inputs/roster.json'))
    packed_driver_sha = hashlib.sha256(archive.extractfile('run_db_anchor_census.py').read()).hexdigest()
access = read(DATA / 'ACCESS_STARTED.json')
if packed_driver_sha != access['adapter_sha256'] or packed_driver_sha != identities['run_db_anchor_census.py']:
    problems.append(['loaded_driver'])
summary = read(DATA / 'CENSUS_SUMMARY.json')
keys = read(DATA / 'SAFE_HIT_KEYS.json')
states = json.loads(gzip.decompress((DATA / 'SAFE_WINDOW_AND_DAY_STATES.json.gz').read_bytes()))
exclusion = read(DATA / 'TIGHT_WIDE_EXCLUSION.json')
terminal = read(TERMINAL / 'terminal_report.json')
if hashlib.sha256(authority_bytes).hexdigest() != exclusion['binding']['projections']['authority']['sha256']:
    problems.append(['authority_identity'])

def counts(values):
    c = collections.Counter(values)
    return {'verified_hit': c[1], 'verified_no_hit': c[0], 'undetermined': c[None]}
recounts = {}
coverage = {}
residual = {}
for level in ('tight', 'wide'):
    st = states[level]
    if set(st['windows']) != set(authority):
        problems.append(['population', level])
    recounts[level] = {}
    for name in ('m0', 'mX', 'mY'):
        hits = {wid for wid, values in st['windows'].items() if values[name] == 1}
        if hits != set(keys[level][name]) or len(hits) != len(keys[level][name]):
            problems.append(['hit_keys', level, name])
        if not set(keys['tight'][name]) <= set(keys['wide'][name]):
            problems.append(['nesting', name])
        recalculated_days = {}
        for day in roster:
            vals = [st['windows'][wid][name] for wid, a in authority.items() if a['vehicle_day'] == day]
            recalculated_days[day] = 1 if 1 in vals else None if None in vals else 0
        if recalculated_days != st['days'][name]:
            problems.append(['day_states', level, name])
        recounts[level][name] = {'all_windows': counts(v[name] for v in st['windows'].values()), 'blocks': {}}
        for block in ('X', 'Y', 'other'):
            ids = [wid for wid, a in authority.items() if a['block'] == block]
            days = [day for day, b in roster.items() if b == block]
            wc = counts(st['windows'][wid][name] for wid in ids)
            dc = counts(recalculated_days[day] for day in days)
            row = summary['census'][level]['list_results'][name]['blocks'][block]
            for category, actual, denom in [('windows', wc, len(ids)), ('vehicle_days', dc, len(days))]:
                if row[category]['denominator'] != denom:
                    problems.append(['denominator', level, name, block, category])
                for label, num in actual.items():
                    if row[category][label]['count'] != num or row[category][label]['fraction'] != num / denom:
                        problems.append(['count_fraction', level, name, block, category, label])
            recs = {rec for wid in ids for rec in st['hits_by_window'].get(wid, {}).get(name, {}).get('recordings', [])}
            if len(recs) != row['distinct_hit_train_recordings']:
                problems.append(['recording_count', level, name, block])
            recounts[level][name]['blocks'][block] = {'windows': wc, 'days': dc}
    hits = set(keys[level]['m0'])
    coverage[level] = {}
    for block in ('X', 'Y', 'other'):
        retained = [a for wid, a in authority.items() if wid not in hits and a['block'] == block]
        actual = {'windows': len(retained), 'recordings': len({a['recording'] for a in retained}),
                  'valid_days': len({a['vehicle_day'] for a in retained})}
        coverage[level][block] = actual
        for metric in ('J', 'H', 'Hdel'):
            stated = exclusion['metrics'][metric]['exclusion'][level]['coverage'][block]
            if any(stated[k] != v for k, v in actual.items()):
                problems.append(['coverage', metric, level, block])
    residual[level] = {wid: st['hits_by_window'][wid]['mY'] for wid in keys[level]['mY'] if authority[wid]['block'] == 'Y'}

numerics = {}
for q, row in exclusion['metrics'].items():
    original = row['original_points_mm']
    if any(original[k] != terminal['metrics'][q]['supports']['first_original']['bands'][k]['point'] for k in original):
        problems.append(['original_differs', q])
    numerics[q] = {'original': original, 'levels': {}}
    for level, result in row['exclusion'].items():
        points = result['points_mm']
        delta = {k: points[k] - original[k] for k in points}
        balance = points['e'] - (points['e_X'] + points['e_Y']) / 2
        if abs(balance) > 1e-12 or delta != result['difference_from_original_mm']:
            problems.append(['arithmetic', q, level])
        numerics[q]['levels'][level] = {'points': points, 'delta': delta, 'balanced_e_residual': balance}

manifest = read(DATA / 'P6_manifest.json')
p6 = read(DATA / 'P6_after_terminal.json')
for loc, result in p6['locations'].items():
    expected = {(r['path'], r['sha256'], r['bytes']) for r in manifest['entries'] if r['location'] == loc}
    observed = {(r['path'], r['sha256'], r['bytes']) for r in result['entries']}
    if expected != observed:
        problems.append(['P6_manifest', loc])
max_e = max((abs(v['delta']['e']), q, level) for q, r in numerics.items() for level, v in r['levels'].items())
out = {'scope': 'Offline recount of safe census states/coverage and arithmetic of delivered block points; not a replay of remote coordinates or per-window scores.',
       'python': sys.version, 'argv': sys.argv, 'delivery_sha256': sha(DATA / 'TIGHT_WIDE_DELIVERY.json'),
       'input_sha256': identities, 'terminal_report_sha256': sha(TERMINAL / 'terminal_report.json'),
       'problems': problems, 'recounts': recounts, 'coverage': coverage, 'Y_mY_residual': residual,
       'numerics': numerics, 'maximum_absolute_e_change': max_e, 'ssh_events': raws,
       'P6': {'status': p6['status'], 'bound_manifest_matches': not any(x[0]=='P6_manifest' for x in problems)}}
(HERE / 'recomputation.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'problems': problems, 'm0': {l:v['m0']['all_windows'] for l,v in recounts.items()},
    'coverage': coverage, 'max_e': max_e, 'numerics': numerics, 'Y_mY_residual': residual}, ensure_ascii=False, indent=2))
