"""CL536: dry-run the three read-only probes in the stand-in world before any of them goes to 142 (do their parsers and harness work?).
Expected, fixed before the run: prefreeze 0 differences on good stand-in data and a DIFF on each of two damaged worlds; the import probe
reports a failed stage (no torch here) and still prints its report; the facts script reaches its end."""
import json

import s13_world_lib_v2 as w

out, bad = [], []


def item(name, ok, seen):
    print('%s %s | observed %r' % ('OK  ' if ok else 'DIFF', name, seen), flush=True)
    if not ok:
        bad.append(name)


w.fresh(prods=w.products(15), full=True, home_full=True)
before = (w.snapshot(w.W), w.snapshot(w.T))
rc, lines = w.send('checks/s13_prefreeze_142_v1.sh')
with open('/out/prefreeze_good.txt', 'x') as f:
    f.write('\n'.join(lines) + '\n')
item('prefreeze good world', rc == 0 and 'PREFREEZE_EXIT rc=0' in lines and any('products=15' in x and 'differences=0' in x for x in lines), lines[-2:])
rc, lines = w.send('checks/s13_import_writes_142_v1.sh')
with open('/out/imports.txt', 'x') as f:
    f.write('\n'.join(lines) + '\n')
item('import probe without torch', any(x.startswith('STAGE failed') for x in lines) and 'IMPORTS_REPORT_END' in lines, lines[-4:])
rc, lines = w.send('checks/s13_command_facts_142_v1.sh')
with open('/out/facts.txt', 'x') as f:
    f.write('\n'.join(lines) + '\n')
item('facts script ends', rc == 0 and lines[-1] == 'END_FACTS', lines[-1:])
item('probes wrote nothing', (w.snapshot(w.W), w.snapshot(w.T)) == before, 'snapshot')

p = w.products(15)[4]
path = '%s/%s.ok' % (w.MK, p)
text = w.read(path)
w.put(path, text.replace('"differences": 0', '"differences": 1'))
rc, lines = w.send('checks/s13_prefreeze_142_v1.sh')
item('prefreeze catches differences 1', 'PREFREEZE_EXIT rc=1' in lines and any(x.startswith('DIFF 0005 verification') for x in lines), lines[-2:])
w.put(path, text)
d = '%s/%s/file_list.pkl' % (w.L, p)
import pickle  # noqa: E402

listing = pickle.load(open(d, 'rb'))
key = next(iter(listing))
listing = dict(listing)
listing[key] = {'h5_path': '/mnt/disk1/elsewhere/0.h5'}
w.put(d, pickle.dumps(listing, protocol=4))
rc, lines = w.send('checks/s13_prefreeze_142_v1.sh')
item('prefreeze catches a wrong h5_path', 'PREFREEZE_EXIT rc=1' in lines and any(x.startswith('DIFF entry map_h5_paths') for x in lines), lines[-2:])
w.end_all()
print('PROBE_DRYRUN items=6 differences=%d %s' % (len(bad), json.dumps(bad)))
raise SystemExit(1 if bad else 0)
