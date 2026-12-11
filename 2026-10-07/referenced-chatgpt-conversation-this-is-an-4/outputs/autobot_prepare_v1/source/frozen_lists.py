"""autobot_cert_v1 step 2: frozen lists (names only; nothing is downloaded, no DB opened).
Hash rule: SHA-256 of the UTF-8 string "<salt>|<object name>", ascending hex digest."""
import sys
sys.dont_write_bytecode = True
import csv, hashlib, json
from collections import defaultdict, Counter
from pathlib import Path

B = Path('/root/autodl-tmp'); OUT = B / 'autobot_cert_v1/frozen_lists'; READ = {}
def rd(p):
    b = Path(p).read_bytes(); READ[str(p)] = hashlib.sha256(b).hexdigest(); return b
def J(p): return json.loads(rd(p).decode('utf-8-sig'))
def H(salt, name): return hashlib.sha256((salt + '|' + name).encode('utf-8')).hexdigest()
day = lambda g: g[:10] + '|' + g.split('_veh-')[1]
def dump_csv(name, rows):
    with (OUT / name).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def mini_split():
    SALT = 'autobot-mini-split-v1'
    vd = list(csv.DictReader(rd(B / 'neighbor_split_audit_v1/local_part/item2_mini_vehicle_days.csv').decode('utf-8').splitlines()))
    official = set(J(B / 'local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json')['recordings'])
    from_csv = {r for v in vd for r in v['recording_names'].split(';')}
    assert len(vd) == 35 and from_csv == official and {day(g) for g in official} == {v['vehicle_day'] for v in vd}, 'mini vehicle-day sources disagree'
    expect = {'las_vegas': (24, 5), 'us-ma-boston': (4, 1), 'us-pa-pittsburgh-hazelwood': (4, 1), 'sg-one-north': (3, 1)}
    rows = []
    for city in sorted(expect):
        cs = sorted([v for v in vd if v['city'] == city], key=lambda v: H(SALT, v['vehicle_day'])); k = round(0.2 * len(cs))
        assert (len(cs), k) == expect[city], f'mini split count mismatch for {city}: {(len(cs), k)}'
        for i, v in enumerate(cs):
            n = int(v['anchors_2s'])
            rows.append(dict(city=city, hash_rank_in_city=i + 1, vehicle_day=v['vehicle_day'], sha256=H(SALT, v['vehicle_day']), role='validation' if i < k else 'train',
                             recordings=v['recordings'], recording_names=v['recording_names'], db_shards=v['db_shards'], anchors_2s_grid=n, anchors_after_cap500=min(n, 500), cap_applied=n > 500))
    assert Counter(r['role'] for r in rows) == {'validation': 8, 'train': 27}
    dump_csv('mini_split.csv', rows)
    tr = [r for r in rows if r['role'] == 'train']; va = [r for r in rows if r['role'] == 'validation']
    summ = dict(salt=SALT, rule='per city: ascending SHA-256("<salt>|<vehicle_day>"), first round(0.2*n) = validation', vehicle_days=35, train=27, validation=8,
                validation_vehicle_days=[r['vehicle_day'] for r in va], train_vehicle_days=[r['vehicle_day'] for r in tr],
                first_train_vehicle_day_by_global_hash=min(tr, key=lambda r: r['sha256'])['vehicle_day'],
                train_anchor_rule='2 s grid capacity from neighbor_split_audit_v1 item 2; per vehicle-day cap 500 (evenly in real time: index floor((i+0.5)*n/500)); pre-conversion counts',
                train_anchors_by_city={c: dict(vehicle_days=sum(r['city'] == c for r in tr), anchors_2s_grid=sum(r['anchors_2s_grid'] for r in tr if r['city'] == c), anchors_after_cap500=sum(r['anchors_after_cap500'] for r in tr if r['city'] == c), vehicle_days_capped=sum(r['cap_applied'] for r in tr if r['city'] == c)) for c in sorted(expect)},
                train_anchors_total=sum(r['anchors_after_cap500'] for r in tr), train_anchors_total_before_cap=sum(r['anchors_2s_grid'] for r in tr),
                validation_anchors_2s_grid_reference=sum(r['anchors_2s_grid'] for r in va),
                note='anchor time lists themselves cannot be materialised here: mini DBs are not on this server; counts come from the earlier local audit')
    (OUT / 'mini_split.json').write_text(json.dumps(dict(summary=summ, rows=rows), ensure_ascii=False, indent=1), encoding='utf-8'); return summ

def quality_order():
    SALT = 'autobot-quality-v1'; T = B / 'time_source_audit_v1'
    names = ['val', 'test'] + ['train_vegas_%d' % i for i in range(2, 7)]
    cat = {n: J(T / 'inputs/catalog_full' / (n + '.json')) for n in names}
    for c in ['boston', 'pittsburgh', 'singapore', 'vegas_1']: cat['train_' + c] = J(B / 'data_expansion_audit_v1/archive_catalogs' / (c + '.json'))
    part = J(B / 'data_expansion_audit_v1/NEW_DATA_PARTITION.json'); recount = J(T / 'CATALOG_RECOUNT.json'); rd(T / 'inputs/catalog_full/original_count_script.py')
    # eligibility: identical expressions to original_count_script.py main()
    forbidden = set(part['all_existing_groups_excluded']) | {r['group'] for r in part['rows']}
    days = set(part['all_existing_vehicle_days_excluded']) | {r['vehicle_day'] for r in part['rows']}
    allgroups = set(); remaining = set(); shards = defaultdict(list); archives_of = defaultdict(set)
    for name, v in cat.items():
        assert v['passed']
        g = {r['group'] for r in v['rows']}; allgroups |= g
        remaining |= {x for x in g if x not in forbidden and day(x) not in days}
        for r in v['rows']: shards[r['group']].append(dict(archive=name, filename=r['filename'], bytes=r['bytes'], compressed_bytes=r['compressed_bytes'])); archives_of[r['group']].add(name)
    rem_days = {day(g) for g in remaining}
    assert (len(allgroups), len(remaining), len(rem_days)) == (1649, 1020, 283) == (int(recount['unique_recordings']), int(recount['remaining_recordings']), int(recount['remaining_vehicle_days'])), 'recount totals differ'
    sealed = set(part['sealed_confirmation_groups']); dev = set(part['development_groups']); assert not remaining & (sealed | dev) and not rem_days & {day(g) for g in sealed | dev}
    CITY = {'train_boston': 'boston', 'train_pittsburgh': 'pittsburgh', 'train_singapore': 'singapore'}; CITY.update({'train_vegas_%d' % i: 'vegas' for i in range(1, 7)})
    veh_city = defaultdict(set)                       # vehicle number -> cities seen in city archives (all catalogued recordings)
    for name, v in cat.items():
        if name in CITY:
            for r in v['rows']: veh_city[r['group'].split('_veh-')[1]].add(CITY[name])
    def city_of_day(d):
        gs = [g for g in remaining if day(g) == d]; direct = {CITY[a] for g in gs for a in archives_of[g] if a in CITY}
        # also recordings of the same vehicle-day that are catalogued in a city archive but not eligible
        direct |= {CITY[a] for g in allgroups if day(g) == d for a in archives_of[g] if a in CITY}
        if len(direct) == 1: return next(iter(direct)), 'archive'
        if len(direct) > 1: return None, 'conflicting city archives: ' + '/'.join(sorted(direct))
        inf = veh_city.get(d.split('|')[1], set())
        if len(inf) == 1: return next(iter(inf)), 'inferred from vehicle'
        return None, ('vehicle not present in any city archive' if not inf else 'vehicle appears in several cities: ' + '/'.join(sorted(inf)))
    assign = {d: city_of_day(d) for d in rem_days}; rows = []; unres = []
    for city in ['boston', 'pittsburgh', 'singapore', 'vegas']:
        ds = sorted([d for d in rem_days if assign[d][0] == city], key=lambda d: H(SALT, d))
        for i, d in enumerate(ds):
            for j, g in enumerate(sorted([g for g in remaining if day(g) == d], key=lambda g: H(SALT, g))):
                for k, s in enumerate(sorted(shards[g], key=lambda s: H(SALT, s['filename']))):
                    rows.append(dict(city=city, city_basis=assign[d][1], vehicle_day_rank=i + 1, vehicle_day=d, vehicle_day_sha256=H(SALT, d), recording_rank=j + 1, recording=g, recording_sha256=H(SALT, g),
                                     shard_rank=k + 1, shard_filename=s['filename'], shard_sha256=H(SALT, s['filename']), archive=s['archive'], bytes=s['bytes'], compressed_bytes=s['compressed_bytes']))
    for d in sorted(rem_days):
        if assign[d][0] is None: unres.append(dict(vehicle_day=d, reason=assign[d][1], recordings=sum(day(g) == d for g in remaining), archives='/'.join(sorted({a for g in remaining if day(g) == d for a in archives_of[g]}))))
    dump_csv('quality_order.csv', rows)
    if unres: dump_csv('quality_unassigned_vehicle_days.csv', unres)
    dup = Counter((r['recording'], r['shard_filename']) for r in rows)
    summ = dict(salt=SALT, catalogued_recordings=len(allgroups), remaining_recordings=len(remaining), remaining_vehicle_days=len(rem_days), totals_match_recount=True,
                by_city={c: dict(vehicle_days=len({r['vehicle_day'] for r in rows if r['city'] == c}), recordings=len({r['recording'] for r in rows if r['city'] == c}), shards=sum(r['city'] == c for r in rows),
                                 vehicle_days_by_archive=len({r['vehicle_day'] for r in rows if r['city'] == c and r['city_basis'] == 'archive'}), vehicle_days_inferred_from_vehicle=len({r['vehicle_day'] for r in rows if r['city'] == c and r['city_basis'] != 'archive'})) for c in ['boston', 'pittsburgh', 'singapore', 'vegas']},
                ordered_vehicle_days=len({r['vehicle_day'] for r in rows}), ordered_recordings=len({r['recording'] for r in rows}), ordered_shards=len(rows),
                unassigned_vehicle_days=len(unres), unassigned_recordings=sum(u['recordings'] for u in unres), unassigned_reasons=dict(Counter(u['reason'] for u in unres)),
                shard_filenames_listed_in_more_than_one_archive=sum(v > 1 for v in dup.values()),
                first_20_shards_rule_note='order tables only; no selection or download performed')
    (OUT / 'quality_order.json').write_text(json.dumps(dict(summary=summ, unassigned=unres, rows=rows), ensure_ascii=False, indent=1), encoding='utf-8'); return summ

if __name__ == '__main__':
    assert not OUT.exists(); OUT.mkdir()
    res = dict(mini_split=mini_split(), quality_order=quality_order())
    res['file_sha256'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.iterdir())}
    (OUT / 'SUMMARY.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    with (OUT / 'files_read_step2.csv').open('w', encoding='utf-8') as f:
        f.write('path,sha256\n'); [f.write(f'{p},{h}\n') for p, h in sorted(READ.items())]
    print(json.dumps(res, ensure_ascii=False))
