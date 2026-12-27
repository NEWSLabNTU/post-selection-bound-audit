from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
S = Path(__file__).parent


def edit(p, *pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


edit(Q / 'records/trial_numbers41.py', ("j = json.loads(re.search(", '''small = re.findall(r'^(\\w+) rc (\\d+) (?:checks=(\\d+) )?failed=(\\d+)', (R / 's13_look_a03_2.txt').read_text('utf-8') + '\\n' + text, re.M)
small = {k: (int(rc), int(n or 0), int(bad)) for k, rc, n, bad in small}
direct = small.pop('direct')
print('a03 on 60 windows: situations', len(small), 'with a failure', sum(1 for x in small.values() if x[0] or x[2]), sorted(small))
print('a03 on 60 windows: comparison with the other way, exit', direct[0], 'failed', direct[2])
j = json.loads(re.search('''))
edit(S / 'claims.py', ("rows['C44'] =", '''T = 'Q:records/trial_numbers41.txt'
L = 'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/'
for tag, text in dict(C21='total 7061 s = 1 h 58 min', C22='a03 largest peak of one process 5619 MB', C23='before my trials 92%, during a03 94%, after it 96%',
                      C24='O_CERT 07 state CLOSED exit 0 windows 5858 actions 148468', C25='O_CERT 08 state CLOSED exit 0 windows 5858 actions 148468',
                      C26='three label-free passes at once 16585 MB', C27='a03 on 60 windows: situations 12 with a failure 0',
                      C28='a03 on 60 windows: comparison with the other way, exit 0 failed 0',
                      C29='largest distance of the two fits: values 2.7e-12 mm, thresholds 4.6e-11 mm').items():
    rows[tag] = ('line', T, text)
rows['C56'] = ('line', 'Q:records/makeup41/before_ONE/tau1.txt', 'largest tau difference 46.7 mm')
rows['C61'] = ('line', L + 'tail08b_classify_c1.out', 'RESOURCE_MARGIN')
rows['C62'] = ('line', L + 'tail08b_collect_c1.out', 'SEALED')
rows['C44'] ='''))
