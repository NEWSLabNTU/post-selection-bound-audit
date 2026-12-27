"""My copy of the code with two lines more in ledger41.py; the two bad stage lists and the ready one through the prelabel step."""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
Q, W = HERE / 'copy', HERE.parents[1]
p = Q / 'code/ledger41.py'
text = p.read_text('utf-8')
old1 = "        d = x['current_distance']\n"
new1 = "        need(type(x['object_type']) is str, 'stage_objects')\n" + old1
old2 = "            need(tuple(totals) == self.counts, 'roster_totals')\n"
new2 = old2 + "            need({'VEHICLE', 'PEDESTRIAN', 'CYCLIST'} <= {o['object_type'] for r in rows for k in ('context', 'outside') for o in r[3][k]}, 'stage_object_types')\n"
if new1 not in text:
    assert text.count(old1) == text.count(old2) == 1
    p.write_text(text.replace(old1, new1).replace(old2, new2), 'utf-8', newline='\n')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41, run41
run41.Q = Q
for case in ('ready', 'no_type_01', 'type_words_01'):
    parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
    if case != 'ready':
        parts['inputs'] = json.loads((HERE / case / 'issue/issue_01/RELEASE.json').read_bytes())['inputs']
    k = 1
    while (HERE / ('typed_%s_%02d' % (case, k))).exists():
        k += 1
    here = HERE / ('typed_%s_%02d' % (case, k))
    here.mkdir()
    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='typed')
    code, said, err = run41.call(release, sha, 'prelabel')
    words = [json.loads(x).get('category') for q in (here / 'root/admin').glob('prelabel*.out') for x in q.read_text().splitlines()]
    print(case, 'exit', code, words, 'access records', len(list((here / 'root/admin').glob('ACCESS*'))), err[-200:])
