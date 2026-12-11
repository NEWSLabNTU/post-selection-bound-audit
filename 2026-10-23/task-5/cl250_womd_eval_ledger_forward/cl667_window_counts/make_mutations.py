"""CL667 must-fail cases (dispatch section 3, last column): copies of a saved s01 output, each with exactly one change.

  m1_delete_row   delete the projected index line of the first kept window (W1 must fail)
  m2_n_plus_1     first index line: N += 1, nothing else (W2 must fail on exactly that row)
  m3_n_gt63_to_0  first kept index line with N > 63: N = 0, nothing else (W3 must fail; K=63 N>K must drop by 1)
Copies go to the local drafts folder only. usage: python -I -B make_mutations.py <saved s01 output> <new drafts subfolder>
"""
import json
import pathlib
import sys

src, folder = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
folder.mkdir(parents=False, exist_ok=False)
lines = src.read_text(encoding='utf-8').replace('\r', '').split('\n')
excluded = {(r['superset_index'], r['scenario_sha256'])
            for r in (json.loads(s.partition(' ')[2]) for s in lines if s.startswith('CL667_X '))}
w_lines = [(i, json.loads(s.partition(' ')[2])) for i, s in enumerate(lines) if s.startswith('CL667_W ')]
kept = [(i, r) for i, r in w_lines if (r['superset_index'], r['scenario_sha256']) not in excluded]
manifest = {}


def write(name, new_lines, note):
    path = folder/(name + '.txt')
    path.write_text('\n'.join(new_lines), encoding='utf-8')
    manifest[name] = dict(path=str(path), **note)


i, r = kept[0]
write('m1_delete_row', lines[:i] + lines[i + 1:], dict(output_line=i, row=r['row'], change='line deleted'))

i, r = w_lines[0]
changed = dict(r, N=r['N'] + 1)
write('m2_n_plus_1', lines[:i] + ['CL667_W ' + json.dumps(changed, sort_keys=True, ensure_ascii=True)] + lines[i + 1:],
      dict(output_line=i, row=r['row'], change='N %d -> %d' % (r['N'], changed['N'])))

i, r = next((i, r) for i, r in kept if r['N'] > 63)
changed = dict(r, N=0)
write('m3_n_gt63_to_0', lines[:i] + ['CL667_W ' + json.dumps(changed, sort_keys=True, ensure_ascii=True)] + lines[i + 1:],
      dict(output_line=i, row=r['row'], change='N %d -> 0' % r['N']))

(folder/'MUTATIONS.json').write_text(json.dumps(manifest, indent=1, sort_keys=True) + '\n', encoding='utf-8')
print(json.dumps(manifest, indent=1, sort_keys=True))
