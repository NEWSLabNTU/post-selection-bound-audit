"""Item 5: city evidence inventory for the quality-set order (catalog metadata only; nothing is downloaded, quality_order is not modified)."""
import sys
sys.dont_write_bytecode = True
import csv, json, re, subprocess
from collections import defaultdict, Counter
from pathlib import Path
B = Path('/root/autodl-tmp'); OUT = B / 'autobot_prep_v1/item5'; T = B / 'time_source_audit_v1/inputs/catalog_full'
q = list(csv.DictReader((B / 'autobot_cert_v1/frozen_lists/quality_order.csv').open(encoding='utf-8')))
cat = {n: json.loads((T / (n + '.json')).read_text()) for n in ['val', 'test'] + ['train_vegas_%d' % i for i in range(2, 7)]}
for c in ['boston', 'pittsburgh', 'singapore', 'vegas_1']: cat['train_' + c] = json.loads((B / 'data_expansion_audit_v1/archive_catalogs' / (c + '.json')).read_text())
CITY = {'train_boston': 'boston', 'train_pittsburgh': 'pittsburgh', 'train_singapore': 'singapore'}; CITY.update({'train_vegas_%d' % i: 'vegas' for i in range(1, 7)})
arch = defaultdict(set); shard = defaultdict(list)
for n, v in cat.items():
    for r in v['rows']: arch[r['group']].add(n); shard[r['group']].append(dict(archive=n, filename=r['filename'], bytes=r['bytes'], compressed_bytes=r['compressed_bytes']))
recs = sorted({r['recording'] for r in q}); assert len(recs) == 1020
qcity = {r['recording']: r['city'] for r in q}; qbasis = {r['vehicle_day']: r['city_basis'] for r in q}; day = lambda g: g[:10] + '|' + g.split('_veh-')[1]
# other no-download sources: any file in the pinned devkit / scenarionet / UniTraj repos that mentions a gap recording's log name
repos = B / 'autobot_cert_v1/repos'; gap = [g for g in recs if not ({CITY[a] for a in arch[g] if a in CITY})]
hits = defaultdict(set)
if gap:
    pat = '|'.join(re.escape(g) for g in gap[:2000])
    try:
        out = subprocess.run(['grep', '-rIlE', '--include=*.yaml', '--include=*.yml', '--include=*.json', '--include=*.txt', '--include=*.csv', '--include=*.py', gap[0][:10].replace('.', r'\.') + '|' + '|'.join(sorted({re.escape(g[:19]) for g in gap})[:400]), str(repos)], capture_output=True, text=True, timeout=600).stdout.split('\n')
    except Exception as e: out = []
    files = [f for f in out if f]
    for f in files:
        txt = Path(f).read_text(errors='replace')
        for g in gap:
            if g in txt: hits[g].add(str(Path(f).relative_to(repos)))
other_files = sorted({f for v in hits.values() for f in v})
rows = []
for g in recs:
    cities = sorted({CITY[a] for a in arch[g] if a in CITY}); smallest = min(shard[g], key=lambda s: (s['compressed_bytes'], s['filename']))
    rows.append(dict(recording=g, vehicle_day=day(g), city_in_quality_order=qcity[g], archives='/'.join(sorted(arch[g])), direct_city_evidence=bool(cities), evidence_city='/'.join(cities), status='有直接证据' if len(cities) == 1 else ('证据冲突' if cities else '缺口'),
                     other_local_source_files='; '.join(sorted(hits.get(g, []))), shards=len(shard[g]), smallest_shard=smallest['filename'], smallest_shard_archive=smallest['archive'], smallest_shard_bytes=smallest['bytes'], smallest_shard_compressed_bytes=smallest['compressed_bytes']))
def dump(name, rr):
    with (OUT / name).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rr[0])); w.writeheader(); w.writerows(rr)
dump('recording_city_evidence.csv', rows); gaps = [r for r in rows if r['status'] == '缺口']; dump('gap_recordings.csv', gaps) if gaps else None
vd = defaultdict(list)
for r in rows: vd[r['vehicle_day']].append(r)
vrows = []
for d in sorted(vd):
    rr = vd[d]; cs = sorted({c for r in rr for c in r['evidence_city'].split('/') if c})
    vrows.append(dict(vehicle_day=d, city_in_quality_order=rr[0]['city_in_quality_order'], city_basis_in_quality_order=qbasis[d], recordings=len(rr), recordings_with_evidence=sum(r['direct_city_evidence'] for r in rr), gap_recordings=sum(r['status'] == '缺口' for r in rr),
                      evidence_cities='/'.join(cs), multiple_cities=len(cs) > 1, evidence_matches_order=(cs == [rr[0]['city_in_quality_order']]) if cs else None))
dump('vehicle_day_city_evidence.csv', vrows)
inf = [v for v in vrows if v['city_basis_in_quality_order'] != 'archive']
by_arch = Counter(r['smallest_shard_archive'] for r in gaps)
res = dict(recordings=len(rows), with_direct_evidence=sum(r['status'] == '有直接证据' for r in rows), gap=len(gaps), conflict=sum(r['status'] == '证据冲突' for r in rows), gap_by_archive_set=dict(Counter(r['archives'] for r in gaps)),
           gap_by_city_in_order=dict(Counter(r['city_in_quality_order'] for r in gaps)), evidence_disagrees_with_order=sum(r['status'] == '有直接证据' and r['evidence_city'] != r['city_in_quality_order'] for r in rows),
           vehicle_days=len(vrows), vehicle_days_all_evidence=sum(v['gap_recordings'] == 0 for v in vrows), vehicle_days_partial=sum(0 < v['gap_recordings'] < v['recordings'] for v in vrows), vehicle_days_no_evidence=sum(v['recordings_with_evidence'] == 0 for v in vrows),
           vehicle_days_multiple_cities=[v['vehicle_day'] for v in vrows if v['multiple_cities']], inferred_vehicle_days=dict(count=len(inf), recordings=sum(v['recordings'] for v in inf), gap_recordings=sum(v['gap_recordings'] for v in inf), with_any_evidence=sum(v['recordings_with_evidence'] > 0 for v in inf), by_city=dict(Counter(v['city_in_quality_order'] for v in inf))),
           gap_recordings_in_non_inferred_vehicle_days=sum(v['gap_recordings'] for v in vrows if v['city_basis_in_quality_order'] == 'archive'),
           other_no_download_sources=dict(repo_files_mentioning_gap_recordings=other_files, gap_recordings_mentioned=len(hits)),
           download=dict(single_db_smallest_shard_per_gap_recording=dict(files=len(gaps), compressed_GB=sum(r['smallest_shard_compressed_bytes'] for r in gaps) / 1e9, uncompressed_GB=sum(r['smallest_shard_bytes'] for r in gaps) / 1e9, by_archive=dict(by_arch)),
                         whole_archives_needed={a: cat[a]['archive_bytes'] / 1e9 for a in sorted(by_arch)}, whole_archives_total_GB=sum(cat[a]['archive_bytes'] for a in by_arch) / 1e9,
                         single_member_download_possible='yes (读代码): data_expansion_audit_v1/range_archive.py::RemoteZIP reads the ZIP central directory and members through HTTP Range requests; the 100 development/sealed shards were fetched this way (数据清单与扩量报告.md)',
                         catalog_has_offsets={a: ('header_offset' in cat[a]['rows'][0]) for a in sorted(by_arch)}))
(OUT / 'summary.json').write_text(json.dumps(res, ensure_ascii=False, indent=1)); print(json.dumps(res, ensure_ascii=False)[:3500])
