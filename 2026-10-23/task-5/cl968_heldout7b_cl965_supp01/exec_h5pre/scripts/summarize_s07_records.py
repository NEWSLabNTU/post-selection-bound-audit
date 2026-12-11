"""CL968 supplement 07: plain-text summary of two saved console files (own tool; reads only the given files).
usage: python -I -B summarize_s07_records.py <records/r21_241_console.txt> <records/r22_241_console.txt>
From r21: the driver receipt line (the JSON line after '-- build.out (driver receipt)'): status, scenes, scene reads
verified, provenance check fields, new H5 / provenance digests, module path of unitraj.datasets.base_dataset.
From r22: per record (JSON lines between 'slotdiag rc' and 'TOTALS'): scene token, center id, differing slots, valid id
sets equal, ids only in dev / new, tie flags, common rows all equal, other fields; then the TOTALS object.
Prints one 'key value' pair per line without quote characters; no tensor values exist in these inputs.
"""
import json, sys

r21, r22 = sys.argv[1:3]
L = open(r21, encoding='utf-8-sig').read().splitlines()
i = L.index('-- build.out (driver receipt)')
rc = json.loads(L[i + 1])
print('r21 receipt line %d' % (i + 2))
print('build status %s; scenes %d; scene reads verified %d' % (rc['status'], rc['scenes'], rc['scene_reads_verified']))
p = rc['provenance']
print('provenance check %s; h5 groups %d; provenance lines %d; file list entries %d; pair matches %d; slot0 equals center %d; padding consistent %d'
      % (p['status'], p['h5_groups'], p['provenance_lines'], p['file_list_entries'], p['pair_matches_h5'],
         p['slot0_equals_center'], p['padding_consistent']))
print('new h5 sha256 %s' % rc['h5']['sha256'])
print('new provenance sha256 %s' % rc['provenance_jsonl']['sha256'])
print('receipt base_dataset module %s' % rc['modules']['unitraj.datasets.base_dataset'])
print('receipt entry %s writer %s provenance base %s plan %s' % (rc['entry_sha256'][:8], rc['writer_sha256'][:8],
                                                                 rc['provenance_base_sha256'][:8], rc['plan_sha256'][:8]))
M = open(r22, encoding='utf-8-sig').read().splitlines()
a = next(n for n, l in enumerate(M) if l.startswith('slotdiag rc'))
b = next(n for n, l in enumerate(M) if l.startswith('TOTALS '))
for n in range(a + 1, b):
    d = json.loads(M[n])
    print('r22 line %d: scene %s center %s; differing slots %s; valid id sets equal %s; ids only in dev %d, only in new %d; '
          'differing slots invalid at last history frame dev %s new %s; valid-at-last-frame slots same ids %s; '
          'common ids %d, rows all equal %d; other fields differing %d'
          % (n + 1, d['key'][0], d['key'][1], ','.join(map(str, d['differing_slots'])), d['valid_id_sets_equal'],
             d['ids_only_in_dev'], d['ids_only_in_new'], d['differing_slots_invalid_at_last_history_frame_dev'],
             d['differing_slots_invalid_at_last_history_frame_new'], d['valid_at_last_frame_slots_same_ids'],
             d['common_ids'], d['common_ids_rows_all_equal'], len(d['other_fields_differing'])))
t = json.loads(M[b][len('TOTALS '):])
print('r22 totals: ' + '; '.join('%s %s' % (k, v) for k, v in sorted(t.items())))
