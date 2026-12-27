"""The scenario 'beside' for run41.py, its faults for hooks41.py. Each old text exactly once."""
import sys
from pathlib import Path
R = Path(sys.argv[1])
E = {
 'hooks41.py': [
  ("  types                the stage list says", "  unkept               the gains and winners of kept43 cannot be worked out, always\n  supplement           the function behind the supplement of the joint step raises, always (step joint)\n  types                the stage list says"),
  ("            elif name == 'undecided':\n", "            elif name == 'unkept':\n                staged_r11.kept43.BUILD = dict.fromkeys(staged_r11.kept43.BUILD, raises(ValueError))\n            elif name == 'supplement':\n                staged_r11.fitted24.after_joint = raises(ValueError)\n            elif name == 'undecided':\n")],
 'run41.py': [
  ("NEVER = {'write:F_decision:99'}\n", "NEVER = {'write:F_decision:99': ['F_decision'], 'write:F_gain:99': ['F_gain'], 'unkept': ['F_gain', 'F_pick']}\n"),
  ("        due = [k for k in due if k != 'F_decision' or not NEVER & set(faults.get('seed_' + s, []))]\n", "        due = [k for k in due if k not in [a for f in faults.get('seed_' + s, []) for a in NEVER.get(f, [])]]\n"),
  ("    'archive': ('rrr',", "    # F_gain of 06 needs a second name, of 07 is never written, both of 08 cannot be worked out; in the joint step the supplement cannot either: the main table stands\n"
   "    'beside': ('ppp', {'seed_20261006': ['write:F_gain:1'], 'seed_20261007': ['write:F_gain:99'], 'seed_20261008': ['unkept'], 'joint': ['supplement']}, {}, 1,\n"
   "               [0, 0, 0], [0, 0, 0], [1, 1, 1], (1,)),\n    'archive': ('rrr',"),
  ("    said = {'stage_01': 'the F sealed first, without C'}\n",
   "    if name == 'beside':                                 # nobody waits for the two records; the joint acceptance names the supplement and nothing else\n"
   "        said = [J(sorted((root / 'admin').glob('CHECK_%s_*' % s))[-1])['out'] for s in SEEDS]\n"
   "        check('F_gain and F_pick: unrecorded, and what the acceptance says', [(x['handed']['unrecorded'], x['open'], [w for w in t.splitlines() if 'F_gain' in w or 'F_pick' in w]) for x, t in zip(handed, said)],\n"
   "              [({'F_gain': 'OSError'}, [], []), ({'F_gain': 'OSError', 'F_gain_2': 'OSError'}, [], ['HELD F_gain: absent, it was not kept']),\n"
   "               ({k: 'ValueError' for k in ('F_gain', 'F_gain_2', 'F_pick', 'F_pick_2')}, [], ['HELD F_gain: absent, it was not kept', 'HELD F_pick: absent, it was not kept'])])\n"
   "        x = J(sorted((root / 'admin').glob('JOINT_step_*.json'))[-1])\n"
   "        files = sorted(p.name for p in Path(x['folder']).iterdir())\n"
   "        named = [w for w in x['out'].splitlines() if not w.startswith('HELD')]\n"
   "        check('the joint acceptance names the supplement alone', (x['acceptance'], {w.split(':')[0] for w in named[:-1]}, named[-1], 'MTR_F_MAIN_PRIVATE.tsv' in files), (1, {'ABSENT MTR_F_SUPPLEMENT_PRIVATE.tsv'}, 'REFUSED', True))\n"
   "    said = {'stage_01': 'the F sealed first, without C'}\n")]}
for n, pairs in E.items():
    p = R / n
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (n, a, t.count(a))
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print(n, len(pairs))
