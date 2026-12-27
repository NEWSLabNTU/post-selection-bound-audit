"""One host, read only, python -I -B w5b_side.py ROOT. Extra check written after W5 failed in accept.py walk on 2026-12-25 15:19.
The planned W5 row is kept as it is and keeps its FAIL. This script answers what that row could not tell:
 A every refused path is program text of an installed library (py or pyc under a named library folder), not data
 B a process that had h5py loaded never built the UniTraj dataset, the only way its sources reach h5py.File:
   building it opens a .pkl list with Python's open in the same process, and that would be in the record.
Both rules run on made-up paths that must be refused."""
import hashlib, json, re, socket, sys
from pathlib import Path
root = Path(sys.argv[1])
OLD = re.compile(r'\.h5$|\.hdf5$|/native(/|$)|/cl999_heldout_build(/|$)|label|/gt[_/]|future', re.I)
LIB = ('/usr/lib/python3.10/', '/home/thsxw/cl464/venv310/lib/python3.10/site-packages/',
       '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/',
       '/home/thsxw/cl133/src/MetaDrive/metadrive/render_pipeline/rpcore/', '/home/thsxw/cl133/src/ScenarioNet/scenarionet/converter/waymo/waymo_protos/')
text = lambda p: p.startswith(LIB) and '/../' not in p and bool(re.search(r'\.py$|/__pycache__/[^/]+\.pyc$', p))
listing = lambda ps: [p for p in ps if re.search(r'\.(pkl|h5|hdf5|lzf|lmdb|mdb|tfrecord)$', p, re.I)]
out = dict(host=socket.gethostname(), phases={})
for f in sorted((root / 'service/ex').glob('*.opens.json')):
    r = json.loads(f.read_bytes())
    hit = [p for p in r['paths'] if OLD.search(p)]
    out['phases'][r['phase']] = dict(paths=len(r['paths']), hits=len(hit), not_library_text=[p for p in hit if not text(p)],
                                     h5py=r['h5py_loaded'], lists_or_h5=listing(r['paths']))
made = ['/data/heldout.h5', str(root / 'native/x.pkl'), str(root / 'native/x.py'), '/home/thsxw/cl999_heldout_build/a.py',
        LIB[1] + 'x/label.npz', LIB[1] + 'x/future.json', '/tmp3/thsxw_wf/labels/a.py', LIB[1] + '../label.py']
out['made_up_kept_by_A'] = [bool(OLD.search(p)) and not text(p) for p in made]
out['made_up_kept_by_B'] = [bool(listing([p])) for p in ('/c/file_list.pkl', '/c/dataset_summary.pkl', '/c/a.h5')]
if out['host'] == 'arm-a100':
    u = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py')
    b = u.read_bytes()
    t = b.decode()
    body = lambda name: re.search(r'(?ms)^    def %s\(.*?(?=^    (?:def|@)|\Z)' % name, t).group(0)
    out['base_dataset_sha256'] = hashlib.sha256(b).hexdigest()
    out['h5py_File_lines'] = t.count('h5py.File(')
    out['h5py_File_in_the_two_methods'] = [body(n).count('h5py.File(') for n in ('process_data_chunk', '_get_file')]
    out['init_calls_load_data'] = 'self.load_data()' in body('__init__')
    out['get_data_list_opens_pkl'] = bool(re.search(r"open\(.*?\.pkl", body('get_data_list'), re.S))
    out['load_data_branches'] = [body('load_data').count(x) for x in ('self.get_data_list(', 'read_dataset_summary(')]
    names = sorted(p for p in (root / 'code').rglob('*.py'))
    out['bound_code_files'] = len(names)
    out['bound_code_builds_dataset'] = [p.name for p in names if re.search(r'build_dataset|Dataset\(|DataLoader|h5py', p.read_text())]
print('JSON ' + json.dumps(out, sort_keys=True))
