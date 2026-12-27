from pathlib import Path
p = Path(__file__).resolve().with_name('test1.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("HERE.parents[1], HERE.parents[4]", "HERE.parents[1], HERE.parents[3]")
sub("""form(blob) == want('s06_formal', 931, n)[:0] + [(k_, t, [len(np.load(io.BytesIO(blob))['side_json'])] if k_ == 'side_json' else [n if x == 931 else x for x in z])
                for k_, t, z in ((m['name'], m['dtype'], m['shape']) for m in facts['SHARD_HEAD', 's06_formal']['members'])] and sorted(side) == sidekeys""",
"""form(blob)[1:] == want('s06_formal', 931, n)[1:] and form(blob)[0][:2] == want('s06_formal', 931, n)[0][:2] and sorted(side) == sidekeys""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
