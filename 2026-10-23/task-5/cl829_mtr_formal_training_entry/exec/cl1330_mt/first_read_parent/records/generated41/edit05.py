from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'rehearsal/generated41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("and leaves it by about 2 m on average; the paths", "and leaves it by about 2.4 m on average; the paths")
sub("the small files: about 40 MB with n = 5858.", "the small files: about 100 MB with n = 5858.")
p.write_text(t, 'utf-8', newline='\n')
