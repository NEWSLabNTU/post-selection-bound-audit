from pathlib import Path
p = Path(__file__).with_name('real.py')
t = p.read_text(encoding='utf-8')
for a, b in (("DOCS = [json.loads((SRC / ('admin/STATE_%d_%02d.json' % (SEED, k))).read_bytes()) for k in (1, 2)]\n", "FIRST = json.loads((SRC / ('admin/STATE_%d_01.json' % SEED)).read_bytes())      # the second STATE there was written by a mutant of the program\n"),
             ("then the lines of stage_01 end there", "") if False else ("       # the lines of stage_01 end there\n", "       # the lines of stage_01 end there\nDOCS = [FIRST, dict(FIRST, folders=['stage_02'], open=[], differs=['F_gain'], handed=dict(FIRST['handed'], failure=None, receipts={x['arm']: x['sha256'] for x in LINES[cut:] if x['event'] == 'sealed'}))]\n")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8', newline='\n')
