"""CL999B supplement 02 item 6, on 241: the writer's input manifest agrees with the checked list and the 243 scene sums.
usage: python -I -B pb_manifest_check.py MANIFEST_JSON LIST_RECORDING_IDS_JSON SCENE_SUMS
Checks: every manifest recording_id is a recording of the checked list; every manifest scene digest equals the
scene_sums line of its export name; prints integers only (no name):
  MANIFEST rows <r>; recordings <m>; list recordings <l>; manifest recordings not in list <x> (required 0);
  list recordings without anchors <w>; scenes whose digest differs from scene_sums <d> (required 0)
  MANIFEST VERDICT: PASS | FAIL
Exit 0 on PASS, 2 on FAIL or malformed input.
"""
import json, re, sys

man_p, ids_p, sums_p = sys.argv[1:4]
try:
    scenes = json.load(open(man_p, encoding='utf-8'))['scenes']
    ids = set(json.load(open(ids_p, encoding='utf-8')))
    sums = {}
    for l in open(sums_p, encoding='utf-8').read().splitlines():
        m = re.fullmatch(r'([0-9a-f]{64})  (\S+)', l)
        sums[m.group(2)] = m.group(1)
    recs = {s['recording_id'] for s in scenes}
    x = len(recs - ids)
    d = sum(1 for s in scenes if sums.get('scenarios/' + s['export_name']) != s['sha256'])
except Exception as e:
    print('MANIFEST malformed input %s' % type(e).__name__); print('MANIFEST VERDICT: FAIL'); sys.exit(2)
print('MANIFEST rows %d; recordings %d; list recordings %d; manifest recordings not in list %d (required 0); '
      'list recordings without anchors %d; scenes whose digest differs from scene_sums %d (required 0)'
      % (len(scenes), len(recs), len(ids), x, len(ids - recs), d))
ok = x == 0 and d == 0 and len(scenes) > 0
print('MANIFEST VERDICT: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 2)
