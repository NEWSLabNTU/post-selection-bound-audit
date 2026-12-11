"""CL v0.84 P2: independent local recount behind the SERIAL_RUN_REPORT_v4 erratum.  Writes
evidence/ERRATUM_COUNTS.json (new file, 'xb').

For the 769 FILTER_SILENT items of the dev-v1 receipt, over the full native.log (read as serial_driver L424 reads it):
  * the two patterns the driver uses for this classification (serial_driver.py L467-468) -- hits per scene;
  * every line naming the scene_id or export_name -- scenes with any, total lines, kinds of lines.
The result is compared with the CL v0.82 R1 JSON (filter_silent_769)."""
import collections
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T5 = ROOT.parent
FILES = {
    'native_log_copy': (T5 / 'cl82_dev_v1_evidence' / 'evidence' / 'R1' / 'attempt_01' / 'native.log.server_copy',
                        '8c622822d41d997b367de68e3a30ab25949d60b0ded3780d5852423ba517d14d'),
    'receipt': (T5 / 'cl75_driver_v4' / 'stage_c' / 'evidence' / 'receipt_reads' / 'dev-v1_BATCH_RECEIPT.json',
                '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6'),
    'serial_driver': (T5 / 'cl75_driver_v4' / 'serial_driver.py',
                      '567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4'),
    'r1_native_log_evidence': (T5 / 'cl82_dev_v1_evidence' / 'R1_NATIVE_LOG_EVIDENCE.json',
                               '6511b82c86f9979d85b3ba026f544769316d41d7b27088210fdfb4ff57d63f2d'),
    'serial_run_report_v4': (T5 / 'cl75_driver_v4' / 'SERIAL_RUN_REPORT_v4.md',
                             'f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c'),
}
DRIVER_LINES = {467: "        exc = [l for l in native_log if l.startswith('Warning: ') and l.endswith(' in ' + name)]",
                468: "        noc = [l for l in native_log if re.fullmatch(r'Warning: no center objects at time step \\d+, "
                     "scene_id=%s' % re.escape(sid), l)]"}
NS = 'Warning: object type in data is not a selected type for scene_id='


def kind(line, sid):
    if line == NS + sid:
        return 'object_type_not_selected'
    if re.fullmatch(r'Warning: obj_idx=\S+ is not valid at time step \d+, scene_id=' + re.escape(sid), line):
        return 'obj_idx_not_valid'
    if re.fullmatch(r'Warning: no center objects at time step \d+, scene_id=' + re.escape(sid), line):
        return 'no_center_objects'
    if line.startswith('Warning: ') and ' in sd_nuplan_v1.1_' in line:
        return 'exception_in_export'
    return 'other'


def main():
    raw, files = {}, {}
    for k, (p, want) in FILES.items():
        raw[k] = p.read_bytes()
        got = hashlib.sha256(raw[k]).hexdigest()
        if got != want:
            raise SystemExit('%s SHA %s != %s' % (k, got, want))
        files[k] = {'path': str(p), 'sha256': got}
    drv = raw['serial_driver'].decode('utf-8').splitlines()
    for n, text in DRIVER_LINES.items():
        if drv[n - 1] != text:
            raise SystemExit('serial_driver L%d differs' % n)
    report_l73 = raw['serial_run_report_v4'].decode('utf-8').splitlines()[72]
    lines = raw['native_log_copy'].decode('utf-8', errors='replace').splitlines()
    rx = json.loads(raw['receipt'])
    silent = [e for e in rx['dev']['ego_missing'] if e['category'] == 'FILTER_SILENT']
    per_scene, kinds = {}, collections.Counter()
    exc_hits = noc_hits = 0
    for e in silent:
        sid, name = e['scenario_id'], e['export_name']
        exc = [l for l in lines if l.startswith('Warning: ') and l.endswith(' in ' + name)]
        noc = [l for l in lines if re.fullmatch(r'Warning: no center objects at time step \d+, scene_id=%s' % re.escape(sid), l)]
        exc_hits += len(exc)
        noc_hits += len(noc)
        refs = [k + 1 for k, l in enumerate(lines) if sid in l or name in l]
        ks = collections.Counter(kind(lines[k - 1], sid) for k in refs)
        kinds.update(ks)
        per_scene[sid] = {'driver_exc_pattern_hits': len(exc), 'driver_noc_pattern_hits': len(noc),
                          'reference_lines': len(refs), 'kinds': dict(ks), 'records_in_scene': e['records_in_scene']}
    with_any = [s for s, v in per_scene.items() if v['reference_lines']]
    total = sum(v['reference_lines'] for v in per_scene.values())
    r1 = json.loads(raw['r1_native_log_evidence'])['filter_silent_769']
    r1_counts = r1['per_scene_counts']
    doc = {'schema': 'cl84-erratum-counts-v1', 'files': files,
           'serial_run_report_v4_line_73': report_l73,
           'serial_driver_L467_L468': DRIVER_LINES,
           'filter_silent_items': len(silent),
           'driver_patterns_hits_total': {'exc_L467': exc_hits, 'noc_L468': noc_hits},
           'scenes_hitting_a_driver_pattern': sum(1 for v in per_scene.values()
                                                  if v['driver_exc_pattern_hits'] or v['driver_noc_pattern_hits']),
           'scenes_with_any_reference_line': len(with_any), 'reference_lines_total': total,
           'reference_line_kinds': dict(kinds),
           'records_in_scene_min': min(v['records_in_scene'] for v in per_scene.values()),
           'cl82_r1_json': {'scenes_with_any_reference_line': r1['scenes_with_any_reference_line'],
                            'reference_lines_total': r1['reference_lines_total'],
                            'per_scene_counts_equal': {s: v['reference_lines'] for s, v in per_scene.items()}
                            == {s: (c if isinstance(c, int) else c.get('reference_lines', c)) for s, c in r1_counts.items()}},
           'per_scene': per_scene}
    body = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    out = ROOT / 'evidence' / 'ERRATUM_COUNTS.json'
    with open(out, 'xb') as h:
        h.write(body)
    print(json.dumps({'written': str(out), 'sha256': hashlib.sha256(body).hexdigest(),
                      **{k: doc[k] for k in ('filter_silent_items', 'driver_patterns_hits_total',
                                             'scenes_hitting_a_driver_pattern', 'scenes_with_any_reference_line',
                                             'reference_lines_total', 'reference_line_kinds', 'cl82_r1_json')}},
                     ensure_ascii=False))


if __name__ == '__main__':
    main()
