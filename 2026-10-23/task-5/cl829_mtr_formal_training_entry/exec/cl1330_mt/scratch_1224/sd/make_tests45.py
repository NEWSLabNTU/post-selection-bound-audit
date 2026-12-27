from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal'


def made(old, new, pairs):
    t = (R / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (new, t.count(a), a)
        t = t.replace(a, b)
    with open(R / new, 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print(new, len(pairs), 'places')


made('donor_try44.py', 'donor_try45.py', [
    ('Supersedes donor_try43.py (kept): the header explains the column,\nthe first of equal bests is asked for, every window is asked for and not only those that act, every act has to refuse the next index, and the exit record is compared key by key.\n',
     'Supersedes donor_try44.py (kept): every act has to\nrefuse every other replacement of the menu, not only the next one and that of S; made-up data where S and S_donor never act with different indices has no window for the latter.\n'),
    ('the gain that of the stored total. The column one place on, or that of S, must not fit\n', 'the gain that of the stored total. No other replacement of the menu may fit\n'),
    ('Usage: donor_try44.py', 'Usage: donor_try45.py'),
    ("LOG, NEW, ALL = [], 'Sdonor_choice', dict(seen=0, ties=0, S=0)", "LOG, NEW, ALL = [], 'Sdonor_choice', dict(seen=0, ties=0, S=0, others=[])"),
    ("{'the next index': 0, 'the column of S': 0}, {'the next index': 0, 'the column of S': 0}", "{'any other replacement': 0, 'the column of S': 0}, {'any other replacement': 0, 'the column of S': 0}"),
    ("        s = int(v['S_choice'][i])\n        for name, other in (('the next index', (j + 1) % len(real)), ('the column of S', s)):\n"
     "            if 0 <= other < len(real) and np.abs(move[other] - move[j]).max() > 0:      # another replacement, not the same one twice\n"
     "                asked[name] += 1\n                wrong[name] += bool(abs(real[other] - told) > 1e-9)\n",
     "        s, other = int(v['S_choice'][i]), np.abs(move - move[j]).reshape(len(move), -1).max(1) > 0           # the other replacements, not the same trajectory twice\n"
     "        off = np.abs(real - told) > 1e-9\n        ALL['others'].append(int(other.sum()))\n"
     "        asked['any other replacement'] += int(other.sum())\n        wrong['any other replacement'] += int((other & off).sum())\n"
     "        if 0 <= s < len(real) and other[s]:\n            asked['the column of S'] += 1\n            wrong['the column of S'] += bool(off[s])\n"),
    ("print('       %d another index has a gain to compare in' % seed, asked, 'windows and does not fit in', wrong)", "print('       %d another index has a gain to compare in' % seed, asked, 'cases and does not fit in', wrong)"),
    ("check('%d no other index fits, in any window that has one' % seed, wrong, asked)", "check('%d no other replacement of the menu fits, in any act' % seed, wrong, asked)"),
    ("check('the three seeds together: S_donor acts somewhere, and the column of S has a gain to compare somewhere', (ALL['seen'] > 0, ALL['S'] > 0), (True, True))",
     "check('the three seeds together: S_donor acts somewhere, and every act had other replacements to refuse', (ALL['seen'] > 0, min(ALL['others'], default=0) > 0), (True, True))\n"
     "print('       other replacements refused per act: from', min(ALL['others']), 'to', max(ALL['others']), '| acts in which the column of S names another one:', ALL['S'])"),
])
made('with_without44.py', 'with_without45.py', [
    ('Supersedes\nwith_without43.py (kept).', 'Supersedes\nwith_without44.py (kept): a record written again under a name with a number, F_statistics_3, is the same record.'),
    ('Usage: with_without44.py', 'Usage: with_without45.py'),
    ("import json\nimport sys\n", "import json\nimport re\nimport sys\n"),
    ("            got.update({(p.name[7:15], x.name): x for x in Path(f).iterdir() if '.' not in x.name})\n",
     "            for x in Path(f).iterdir():\n                if '.' not in x.name:\n"
     "                    key = (p.name[7:15], re.sub(r'_\\d+$', '', x.name))\n                    need(key not in got, 'a_record_twice')\n                    got[key] = x\n"),
])
