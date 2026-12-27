from pathlib import Path
N = Path(__file__).resolve().parent
p = N / 'body_1225.md'; t = p.read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:50])
    t = t.replace(a, b)
one('{{E first_read_s_donor/records/PROGRAMS_OLD_NEW_20261225.txt | old 80 files, list digest 6915eaf0}}', '{{S first_read_final/PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json}}')
one('相对 C-eval 的增量是 0。', '相对 C-eval 的增量是 0 {{L fit29/cl298_core.py | INC[\'Sdonor|F0\'] = np.where(actD, incD}}。')
p.write_text(t, 'utf-8', newline='\n')
print('ok')
