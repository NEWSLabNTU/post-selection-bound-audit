"""Edit 11: the native files the tests run are kept beside the tests, so that the same tests can run on 241; the hooks note the openings of the new
source too, and take the maker of the set from the arguments."""
import shutil
from hashlib import sha256
from pathlib import Path
R = Path(__file__).resolve().parents[2]
T5 = R.parents[3]
B = T5 / 'cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets'
N = R / 'rehearsal/native'
N.mkdir()
for p in (B / 'base_dataset.py', B / 'common_utils.py', B / 'types.py', T5 / 'cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py', T5 / 'cl722_mtr_trial_dispatch/records/supp06_20261129/womd_launch.sh'):
    q = N / (p.name.replace('.', '_') + '.txt')
    shutil.copyfile(p, q)
    print(sha256(q.read_bytes()).hexdigest(), q.name)


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))


change('rehearsal/labels_try42.py',
 ("Usage: labels_try42.py <new folder>. PC only: the native files stand there.", "native/ holds copies of these files, named *_py.txt so that nothing imports them.\nUsage: labels_try42.py <new folder>"),
 ("T5 = Path('D:/Codex/2026-10-23/task-5')\nBOUND = T5 / 'cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets'\n",
  "BOUND = HERE / 'native'\n"),
 ("BOUND / 'base_dataset.py': ", "BOUND / 'base_dataset_py.txt': "), ("BOUND / 'common_utils.py': ", "BOUND / 'common_utils_py.txt': "), ("BOUND / 'types.py': ", "BOUND / 'types_py.txt': "),
 ("T5 / 'cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py': ", "BOUND / 'supp06_womd_eval_history_241_py.txt': "),
 ("LAUNCH = T5 / 'cl722_mtr_trial_dispatch/records/supp06_20261129/womd_launch.sh'                     # carries", "LAUNCH = BOUND / 'womd_launch_sh.txt'            # carries"),
 ("picked(BOUND / 'common_utils.py', (", "picked(BOUND / 'common_utils_py.txt', ("), ("source(BOUND / 'types.py')", "source(BOUND / 'types_py.txt')"), ("picked(BOUND / 'base_dataset.py', (", "picked(BOUND / 'base_dataset_py.txt', ("),
 ("picked(T5 / 'cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py', (", "picked(BOUND / 'supp06_womd_eval_history_241_py.txt', ("))
change('rehearsal/hooks41.py',
 ("    def __init__(self, inner, doc, faults):\n        self.inner, self.doc, self.faults, self.seen = inner, doc, faults, {}\n", "    def __init__(self, inner, doc, faults, step):\n        self.inner, self.doc, self.faults, self.step, self.seen = inner, doc, faults, step, {}\n"),
 ("    def damaged(self, path):\n", "    def label_of(self, path):\n        \"\"\"The seed for which this label file is opened, or None if it is no label file.\"\"\"\n        x = self.doc['labels']\n"
  "        if x['kind'] == 'womd-converted':\n            return self.step.split('_')[-1] if str(path) == x['annotations']['path'] or Path(path).is_relative_to(x['converted_root']) else None\n"
  "        return next((s for s, v in x.get('seeds', {}).items() if str(path) in [e['path'] for e in v.values()]), None)\n\n    def damaged(self, path):\n"),
 ("        self.labels = {e['path'] for s in doc['labels'].get('seeds', {}).values() for e in s.values()}\n", ""),
 ("        if str(path) in self.labels:\n            seed, = [s for s, v in self.doc['labels']['seeds'].items() if str(path) in [e['path'] for e in v.values()]]\n", "        seed = self.label_of(path)\n        if seed:\n"),
 ("        spec = importlib.util.spec_from_file_location('generated41', Path(__file__).with_name('generated41.py'))\n", "        maker = args.get('maker', 'generated41')\n        spec = importlib.util.spec_from_file_location(maker, Path(__file__).with_name(maker + '.py'))\n"),
 ("    return Watched(inner, doc, faults)", "    return Watched(inner, doc, faults, step)"),
 ("It also keeps a list of the label files opened, in args[\"note\"].\n", "It also keeps a list of the label files opened, in args[\"note\"]. args[\"maker\"]: the module that makes the generated set, generated41 if not named.\n"))
