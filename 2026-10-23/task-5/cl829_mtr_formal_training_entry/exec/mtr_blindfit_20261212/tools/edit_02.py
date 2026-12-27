"""One-off edit of the unrun builder: the supplement-02 test file is assembled from the original and new/writer_shapes_mtr.py."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'build_blindfit_mtr.py'
t = p.read_text(encoding='utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub(", 'tests/test_cl449_supp02.py': None, 'tests/test_mtr_inputs.py': None}", "}")
sub("    for n, b in NEW.items():\n", '''    text = old['tests/test_cl449_supp02.py'].decode('utf-8')
    a = text.index('# ================================================================================================ findings 5, 6\\n')
    z = text.index('# ================================================================================================ findings 1-4 (POSIX)\\n')
    text = text[:a] + (H / 'new/writer_shapes_mtr.py').read_text(encoding='utf-8') + text[z:]
    if text.count("x_o[int(r['widx']) * 14, q]") != 1:
        sys.exit('supp02 slot literal')
    a, z = text.index('class Lwrap:\\n'), text.index('def first_repl(lf):\\n')
    text = text[:a] + text[z:]
    new['tests/test_cl449_supp02.py'] = text.replace("x_o[int(r['widx']) * 14, q]", "x_o[int(r['widx']) * 31, q]").encode('utf-8')
    for n, b in NEW.items():
''')
p.write_bytes(t.encode('utf-8'))
